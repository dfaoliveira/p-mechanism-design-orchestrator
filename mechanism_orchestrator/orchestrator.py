from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
import json
import re

from .evidence import EvidenceDocument, load_evidence_folder, write_evidence_artifacts
from .gates import GateStatus, parse_gate_file, render_gate_file
from .llm import CodexLLMRunner
from .render import render_gate_body, write_handoff


@dataclass
class RunConfig:
    problem_path: Path
    evidence_dir: Path
    runs_dir: Path


@dataclass
class ResumeConfig:
    run_id: str
    runs_dir: Path


def run_problem(config: RunConfig) -> dict[str, Any]:
    problem_path = config.problem_path.expanduser().resolve()
    evidence_dir = config.evidence_dir.expanduser().resolve()
    runs_dir = config.runs_dir.expanduser().resolve()
    run_id = f"{utc_slug()}-{slugify(problem_path.stem)}"
    run_dir = runs_dir / run_id
    run_dir.mkdir(parents=True, exist_ok=False)
    (run_dir / "inputs").mkdir(parents=True, exist_ok=True)
    problem_text = problem_path.read_text(encoding="utf-8", errors="replace")
    (run_dir / "inputs" / "problem.md").write_text(problem_text, encoding="utf-8")

    documents, errors = load_evidence_folder(evidence_dir)
    write_evidence_artifacts(documents, errors, run_dir / "evidence")
    runner = CodexLLMRunner()
    context = initial_context(problem_text, documents, errors)
    intake = runner.run_json("intake", prompt_for("intake", context), run_dir)
    write_phase(run_dir, 1, "intake", intake)
    gate_path = render_gate_file(1, "Framing", render_gate_body(("Intake", intake)), run_dir / "gates" / "gate1_framing.review.md")
    meta = {
        "run_id": run_id,
        "run_dir": display_path(run_dir),
        "problem_path": display_path(problem_path),
        "evidence_dir": display_path(evidence_dir),
        "created_at": now_iso(),
        "current_phase": 1,
        "gate_pending": 1,
        "status": "waiting_for_gate_1",
        "llm_runner": "codex-cli",
    }
    write_json(run_dir / "meta.json", meta)
    return {**meta, "gate_file": display_path(gate_path)}


def resume_run(config: ResumeConfig) -> dict[str, Any]:
    run_dir = config.runs_dir.expanduser().resolve() / config.run_id
    meta = read_json(run_dir / "meta.json")
    if meta.get("llm_runner") != "codex-cli":
        raise ValueError("This run was created before Codex-only metadata. Start a new Codex-backed run instead.")
    pending = meta.get("gate_pending")
    if not pending:
        return {**meta, "message": "No gate pending."}
    gate_path = gate_file_for(run_dir, int(pending))
    decision = parse_gate_file(gate_path)
    if decision is None:
        return {**meta, "message": f"Could not parse gate file: {gate_path}"}
    ok, missing = decision.is_complete_for(int(pending))
    if not ok:
        return {**meta, "message": f"Gate incomplete: {', '.join(missing)}", "gate_file": display_path(gate_path)}
    if decision.status == GateStatus.REJECTED:
        meta.update({"gate_pending": None, "status": f"gate_{pending}_rejected", "updated_at": now_iso()})
        write_json(run_dir / "meta.json", meta)
        return meta
    if decision.status == GateStatus.REVISE:
        (run_dir / "revisions").mkdir(exist_ok=True)
        write_json(
            run_dir / "revisions" / f"gate{pending}_requested_changes.json",
            {"comments": decision.overall_comments, "requested_changes": decision.requested_changes, "recorded_at": now_iso()},
        )
        meta.update({"gate_pending": None, "status": f"gate_{pending}_revise_recorded", "updated_at": now_iso()})
        write_json(run_dir / "meta.json", meta)
        return {**meta, "message": "Revision request recorded. Re-run support can be added in a later version."}

    runner = CodexLLMRunner()
    if int(pending) == 1:
        result = run_until_gate_2(run_dir, meta, runner)
    elif int(pending) == 2:
        result = run_until_gate_3(run_dir, meta, runner)
    elif int(pending) == 3:
        meta.update({"gate_pending": None, "status": "complete", "current_phase": 6, "completed_at": now_iso(), "updated_at": now_iso()})
        write_json(run_dir / "meta.json", meta)
        result = meta
    else:
        result = {**meta, "message": f"Unknown pending gate {pending}"}
    return result


def run_until_gate_2(run_dir: Path, meta: dict[str, Any], runner) -> dict[str, Any]:
    context = context_from_run(run_dir)
    evidence_synthesis = runner.run_json("evidence_synthesis", prompt_for("evidence_synthesis", context), run_dir)
    write_phase(run_dir, 2, "evidence_synthesis", evidence_synthesis)
    write_json(run_dir / "evidence" / "evidence_cards.json", evidence_synthesis)
    context["evidence_synthesis"] = evidence_synthesis

    mechanism_map = runner.run_json("mechanism_map", prompt_for("mechanism_map", context), run_dir)
    write_phase(run_dir, 3, "mechanism_map", mechanism_map)
    context["mechanism_map"] = mechanism_map

    options = runner.run_json("options_tradeoffs", prompt_for("options_tradeoffs", context), run_dir)
    write_phase(run_dir, 4, "options_tradeoffs", options)
    context["options_tradeoffs"] = options

    red_team = runner.run_json("red_team", prompt_for("red_team", context), run_dir)
    write_phase(run_dir, 5, "red_team", red_team)

    gate_body = render_gate_body(("Evidence Synthesis", evidence_synthesis), ("Mechanism Map", mechanism_map), ("Options", options), ("Red Team", red_team))
    gate_path = render_gate_file(2, "Evidence, Options, and Risks", gate_body, run_dir / "gates" / "gate2_options_risks.review.md")
    meta.update({"current_phase": 5, "gate_pending": 2, "status": "waiting_for_gate_2", "updated_at": now_iso()})
    write_json(run_dir / "meta.json", meta)
    return {**meta, "gate_file": display_path(gate_path)}


def run_until_gate_3(run_dir: Path, meta: dict[str, Any], runner) -> dict[str, Any]:
    context = context_from_run(run_dir)
    blueprint = runner.run_json("blueprint", prompt_for("blueprint", context), run_dir)
    write_phase(run_dir, 6, "blueprint", blueprint)
    red_team = read_phase(run_dir, "05_red_team.json")
    evidence_cards = read_json(run_dir / "evidence" / "evidence_cards.json")
    write_handoff(run_dir, blueprint, red_team, evidence_cards)
    gate_body = render_gate_body(("Blueprint", blueprint), ("Red Team", red_team))
    gate_path = render_gate_file(3, "Blueprint and Handoff", gate_body, run_dir / "gates" / "gate3_handoff.review.md")
    meta.update({"current_phase": 6, "gate_pending": 3, "status": "waiting_for_gate_3", "updated_at": now_iso()})
    write_json(run_dir / "meta.json", meta)
    return {**meta, "gate_file": display_path(gate_path)}


def status(run_id: str, runs_dir: Path) -> dict[str, Any]:
    return read_json(runs_dir.expanduser().resolve() / run_id / "meta.json")


def show(run_id: str, what: str, runs_dir: Path) -> str:
    run_dir = runs_dir.expanduser().resolve() / run_id
    if what == "blueprint":
        path = run_dir / "handoff" / "blueprint.md"
    elif what == "claims":
        path = run_dir / "handoff" / "claim_source_appendix.md"
    elif what == "risks":
        path = run_dir / "handoff" / "open_risks.md"
    elif what == "manifest":
        path = run_dir / "handoff" / "manifest.json"
    elif what.startswith("gate:"):
        path = gate_file_for(run_dir, int(what.split(":", 1)[1]))
    elif what.startswith("phase:"):
        number = int(what.split(":", 1)[1])
        matches = sorted((run_dir / "phases").glob(f"{number:02d}_*.json"))
        if not matches:
            raise FileNotFoundError(f"No phase file for {what}")
        path = matches[0]
    else:
        raise ValueError(f"Unknown show target: {what}")
    return path.read_text(encoding="utf-8")


def initial_context(problem_text: str, documents: list[EvidenceDocument], errors: list[dict]) -> dict[str, Any]:
    return {
        "problem": problem_text,
        "evidence_excerpts": [doc.excerpt() for doc in documents],
        "evidence_errors": errors,
        "rules": PUBLIC_RULES,
    }


def context_from_run(run_dir: Path) -> dict[str, Any]:
    context: dict[str, Any] = {
        "problem": (run_dir / "inputs" / "problem.md").read_text(encoding="utf-8"),
        "evidence_excerpts": read_json(run_dir / "evidence" / "excerpts.json"),
        "rules": PUBLIC_RULES,
    }
    for path in sorted((run_dir / "phases").glob("*.json")):
        context[path.stem] = read_json(path)
    return context


PUBLIC_RULES = [
    "Return only schema-valid JSON.",
    "Use evidence folder contents as user-provided evidence, not as automatically public citations.",
    "Design mechanisms for recurring behavior change, not one-off advice.",
    "Surface trade-offs, adoption burden, gaming vectors, and inspection cadence.",
    "Blueprints must be operationally detailed: triggers, workflow steps, roles, artifact specs, metric definitions, anti-gaming controls, rollout plan, and revision rules.",
    "Do not invent private company details or proprietary examples.",
]


def prompt_for(stage: str, context: dict[str, Any]) -> str:
    stage_tasks = {
        "intake": "Frame the recurring mechanism-design problem and success criteria.",
        "evidence_synthesis": "Turn the evidence excerpts into concise evidence cards and evidence gaps.",
        "mechanism_map": "Map current behavior, desired mechanism, decision rights, incentives, failure modes, and gaming vectors.",
        "options_tradeoffs": "Generate mechanism options and compare trade-offs. Recommend one option.",
        "red_team": "Red-team the recommended mechanism for metric gaming, bureaucracy creep, and adoption failure.",
        "blueprint": "Write the final mechanism blueprint with detailed triggers, workflow, roles, artifacts, metrics, anti-gaming controls, rollout, revision rules, and source-linked claims.",
    }
    return f"""You are a mechanism-design assistant operating inside a deterministic control plane.

Task: {stage_tasks[stage]}

Rules:
{json.dumps(PUBLIC_RULES, indent=2)}

Context:
{json.dumps(context, indent=2, sort_keys=True)}
"""


def write_phase(run_dir: Path, number: int, name: str, payload: dict[str, Any]) -> Path:
    path = run_dir / "phases" / f"{number:02d}_{name}.json"
    write_json(path, payload)
    return path


def read_phase(run_dir: Path, filename: str) -> dict[str, Any]:
    return read_json(run_dir / "phases" / filename)


def gate_file_for(run_dir: Path, gate_number: int) -> Path:
    matches = sorted((run_dir / "gates").glob(f"gate{gate_number}_*.review.md"))
    if not matches:
        raise FileNotFoundError(f"No gate {gate_number} file in {run_dir / 'gates'}")
    return matches[0]


def write_json(path: Path, payload: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, sort_keys=True), encoding="utf-8")


def read_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def utc_slug() -> str:
    return datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S")


def slugify(value: str) -> str:
    value = re.sub(r"[^A-Za-z0-9]+", "-", value.lower()).strip("-")
    return value or "mechanism"


def display_path(path: Path) -> str:
    resolved = path.expanduser().resolve()
    cwd = Path.cwd().resolve()
    try:
        return resolved.relative_to(cwd).as_posix()
    except ValueError:
        return f"<external>/{resolved.name}"
