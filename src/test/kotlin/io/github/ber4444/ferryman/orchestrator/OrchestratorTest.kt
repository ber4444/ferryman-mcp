package io.github.ber4444.ferryman.orchestrator

import io.github.ber4444.ferryman.config.FerryConfig
import io.github.ber4444.ferryman.config.ProviderConfig
import io.github.ber4444.ferryman.config.ProviderType
import io.github.ber4444.ferryman.host.McpHost
import io.github.ber4444.ferryman.host.ServerSpec
import io.github.ber4444.ferryman.logging.RoutingLogger
import io.github.ber4444.ferryman.providers.CompletionRequest
import io.github.ber4444.ferryman.providers.CompletionResult
import io.github.ber4444.ferryman.providers.LlmProvider
import io.github.ber4444.ferryman.providers.ProviderRegistry
import io.github.ber4444.ferryman.skills.SkillLoader
import kotlinx.coroutines.runBlocking
import java.nio.file.Files
import kotlin.test.AfterTest
import kotlin.test.Test
import kotlin.test.assertEquals
import kotlin.test.assertTrue

class OrchestratorTest {
    private val tmp = Files.createTempDirectory("ferry-orch-test")
    private val skillsDir = tmp.resolve("skills")
    private val logPath = tmp.resolve("routing.jsonl")

    @AfterTest
    fun cleanup() {
        tmp.toFile().deleteRecursively()
    }

    @Test
    fun `runSkill returns error text for unknown skill`() =
        runBlocking {
            val orchestrator = buildOrchestrator(FakeProvider("zai-glm", "glm-5.2"))
            val result = orchestrator.runSkill("missing", "anything")
            assertTrue(result.output.contains("not found"))
        }

    @Test
    fun `runSkill runs skill against provider when no tools are requested`() {
        Files.createDirectories(skillsDir.resolve("hello-repo"))
        Files.writeString(
            skillsDir.resolve("hello-repo").resolve("SKILL.md"),
            """
            ---
            name: hello-repo
            description: test
            ---
            You are a summariser.
            """.trimIndent(),
        )
        val provider = FakeProvider("zai-glm", "glm-5.2", response = CompletionResult(output = "summary!"))
        val orchestrator = buildOrchestrator(provider)

        val result = runBlocking { orchestrator.runSkill("hello-repo", "summarise") }

        assertEquals("summary!", result.output)
        assertEquals("zai-glm", result.provider)
        assertEquals("glm-5.2", result.model)
    }

    @Test
    fun `runSkill writes a routing log line on success`() {
        Files.createDirectories(skillsDir.resolve("hello-repo"))
        Files.writeString(
            skillsDir.resolve("hello-repo").resolve("SKILL.md"),
            "---\nname: hello-repo\ndescription: t\n---\nBody",
        )
        val orchestrator =
            buildOrchestrator(
                FakeProvider("zai-glm", "glm-5.2", CompletionResult(output = "ok")),
            )
        runBlocking { orchestrator.runSkill("hello-repo", "input") }
        assertTrue(Files.exists(logPath))
        val line = Files.readString(logPath)
        assertTrue(line.contains("\"skill\":\"hello-repo\""))
        assertTrue(line.contains("\"outcome\":\"ok\""))
    }

    @Test
    fun `runSkill never connects tool servers for a skill that opts out`() {
        val dir = Files.createDirectories(skillsDir.resolve("no-tools"))
        Files.writeString(dir.resolve("SKILL.md"), "---\nname: no-tools\ntools: none\n---\nBody")
        val broken = ServerSpec.Stdio(name = "broken", command = "/does/not/exist", args = emptyList(), env = emptyMap())
        val provider = FakeProvider("gemini", "m", CompletionResult(output = "ok"))
        val result = runBlocking { buildOrchestrator(provider, McpHost(listOf(broken))).runSkill("no-tools", "x") }
        assertEquals("ok", result.output)
    }

    @Test
    fun `runSkill writes error outcome when provider throws`() {
        Files.createDirectories(skillsDir.resolve("boom"))
        Files.writeString(
            skillsDir.resolve("boom").resolve("SKILL.md"),
            "---\nname: boom\ndescription: t\n---\nBody",
        )
        val orchestrator = buildOrchestrator(ThrowingProvider("zai-glm", "glm-5.2"))
        var threw = false
        try {
            runBlocking { orchestrator.runSkill("boom", "x") }
        } catch (e: RuntimeException) {
            threw = true
        }
        assertTrue(threw)
        val line = Files.readString(logPath)
        assertTrue(line.contains("\"outcome\":\"error\""))
    }

    private fun buildOrchestrator(
        provider: LlmProvider,
        // Empty host by default: no real MCP servers spawned.
        host: McpHost = McpHost(emptyList()),
    ): Orchestrator {
        val config =
            FerryConfig(
                providers =
                    listOf(
                        ProviderConfig(
                            id = provider.id,
                            type = ProviderType.OPENAI_COMPATIBLE,
                            baseUrl = "http://unused",
                            model = provider.model,
                            apiKeyEnv = "TEST_KEY",
                        ),
                    ),
                defaultProviderId = provider.id,
            )
        // Inject both the fake provider factory and a stub env lookup so the
        // registry returns our provider without any real env var.
        val registry =
            ProviderRegistry(
                config = config,
                factory = { _, _ -> provider },
                envLookup = { "test-key" },
            )
        return Orchestrator(
            skills = SkillLoader(skillsDir),
            host = host,
            providers = registry,
            logger = RoutingLogger(logPath),
        )
    }
}

private class FakeProvider(
    override val id: String,
    override val model: String,
    private val response: CompletionResult = CompletionResult(output = ""),
) : LlmProvider {
    override suspend fun complete(request: CompletionRequest): CompletionResult = response
}

private class ThrowingProvider(
    override val id: String,
    override val model: String,
) : LlmProvider {
    override suspend fun complete(request: CompletionRequest): CompletionResult = throw RuntimeException("provider failed")
}
