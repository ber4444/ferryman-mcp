package io.github.ber4444.ferryman.host

import kotlin.test.Test
import kotlin.test.assertEquals
import kotlin.test.assertTrue

class McpConfigParserTest {
    @Test
    fun `parses a stdio server with command args and env`() {
        val json =
            """
            {
              "mcpServers": {
                "filesystem": {
                  "type": "stdio",
                  "command": "npx",
                  "args": ["-y", "@modelcontextprotocol/server-filesystem", "/tmp"],
                  "env": { "FOO": "bar" }
                }
              }
            }
            """.trimIndent()
        val specs = McpConfigParser.parse(json)
        assertEquals(1, specs.size)
        val spec = specs.first() as ServerSpec.Stdio
        assertEquals("filesystem", spec.name)
        assertEquals("npx", spec.command)
        assertEquals(listOf("-y", "@modelcontextprotocol/server-filesystem", "/tmp"), spec.args)
        assertEquals("bar", spec.env["FOO"])
    }

    @Test
    fun `type defaults to stdio when omitted`() {
        val json = """{"mcpServers":{"x":{"command":"echo","args":[]}}}"""
        val specs = McpConfigParser.parse(json)
        assertEquals(1, specs.size)
        assertTrue(specs.first() is ServerSpec.Stdio)
    }

    @Test
    fun `parses an http server with url and headers`() {
        val json =
            """
            {
              "mcpServers": {
                "remote": {
                  "type": "http",
                  "url": "https://x/mcp",
                  "headers": { "Authorization": "Bearer t" }
                }
              }
            }
            """.trimIndent()
        val specs = McpConfigParser.parse(json)
        assertEquals(1, specs.size)
        val spec = specs.first() as ServerSpec.Http
        assertEquals("remote", spec.name)
        assertEquals("https://x/mcp", spec.url)
        assertEquals("Bearer t", spec.headers["Authorization"])
    }

    @Test
    fun `http url and headers expand environment variables`() {
        val json =
            """
            {
              "mcpServers": {
                "remote": {
                  "type": "http",
                  "url": "https://${'$'}{MCP_HOST:-default.example}/mcp",
                  "headers": { "Authorization": "Bearer ${'$'}{REMOTE_TOKEN}" }
                }
              }
            }
            """.trimIndent()
        val env = mapOf("REMOTE_TOKEN" to "s3cret")
        val spec = McpConfigParser.parse(json) { env[it] }.single() as ServerSpec.Http
        assertEquals("https://default.example/mcp", spec.url)
        assertEquals("Bearer s3cret", spec.headers["Authorization"])
    }

    @Test
    fun `http server with an unset variable is skipped not sent literally`() {
        val json =
            """
            {
              "mcpServers": {
                "remote": {
                  "type": "http",
                  "url": "https://x/mcp",
                  "headers": { "Authorization": "Bearer ${'$'}{REMOTE_TOKEN}" }
                }
              }
            }
            """.trimIndent()
        assertTrue(McpConfigParser.parse(json) { null }.isEmpty())
    }

    @Test
    fun `http type accepted via streamable-http alias`() {
        val json =
            """
            {
              "mcpServers": {
                "remote": {
                  "type": "streamable-http",
                  "url": "https://x/mcp"
                }
              }
            }
            """.trimIndent()
        val specs = McpConfigParser.parse(json)
        assertEquals(1, specs.size)
        val spec = specs.first() as ServerSpec.Http
        assertEquals("remote", spec.name)
        assertEquals("https://x/mcp", spec.url)
        assertTrue(spec.headers.isEmpty())
    }

    @Test
    fun `http server without url is skipped not crashed`() {
        val json =
            """
            {
              "mcpServers": {
                "remote": { "type": "http" },
                "local": { "command": "echo" }
              }
            }
            """.trimIndent()
        // The malformed http entry is dropped; the stdio entry survives.
        val specs = McpConfigParser.parse(json)
        assertTrue(specs.any { it.name == "local" })
        assertTrue(specs.none { it.name == "remote" })
    }

    @Test
    fun `unsupported server types are skipped not crashed`() {
        val json =
            """
            {
              "mcpServers": {
                "ws": {"type": "websocket", "url": "ws://x"},
                "stdio": {"command": "echo"}
              }
            }
            """.trimIndent()
        // Only the stdio entry survives; the unknown type is skipped, not thrown on.
        val specs = McpConfigParser.parse(json)
        assertTrue(specs.any { it.name == "stdio" })
        assertTrue(specs.none { it.name == "ws" })
    }

    @Test
    fun `empty input returns no specs`() {
        assertTrue(McpConfigParser.parse("").isEmpty())
        assertTrue(McpConfigParser.parse("   ").isEmpty())
    }

    @Test
    fun `no mcpServers key returns no specs`() {
        assertTrue(McpConfigParser.parse("""{"other":"value"}""").isEmpty())
    }
}
