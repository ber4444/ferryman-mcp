"""
Thin adapter: call a ferryman skill and return its raw output plus a tool-call
trace.

Two invocation modes, selected at runtime:

  * "http" (default): POSTs to a running `ferry serve` HTTP channel. This is
    the programmatic entry point the eval-harness contract guarantees — both
    CLI and HTTP hit the same Orchestrator.runSkill, so HTTP is representative.
    Requires FERRY_HTTP_TOKEN (the server's inbound bearer-token auth).
  * "subprocess": shells out to the installed `ferry run` CLI. Used when no
    server is running (e.g. CI without a long-lived process).

The harness degrades gracefully: if neither a server nor the binary is
available, invoke() raises a clear error rather than returning fake output —
the hard rule is "never fabricate what it found".
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

DEFAULT_SKILL = "chess-opening-coach"
DEFAULT_HTTP_URL = os.environ.get("FERRY_HTTP_URL", "http://localhost:8080")
DEFAULT_BINARY = os.environ.get("FERRY_BINARY", "ferry")
# Bearer token the HTTP channel requires on POST /invoke (inbound auth). Set by
# `ferry serve`'s --api-key / FERRY_HTTP_TOKEN; read here so the harness clears
# the server's auth gate without any extra wiring. None only works if the server
# was started without auth — which current `ferry serve` refuses to do.
DEFAULT_HTTP_TOKEN = os.environ.get("FERRY_HTTP_TOKEN")
# Longer than ferry's own 300s limit on one provider request, so a slow reply is
# not killed from outside while the model is still writing it.
TIMEOUT_SECONDS = 360


@dataclass
class InvocationResult:
    """Raw output of one skill invocation."""

    output: str
    provider: str
    model: str
    tool_calls: list[str] = field(default_factory=list)
    latency_ms: int | None = None
    error: str | None = None
    # Real token counts from the provider's `usage` block, threaded through the
    # Kotlin side (SkillResult → channel). When present, cost is exact; when
    # None (provider reported no usage, or an error row), the scorecard falls
    # back to the chars/4 estimate.
    input_tokens: int | None = None
    output_tokens: int | None = None
    # Character counts of the input payload and output text. Used only as the
    # fallback token estimate when real `usage` data is absent.
    input_chars: int = 0
    output_chars: int = 0

    @property
    def ok(self) -> bool:
        return self.error is None


def invoke(
    skill_input: dict[str, Any],
    *,
    skill: str = DEFAULT_SKILL,
    provider: str | None = None,
    mode: str = "auto",
    http_url: str = DEFAULT_HTTP_URL,
    binary: str = DEFAULT_BINARY,
    http_token: str | None = DEFAULT_HTTP_TOKEN,
) -> InvocationResult:
    """
    Invoke a ferryman skill and return its raw output.

    Args:
        skill_input: the input dict passed to the skill (e.g. {"fen": ..., "question": ...}).
        skill: the skill name to run.
        provider: optional provider id override; None uses the skill's hint or config default.
        mode: "http" | "subprocess" | "auto" (auto tries http then falls back to subprocess).
        http_url: base URL of a running `ferry serve` instance.
        binary: name/path of the installed ferry CLI for subprocess mode.
        http_token: bearer token the HTTP channel requires (FERRY_HTTP_TOKEN).
            Ignored in subprocess mode.

    Returns:
        InvocationResult with the skill's output text and routing metadata.
    """
    import time

    started = time.monotonic()
    result = _dispatch(skill_input, skill, provider, mode, http_url, binary, http_token)
    result.latency_ms = int((time.monotonic() - started) * 1000)
    # Record char counts so the scorecard can estimate cost. The input payload
    # is what we sent (serialized); the output is what came back.
    result.input_chars = len(json.dumps(skill_input))
    result.output_chars = len(result.output)
    return result


def _dispatch(
    skill_input: dict[str, Any],
    skill: str,
    provider: str | None,
    mode: str,
    http_url: str,
    binary: str,
    http_token: str | None,
) -> InvocationResult:
    """Select and run the invocation mode. Timed by the caller."""
    if mode == "auto":
        try:
            return _invoke_http(skill_input, skill, provider, http_url, http_token)
        except (ConnectionError, RuntimeError) as http_err:
            try:
                return _invoke_subprocess(skill_input, skill, provider, binary)
            except FileNotFoundError as e:
                raise RuntimeError(
                    f"Neither HTTP channel ({http_url}) nor ferry binary ({binary}) "
                    f"available. HTTP error: {http_err}; subprocess error: {e}.",
                ) from e
    elif mode == "http":
        return _invoke_http(skill_input, skill, provider, http_url, http_token)
    elif mode == "subprocess":
        return _invoke_subprocess(skill_input, skill, provider, binary)
    raise ValueError(f"unknown mode: {mode!r} (expected 'http', 'subprocess', or 'auto')")


def _invoke_http(
    skill_input: dict[str, Any],
    skill: str,
    provider: str | None,
    http_url: str,
    http_token: str | None,
) -> InvocationResult:
    """POST to the HTTP channel's /invoke endpoint."""
    # urllib is stdlib — no dependency required for the default adapter.
    import urllib.error
    import urllib.request

    if not http_token:
        raise ConnectionError(
            "ferry HTTP channel requires FERRY_HTTP_TOKEN but it is not set "
            "(the server rejects unauthenticated requests). Export it or use --mode subprocess.",
        )
    payload = {"skill": skill, "input": json.dumps(skill_input)}
    if provider:
        payload["provider"] = provider
    data = json.dumps(payload).encode()
    req = urllib.request.Request(
        f"{http_url.rstrip('/')}/invoke",
        data=data,
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {http_token}",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT_SECONDS) as resp:
            body = json.loads(resp.read().decode())
    except urllib.error.HTTPError as e:
        # A 401 here means the token we sent was wrong (not that the server is
        # unreachable) — surface that distinctly so auto-mode falls back to
        # subprocess rather than treating auth failure as a transient blip.
        if e.code == 401:
            raise ConnectionError(
                f"ferry HTTP channel rejected the bearer token (401 at {http_url}). "
                "Check FERRY_HTTP_TOKEN matches the server's --api-key.",
            ) from e
        raise ConnectionError(f"ferry HTTP channel error {e.code} at {http_url}: {e.reason}") from e
    except urllib.error.URLError as e:
        raise ConnectionError(f"ferry HTTP channel not reachable at {http_url}: {e}") from e
    return InvocationResult(
        output=body.get("output", ""),
        provider=body.get("provider", "unknown"),
        model=body.get("model", "unknown"),
        tool_calls=body.get("toolCalls", []),
        input_tokens=body.get("inputTokens"),
        output_tokens=body.get("outputTokens"),
    )


def _invoke_subprocess(
    skill_input: dict[str, Any],
    skill: str,
    provider: str | None,
    binary: str,
) -> InvocationResult:
    """Shell out to the installed ferry CLI's `run` command."""
    # Resolve the binary: check PATH first, then the Gradle install location.
    resolved = binary
    if shutil.which(binary) is None:
        gradle_path = Path(__file__).resolve().parent.parent / "build" / "install" / "ferry" / "bin" / "ferry"
        if gradle_path.exists():
            resolved = str(gradle_path)
        else:
            raise FileNotFoundError(f"ferry binary not found on PATH or at {gradle_path}")
    cmd = [resolved, "run", "--skill", skill, "--input", json.dumps(skill_input)]
    if provider:
        cmd += ["--provider", provider]
    try:
        completed = subprocess.run(cmd, capture_output=True, text=True, timeout=TIMEOUT_SECONDS)
    except subprocess.TimeoutExpired:
        # A hung ferry process used to crash the whole eval batch. Record it
        # as a per-case error so the runner's loop continues to the next case.
        return InvocationResult(
            output="",
            provider=provider or "unknown",
            model="unknown",
            error=f"ferry subprocess timed out after {TIMEOUT_SECONDS}s (cmd: {' '.join(cmd)})",
        )
    if completed.returncode != 0:
        return InvocationResult(
            output="",
            provider=provider or "unknown",
            model="unknown",
            error=completed.stderr.strip() or f"ferry exited {completed.returncode}",
        )
    # The CLI prints a `{"_meta":{...}}` JSON line to stdout first (provider,
    # model, token counts), then the answer text. Split them off so we carry
    # real token counts instead of a chars/4 estimate. If the first line isn't
    # a _meta line (old binary / unexpected output) we fall back to treating the
    # whole stdout as output, matching the pre-metadata behaviour.
    return _parse_subprocess_output(completed.stdout, provider)


def _parse_subprocess_output(
    stdout: str,
    provider: str | None,
) -> InvocationResult:
    """
    Split ferry CLI stdout into routing metadata and the answer text.

    The CLI emits a ``{"_meta":{...}}`` JSON line carrying provider, model and
    real token counts, followed by the answer text. It is *not* guaranteed to be
    the very first line: the JVM logger prints a
    ``kotlin-logging: initializing...`` banner to stdout ahead of it. So we scan
    the leading lines for the _meta payload, discard any noise lines before it,
    and treat everything after it as the answer. When no _meta line is present
    (older binary / unexpected output) the whole stdout is the answer so we
    degrade gracefully.
    """
    lines = stdout.splitlines()
    for i, line in enumerate(lines):
        meta = _maybe_meta(line)
        if meta is None:
            continue
        meta_obj = meta["_meta"]
        rest = "\n".join(lines[i + 1 :])
        return InvocationResult(
            output=rest.strip(),
            provider=meta_obj.get("provider", provider or "unknown"),
            model=meta_obj.get("model", "unknown"),
            input_tokens=meta_obj.get("inputTokens"),
            output_tokens=meta_obj.get("outputTokens"),
        )
    # No metadata line anywhere — treat the entire stdout as output (legacy path).
    return InvocationResult(
        output=stdout.strip(),
        provider=provider or "unknown",
        model="unknown",
    )


def _maybe_meta(line: str) -> dict[str, Any] | None:
    """Return the parsed _meta object if ``line`` is a ``{"_meta":{...}}`` JSON line."""
    stripped = line.strip()
    if not stripped.startswith("{"):
        return None
    try:
        parsed = json.loads(stripped)
    except json.JSONDecodeError:
        return None
    if not isinstance(parsed, dict) or not isinstance(parsed.get("_meta"), dict):
        return None
    return parsed
