from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from pathlib import Path
import re

APPROVAL_START = "<!-- mechanism-approval-start -->"
APPROVAL_END = "<!-- mechanism-approval-end -->"


class GateStatus(str, Enum):
    PENDING = "pending"
    APPROVED = "approved"
    REJECTED = "rejected"
    REVISE = "revise"


@dataclass
class GateDecision:
    status: GateStatus
    scores: dict[str, int | None]
    overall_comments: str
    requested_changes: list[str]

    def is_complete_for(self, gate_number: int) -> tuple[bool, list[str]]:
        if self.status == GateStatus.PENDING:
            return False, ["status is pending"]
        required = required_scores(gate_number)
        missing = [key for key in required if not isinstance(self.scores.get(key), int) or not 1 <= int(self.scores[key]) <= 5]
        if self.status == GateStatus.APPROVED and not self.overall_comments.strip():
            missing.append("overall_comments")
        return len(missing) == 0, missing


def required_scores(gate_number: int) -> list[str]:
    if gate_number == 1:
        return ["problem_fit", "scope_clarity"]
    if gate_number == 2:
        return ["evidence_sufficiency", "risk_surfacing", "option_breadth"]
    if gate_number == 3:
        return ["handoff_clarity", "inspection_quality", "anti_gaming_quality"]
    return []


def render_gate_file(gate_number: int, title: str, body: str, path: Path) -> Path:
    checks = "\n".join(f"- {item}" for item in gate_checks(gate_number))
    score_lines = "\n".join(f"  {field}: null" for field in required_scores(gate_number))
    text = f"""# Gate {gate_number}: {title}

## What to check

{checks}

## Phase outputs

{body}

## Approval

Edit the block below. Set `status` to `approved`, `rejected`, or `revise`; fill required scores from 1 to 5; add comments.

{APPROVAL_START}
```yaml
status: pending
scores:
{score_lines}
overall_comments: ""
requested_changes: []
```
{APPROVAL_END}
"""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def parse_gate_file(path: Path) -> GateDecision | None:
    text = path.read_text(encoding="utf-8")
    match = re.search(rf"{re.escape(APPROVAL_START)}\s*```ya?ml\s*(.*?)\s*```\s*{re.escape(APPROVAL_END)}", text, re.S)
    if not match:
        return None
    block = match.group(1)
    status_match = re.search(r"^status:\s*([A-Za-z_\-]+)", block, re.M)
    status = GateStatus(status_match.group(1).strip()) if status_match else GateStatus.PENDING
    scores: dict[str, int | None] = {}
    for key, value in re.findall(r"^\s{2}([A-Za-z_\-]+):\s*([^\n]+)", block, re.M):
        value = value.strip()
        scores[key] = int(value) if value.isdigit() else None
    comments = parse_scalar(block, "overall_comments")
    requested = parse_requested_changes(block)
    return GateDecision(status=status, scores=scores, overall_comments=comments, requested_changes=requested)


def parse_scalar(block: str, key: str) -> str:
    match = re.search(rf"^{re.escape(key)}:\s*(.*)$", block, re.M)
    if not match:
        return ""
    value = match.group(1).strip()
    if len(value) >= 2 and value[0] == value[-1] == '"':
        return value[1:-1]
    return value


def parse_requested_changes(block: str) -> list[str]:
    inline = re.search(r"^requested_changes:\s*\[(.*?)\]", block, re.M)
    if inline:
        raw = inline.group(1).strip()
        if not raw:
            return []
        return [item.strip().strip('"\'') for item in raw.split(",") if item.strip()]
    section = re.search(r"^requested_changes:\s*$\n((?:\s*- .*\n?)*)", block, re.M)
    if not section:
        return []
    return [line.strip()[2:].strip() for line in section.group(1).splitlines() if line.strip().startswith("-")]


def gate_checks(gate_number: int) -> list[str]:
    if gate_number == 1:
        return ["Does the framing describe the real recurring problem?", "Are scope and stakeholders clear enough to gather evidence?"]
    if gate_number == 2:
        return ["Is evidence sufficient for a mechanism choice?", "Are options meaningfully different?", "Are gaming and bureaucracy risks surfaced?"]
    if gate_number == 3:
        return ["Is the blueprint actionable?", "Are inspection and revision paths clear?", "Are claim sources and risks visible?"]
    return ["Review the phase output."]
