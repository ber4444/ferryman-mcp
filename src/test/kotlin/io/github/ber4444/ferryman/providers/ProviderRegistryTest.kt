package io.github.ber4444.ferryman.providers

import io.github.ber4444.ferryman.config.FerryConfig
import io.github.ber4444.ferryman.config.ProviderConfig
import io.github.ber4444.ferryman.config.ProviderType
import kotlin.test.Test
import kotlin.test.assertEquals
import kotlin.test.assertSame

class ProviderRegistryTest {
    /** Each provider owns an HTTP client, so a new one per request leaks sockets. */
    @Test
    fun `the same provider instance is reused across requests`() {
        var created = 0
        val entry = ProviderConfig("gemini", ProviderType.OPENAI_COMPATIBLE, "http://unused", "m", "KEY")
        val registry =
            ProviderRegistry(
                config = FerryConfig(listOf(entry), "gemini"),
                factory = { _, _ ->
                    created++
                    object : LlmProvider {
                        override val id = "gemini"
                        override val model = "m"

                        override suspend fun complete(request: CompletionRequest) = CompletionResult("ok")
                    }
                },
                envLookup = { "key" },
            )

        assertSame(registry.get("gemini"), registry.get("gemini"))
        assertEquals(1, created)
    }
}
