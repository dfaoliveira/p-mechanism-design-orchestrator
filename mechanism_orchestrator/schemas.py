from __future__ import annotations

from typing import Any

STRING = {"type": "string"}
STRING_ARRAY = {"type": "array", "items": STRING}
BOOLEAN = {"type": "boolean"}


def strict_object(properties: dict[str, Any]) -> dict[str, Any]:
    return {"type": "object", "required": list(properties.keys()), "properties": properties, "additionalProperties": False}


def strict_array(properties: dict[str, Any], min_items: int | None = None) -> dict[str, Any]:
    schema: dict[str, Any] = {"type": "array", "items": strict_object(properties)}
    if min_items is not None:
        schema["minItems"] = min_items
    return schema


def string_array(min_items: int | None = None) -> dict[str, Any]:
    schema: dict[str, Any] = {"type": "array", "items": STRING}
    if min_items is not None:
        schema["minItems"] = min_items
    return schema


def object_schema(title: str, properties: dict[str, Any]) -> dict[str, Any]:
    return {
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "title": title,
        "type": "object",
        "required": list(properties.keys()),
        "properties": properties,
        "additionalProperties": False,
    }


SCHEMAS: dict[str, dict[str, Any]] = {
    "intake": object_schema(
        "IntakeFraming",
        {
            "problem_statement": STRING,
            "desired_behavior": STRING,
            "scope_boundaries": STRING_ARRAY,
            "stakeholders": STRING_ARRAY,
            "success_criteria": STRING_ARRAY,
            "open_questions": STRING_ARRAY,
        },
    ),
    "evidence_synthesis": object_schema(
        "EvidenceSynthesis",
        {
            "evidence_cards": strict_array(
                {
                    "evidence_id": STRING,
                    "source_id": STRING,
                    "summary": STRING,
                    "claim_supported": STRING,
                    "confidence": STRING,
                    "notes": STRING,
                }
            ),
            "evidence_gaps": STRING_ARRAY,
        },
    ),
    "mechanism_map": object_schema(
        "MechanismMap",
        {
            "current_mechanism": STRING,
            "desired_mechanism": STRING,
            "decision_rights": STRING_ARRAY,
            "incentives": STRING_ARRAY,
            "failure_modes": STRING_ARRAY,
            "gaming_vectors": STRING_ARRAY,
        },
    ),
    "options_tradeoffs": object_schema(
        "OptionsTradeoffs",
        {
            "options": strict_array(
                {
                    "option_id": STRING,
                    "name": STRING,
                    "description": STRING,
                    "tradeoffs": STRING_ARRAY,
                    "adoption_cost": STRING,
                    "risks": STRING_ARRAY,
                }
            ),
            "recommended_option_id": STRING,
            "rationale": STRING,
        },
    ),
    "red_team": object_schema(
        "RedTeamReview",
        {
            "gaming_risks": STRING_ARRAY,
            "bureaucracy_risks": STRING_ARRAY,
            "mitigations": STRING_ARRAY,
            "residual_risks": STRING_ARRAY,
            "send_back": BOOLEAN,
        },
    ),
    "blueprint": object_schema(
        "MechanismBlueprint",
        {
            "title": STRING,
            "purpose": STRING,
            "chosen_mechanism": STRING,
            "operating_cadence": STRING,
            "owners": STRING_ARRAY,
            "artifacts": STRING_ARRAY,
            "success_metrics": STRING_ARRAY,
            "trigger_conditions": string_array(4),
            "workflow_steps": strict_array(
                {
                    "step_id": STRING,
                    "name": STRING,
                    "trigger": STRING,
                    "owner": STRING,
                    "action": STRING,
                    "output": STRING,
                    "evidence_used": STRING_ARRAY,
                    "exit_criteria": STRING,
                },
                min_items=6,
            ),
            "roles": strict_array(
                {
                    "role": STRING,
                    "responsibilities": string_array(2),
                    "decision_rights": string_array(1),
                },
                min_items=4,
            ),
            "artifact_specs": strict_array(
                {
                    "artifact": STRING,
                    "purpose": STRING,
                    "owner": STRING,
                    "required_fields": string_array(3),
                    "update_cadence": STRING,
                },
                min_items=4,
            ),
            "metric_definitions": strict_array(
                {
                    "metric": STRING,
                    "definition": STRING,
                    "target_signal": STRING,
                    "gaming_risk": STRING,
                    "inspection_cadence": STRING,
                },
                min_items=5,
            ),
            "anti_gaming_controls": strict_array(
                {
                    "risk": STRING,
                    "control": STRING,
                    "owner": STRING,
                    "inspection_method": STRING,
                },
                min_items=5,
            ),
            "rollout_plan": strict_array(
                {
                    "phase": STRING,
                    "duration": STRING,
                    "actions": string_array(2),
                    "exit_criteria": STRING,
                },
                min_items=3,
            ),
            "inspection_plan": STRING,
            "revision_plan": STRING,
            "revision_rules": strict_array(
                {
                    "trigger": STRING,
                    "review_owner": STRING,
                    "action": STRING,
                    "record_to_update": STRING,
                },
                min_items=4,
            ),
            "claims": strict_array({"claim_id": STRING, "claim": STRING, "source_ids": STRING_ARRAY}),
            "risks": STRING_ARRAY,
        },
    ),
}


def validate_stage_payload(stage: str, payload: dict[str, Any]) -> None:
    schema = SCHEMAS[stage]
    missing = [key for key in schema["required"] if key not in payload]
    if missing:
        raise ValueError(f"{stage} payload missing required fields: {missing}")
    if stage == "blueprint":
        validate_blueprint_depth(payload)


def validate_blueprint_depth(payload: dict[str, Any]) -> None:
    minimums = {
        "trigger_conditions": 4,
        "workflow_steps": 6,
        "roles": 4,
        "artifact_specs": 4,
        "metric_definitions": 5,
        "anti_gaming_controls": 5,
        "rollout_plan": 3,
        "revision_rules": 4,
    }
    shallow = [
        f"{key} requires at least {minimum}, got {len(payload.get(key, [])) if isinstance(payload.get(key), list) else 0}"
        for key, minimum in minimums.items()
        if not isinstance(payload.get(key), list) or len(payload.get(key, [])) < minimum
    ]
    if shallow:
        raise ValueError("blueprint payload is too shallow: " + "; ".join(shallow))


def write_schema(stage: str, path) -> None:
    import json

    path.write_text(json.dumps(SCHEMAS[stage], indent=2, sort_keys=True), encoding="utf-8")
