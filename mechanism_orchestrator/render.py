from __future__ import annotations

from pathlib import Path
from typing import Any
import json


def md_list(items: list[str]) -> str:
    return "\n".join(f"- {item}" for item in items) if items else "- None recorded."


def render_json_summary(title: str, payload: dict[str, Any]) -> str:
    lines = [f"# {title}", ""]
    for key, value in payload.items():
        label = key.replace("_", " ").title()
        lines.append(f"## {label}")
        if isinstance(value, list):
            if value and isinstance(value[0], dict):
                for item in value:
                    name = item.get("name") or item.get("option_id") or item.get("claim_id") or item.get("evidence_id") or "Item"
                    lines.append(f"- **{name}**: {json.dumps(item, ensure_ascii=False)}")
            else:
                lines.append(md_list([str(item) for item in value]))
        elif isinstance(value, dict):
            lines.append("```json")
            lines.append(json.dumps(value, indent=2, sort_keys=True))
            lines.append("```")
        else:
            lines.append(str(value))
        lines.append("")
    return "\n".join(lines).strip() + "\n"


def render_gate_body(*payloads: tuple[str, dict[str, Any]]) -> str:
    return "\n\n".join(render_json_summary(title, payload) for title, payload in payloads)


def write_handoff(run_dir: Path, blueprint: dict[str, Any], red_team: dict[str, Any], evidence_cards: dict[str, Any]) -> None:
    handoff = run_dir / "handoff"
    handoff.mkdir(parents=True, exist_ok=True)
    (handoff / "blueprint.md").write_text(render_blueprint(blueprint), encoding="utf-8")
    (handoff / "open_risks.md").write_text(render_open_risks(blueprint, red_team), encoding="utf-8")
    (handoff / "claim_source_appendix.md").write_text(render_claim_source_appendix(blueprint, evidence_cards), encoding="utf-8")
    (handoff / "artifact_inventory.md").write_text(render_artifact_inventory(blueprint), encoding="utf-8")
    manifest = {
        "blueprint_title": blueprint.get("title"),
        "handoff_files": sorted(path.name for path in handoff.iterdir() if path.name != "manifest.json"),
        "claim_count": len(blueprint.get("claims", [])),
        "risk_count": len(blueprint.get("risks", [])),
        "artifact_count": len(blueprint.get("artifact_specs") or blueprint.get("artifacts", [])),
    }
    (handoff / "manifest.json").write_text(json.dumps(manifest, indent=2, sort_keys=True), encoding="utf-8")


def render_blueprint(blueprint: dict[str, Any]) -> str:
    return f"""# {blueprint.get('title', 'Mechanism Blueprint')}

## Purpose
{blueprint.get('purpose', '')}

## Chosen Mechanism
{blueprint.get('chosen_mechanism', '')}

## Operating Cadence
{blueprint.get('operating_cadence', '')}

## Owners
{md_list(blueprint.get('owners', []))}

## Artifacts
{md_list(blueprint.get('artifacts', []))}

## Success Metrics
{md_list(blueprint.get('success_metrics', []))}

## Trigger Conditions
{md_list(blueprint.get('trigger_conditions', []))}

## Workflow
{render_workflow_steps(blueprint.get('workflow_steps', []))}

## Roles And Decision Rights
{render_roles(blueprint.get('roles', []))}

## Artifact Specifications
{render_artifact_specs(blueprint.get('artifact_specs', []))}

## Metric Definitions
{render_metric_definitions(blueprint.get('metric_definitions', []))}

## Anti-Gaming Controls
{render_anti_gaming_controls(blueprint.get('anti_gaming_controls', []))}

## Rollout Plan
{render_rollout_plan(blueprint.get('rollout_plan', []))}

## Inspection Plan
{blueprint.get('inspection_plan', '')}

## Revision Plan
{blueprint.get('revision_plan', '')}

## Revision Rules
{render_revision_rules(blueprint.get('revision_rules', []))}
"""


def render_workflow_steps(steps: list[dict[str, Any]]) -> str:
    if not steps:
        return "1. None recorded."
    lines: list[str] = []
    for index, step in enumerate(steps, start=1):
        lines.append(f"{index}. **{step.get('name', 'Step')}** ({step.get('step_id', 'step')})")
        lines.append(f"   - Trigger: {step.get('trigger', '')}")
        lines.append(f"   - Owner: {step.get('owner', '')}")
        lines.append(f"   - Action: {step.get('action', '')}")
        lines.append(f"   - Output: {step.get('output', '')}")
        lines.append(f"   - Evidence used: {', '.join(step.get('evidence_used', [])) or 'None recorded.'}")
        lines.append(f"   - Exit criteria: {step.get('exit_criteria', '')}")
    return "\n".join(lines)


def render_roles(roles: list[dict[str, Any]]) -> str:
    if not roles:
        return "- None recorded."
    lines: list[str] = []
    for role in roles:
        lines.append(f"- **{role.get('role', 'Role')}**")
        lines.append(f"  - Responsibilities: {'; '.join(role.get('responsibilities', []))}")
        lines.append(f"  - Decision rights: {'; '.join(role.get('decision_rights', []))}")
    return "\n".join(lines)


def render_artifact_specs(specs: list[dict[str, Any]]) -> str:
    if not specs:
        return "- None recorded."
    lines: list[str] = []
    for spec in specs:
        lines.append(f"- **{spec.get('artifact', 'Artifact')}**")
        lines.append(f"  - Purpose: {spec.get('purpose', '')}")
        lines.append(f"  - Owner: {spec.get('owner', '')}")
        lines.append(f"  - Required fields: {'; '.join(spec.get('required_fields', []))}")
        lines.append(f"  - Update cadence: {spec.get('update_cadence', '')}")
    return "\n".join(lines)


def render_metric_definitions(metrics: list[dict[str, Any]]) -> str:
    if not metrics:
        return "- None recorded."
    lines: list[str] = []
    for metric in metrics:
        lines.append(f"- **{metric.get('metric', 'Metric')}**")
        lines.append(f"  - Definition: {metric.get('definition', '')}")
        lines.append(f"  - Target signal: {metric.get('target_signal', '')}")
        lines.append(f"  - Gaming risk: {metric.get('gaming_risk', '')}")
        lines.append(f"  - Inspection cadence: {metric.get('inspection_cadence', '')}")
    return "\n".join(lines)


def render_anti_gaming_controls(controls: list[dict[str, Any]]) -> str:
    if not controls:
        return "- None recorded."
    lines: list[str] = []
    for control in controls:
        lines.append(f"- **{control.get('risk', 'Risk')}**")
        lines.append(f"  - Control: {control.get('control', '')}")
        lines.append(f"  - Owner: {control.get('owner', '')}")
        lines.append(f"  - Inspection method: {control.get('inspection_method', '')}")
    return "\n".join(lines)


def render_rollout_plan(phases: list[dict[str, Any]]) -> str:
    if not phases:
        return "1. None recorded."
    lines: list[str] = []
    for index, phase in enumerate(phases, start=1):
        lines.append(f"{index}. **{phase.get('phase', 'Phase')}** ({phase.get('duration', '')})")
        lines.append(f"   - Actions: {'; '.join(phase.get('actions', []))}")
        lines.append(f"   - Exit criteria: {phase.get('exit_criteria', '')}")
    return "\n".join(lines)


def render_revision_rules(rules: list[dict[str, Any]]) -> str:
    if not rules:
        return "- None recorded."
    lines: list[str] = []
    for rule in rules:
        lines.append(f"- **Trigger:** {rule.get('trigger', '')}")
        lines.append(f"  - Review owner: {rule.get('review_owner', '')}")
        lines.append(f"  - Action: {rule.get('action', '')}")
        lines.append(f"  - Record to update: {rule.get('record_to_update', '')}")
    return "\n".join(lines)


def render_open_risks(blueprint: dict[str, Any], red_team: dict[str, Any]) -> str:
    return f"""# Open Risks

## Blueprint Risks
{md_list(blueprint.get('risks', []))}

## Gaming Risks
{md_list(red_team.get('gaming_risks', []))}

## Bureaucracy Risks
{md_list(red_team.get('bureaucracy_risks', []))}

## Mitigations
{md_list(red_team.get('mitigations', []))}

## Residual Risks
{md_list(red_team.get('residual_risks', []))}
"""


def render_claim_source_appendix(blueprint: dict[str, Any], evidence_cards: dict[str, Any]) -> str:
    cards_by_source: dict[str, list[dict[str, Any]]] = {}
    for card in evidence_cards.get("evidence_cards", []):
        cards_by_source.setdefault(card.get("source_id"), []).append(card)
    lines = ["# Claim-Source Appendix", ""]
    for claim in blueprint.get("claims", []):
        lines.append(f"## {claim.get('claim_id')}: {claim.get('claim')}")
        source_ids = claim.get("source_ids", [])
        if not source_ids:
            lines.append("- No source linked.")
        for source_id in source_ids:
            cards = cards_by_source.get(source_id, [])
            if not cards:
                lines.append(f"- {source_id}: Evidence card not found in synthesized evidence.")
            for card in cards:
                summary = card.get("summary", "Evidence card not found in synthesized evidence.")
                lines.append(f"- {source_id}: {summary}")
        lines.append("")
    return "\n".join(lines).strip() + "\n"


def render_artifact_inventory(blueprint: dict[str, Any]) -> str:
    lines = ["# Artifact Inventory", ""]
    artifact_specs = blueprint.get("artifact_specs", [])
    if artifact_specs:
        for spec in artifact_specs:
            fields = ", ".join(spec.get("required_fields", [])) or "No required fields recorded."
            lines.append(f"- **{spec.get('artifact', 'Artifact')}**")
            lines.append(f"  - Purpose: {spec.get('purpose', '')}")
            lines.append(f"  - Owner: {spec.get('owner', '')}")
            lines.append(f"  - Required fields: {fields}")
            lines.append(f"  - Update cadence: {spec.get('update_cadence', '')}")
    else:
        for artifact in blueprint.get("artifacts", []):
            lines.append(f"- **{artifact}**: downstream builder should create this artifact from the blueprint and inspection plan.")
    if len(lines) == 2:
        lines.append("- No artifacts specified.")
    return "\n".join(lines) + "\n"
