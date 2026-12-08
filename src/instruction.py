"""Standing instructions and the record of their approval."""
import hashlib
import json
from dataclasses import asdict, dataclass


@dataclass(frozen=True)
class FromEvent:
    """An argument filled from a named field of the event. Always untrusted."""

    field: str


@dataclass(frozen=True)
class Step:
    tool: str
    arguments: tuple  # pairs of (name, fixed string or FromEvent)


@dataclass(frozen=True)
class Instruction:
    trigger: str
    steps: tuple

    def digest(self):
        """Identify the exact content that a person approved."""
        text = json.dumps(asdict(self), sort_keys=True, ensure_ascii=True)
        return hashlib.sha256(text.encode()).hexdigest()
