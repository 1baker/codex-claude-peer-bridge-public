"""Standalone parsers for recorded peer output; parsed content is untrusted."""

import json
import re
from typing import Any


class BridgeError(RuntimeError):
    """The recorded response could not be interpreted."""


def parse_json_object(stdout: str) -> dict[str, Any]:
    """Read a JSON object, allowing a final structured line after status text."""
    try:
        value = json.loads(stdout)
        if isinstance(value, dict):
            return value
    except json.JSONDecodeError:
        pass
    for line in reversed(stdout.splitlines()):
        try:
            value = json.loads(line)
        except json.JSONDecodeError:
            continue
        if isinstance(value, dict):
            return value
    raise BridgeError("peer returned malformed structured output")


def parse_collaboration_footer(answer: str) -> tuple[str, str, str]:
    """Project the recorded drift, suggestion, and verdict without acting on them."""
    drift_match = re.search(r"(?m)^DRIFT:[ \t]*(LOW|MEDIUM|HIGH)[ \t]*-?[ \t]*(.*)$", answer)
    next_match = re.search(r"(?m)^NEXT INSTRUCTION:[ \t]*(\S.*)$", answer)
    verdict_match = re.search(r"(?m)^COLLAB VERDICT:[ \t]*(CONTINUE|CHALLENGE|DONE)[ \t]*\r?$", answer)
    drift = drift_match.group(1) if drift_match else "MALFORMED"
    next_instruction = next_match.group(1).strip() if next_match else ""
    verdict = verdict_match.group(1) if verdict_match else "MALFORMED"
    return drift, next_instruction, verdict
