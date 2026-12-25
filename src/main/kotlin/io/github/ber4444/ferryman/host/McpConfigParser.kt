package io.github.ber4444.ferryman.host

import kotlinx.serialization.json.Json
import kotlinx.serialization.json.JsonArray
import kotlinx.serialization.json.JsonElement
import kotlinx.serialization.json.JsonObject
import kotlinx.serialization.json.JsonPrimitive
import kotlinx.serialization.json.contentOrNull
import kotlinx.serialization.json.jsonObject
import kotlinx.serialization.json.jsonPrimitive

/**
 * Parses Claude Code's `.mcp.json` format. Both stdio and Streamable HTTP
 * servers are supported: stdio entries map onto [ServerSpec.Stdio], and
 * `http` / `streamable-http` entries map onto [ServerSpec.Http].
 *
 * Recognised shapes (a subset of Claude Code's format; entries with an
 * unknown type are skipped with a warning so a mixed config file does not
 * crash the host):
 *
 * ```json
 * {
 *   "mcpServers": {
 *     "filesystem": {
 *       "command": "npx",
 *       "args": ["-y", "@modelcontextprotocol/server-filesystem", "/tmp"],
 *       "env": { "FOO": "bar" }
 *     },
 *     "remote": {
 *       "type": "http",
 *       "url": "https://example.com/mcp",
 *       "headers": { "Authorization": "Bearer ${REMOTE_MCP_TOKEN}" }
 *     }
 *   }
 * }
 * ```
 */
object McpConfigParser {
    private val json = Json { ignoreUnknownKeys = true }

    /**
     * [env] resolves `${VAR}` / `${VAR:-default}` references in an HTTP server's
     * `url` and `headers`, as Claude Code does, so a token can live in the
     * environment instead of the committed `.mcp.json`. Defaults to the process
     * environment; tests pass a map lookup.
     */
    fun parse(
        text: String,
        env: (String) -> String? = System::getenv,
    ): List<ServerSpec> {
        if (text.isBlank()) return emptyList()
        val root = json.parseToJsonElement(text).jsonObject
        val servers = root["mcpServers"]?.jsonObject ?: return emptyList()
        return servers.entries.mapNotNull { (name, spec) -> parseServer(name, spec, env) }
    }

    private fun parseServer(
        name: String,
        element: JsonElement,
        env: (String) -> String?,
    ): ServerSpec? {
        val obj = element as? JsonObject ?: return null
        val type = obj["type"]?.jsonPrimitive?.contentOrNull ?: "stdio"
        return when (type) {
            "stdio" -> parseStdio(name, obj)
            "http", "streamable-http" -> parseHttp(name, obj, env)
            else -> {
                System.err.println("[ferryman] skipping server '$name': type '$type' not supported (stdio and http only)")
                null
            }
        }
    }

    private fun parseStdio(
        name: String,
        obj: JsonObject,
    ): ServerSpec? {
        val command =
            obj["command"]?.jsonPrimitive?.contentOrNull
                ?: run {
                    System.err.println("[ferryman] skipping server '$name': missing 'command'")
                    return null
                }
        val args = obj["args"]?.asListOfStrings().orEmpty()
        val env = obj["env"]?.asEnvMap().orEmpty()
        return ServerSpec.Stdio(name, command, args, env)
    }

    private fun parseHttp(
        name: String,
        obj: JsonObject,
        env: (String) -> String?,
    ): ServerSpec? {
        val rawUrl =
            obj["url"]?.jsonPrimitive?.contentOrNull
                ?: run {
                    System.err.println("[ferryman] skipping server '$name': missing 'url'")
                    return null
                }
        val rawHeaders = obj["headers"]?.asHeadersMap().orEmpty()
        // An unset variable with no default skips the server rather than
        // sending the literal `${VAR}` (e.g. as a bearer token) to the remote.
        val missing = mutableSetOf<String>()
        val url = expandEnv(rawUrl, env, missing)
        val headers = rawHeaders.mapValues { (_, v) -> expandEnv(v, env, missing) }
        if (missing.isNotEmpty()) {
            val names = missing.sorted().joinToString()
            System.err.println("[ferryman] skipping server '$name': environment variable(s) not set: $names")
            return null
        }
        return ServerSpec.Http(name, url, headers)
    }

    private val ENV_REF = Regex("""\$\{([A-Za-z_][A-Za-z0-9_]*)(:-([^}]*))?}""")

    /** Replaces `${VAR}` and `${VAR:-default}`; records unresolved names in [missing]. */
    internal fun expandEnv(
        value: String,
        env: (String) -> String?,
        missing: MutableSet<String>,
    ): String =
        ENV_REF.replace(value) { m ->
            val varName = m.groupValues[1]
            val hasDefault = m.groups[2] != null
            val resolved = env(varName)
            when {
                resolved != null -> resolved
                hasDefault -> m.groupValues[3]
                else -> {
                    missing += varName
                    ""
                }
            }
        }
}

private fun JsonElement.asListOfStrings(): List<String>? = (this as? JsonArray)?.mapNotNull { (it as? JsonPrimitive)?.contentOrNull }

private fun JsonElement.asEnvMap(): Map<String, String>? = asStringMap()

private fun JsonElement.asHeadersMap(): Map<String, String>? = asStringMap()

private fun JsonElement.asStringMap(): Map<String, String>? =
    (this as? JsonObject)?.entries?.associate { (k, v) -> k to (v.jsonPrimitive.contentOrNull ?: "") }
