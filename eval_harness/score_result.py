"""The pass/fail verdict every scorer returns, and the blank-reply rule, shared by all skills."""
from __future__ import annotations

import re
from dataclasses import dataclass

# Starts the `error` of every row whose model answered with nothing.
BLANK_REPLY = "blank reply"

# Closed, or cut off before it closed.
_THINK_BLOCK = re.compile(r"<think>.*?(?:</think>|\Z)", re.IGNORECASE | re.DOTALL)


def is_blank_reply(output: str | None) -> bool:
    """True when the user would see nothing: empty, whitespace, or only <think> text."""
    return not _THINK_BLOCK.sub("", output or "").strip()


@dataclass
class ScoreResult:
    """One scorer's verdict on one golden case."""

    key: str
    passed: bool
    reason: str

    def as_dict(self) -> dict[str, object]:
        return {"key": self.key, "passed": self.passed, "reason": self.reason}
