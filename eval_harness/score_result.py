"""The pass/fail verdict every scorer returns, shared by all skills."""
from __future__ import annotations

from dataclasses import dataclass


@dataclass
class ScoreResult:
    """One scorer's verdict on one golden case."""

    key: str
    passed: bool
    reason: str

    def as_dict(self) -> dict[str, object]:
        return {"key": self.key, "passed": self.passed, "reason": self.reason}
