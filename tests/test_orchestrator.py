from __future__ import annotations

import json
from pathlib import Path
import tempfile
import unittest

import mechanism_orchestrator.orchestrator as orchestrator_module
from mechanism_orchestrator.orchestrator import ResumeConfig, RunConfig, resume_run, run_problem, show, status
from mechanism_orchestrator.schemas import validate_stage_payload


PROJECT_ROOT = Path(__file__).resolve().parents[1]


class OrchestratorTest(unittest.TestCase):
    def test_run_pauses_at_each_gate_and_completes_with_codex_runner(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            problem = root / "problem.md"
            evidence = root / "evidence"
            runs = root / "runs"
            evidence.mkdir()
            problem.write_text("# Problem\nCreate a better AI-assisted review mechanism.", encoding="utf-8")
            (evidence / "notes.md").write_text("Reviewers need risk labels and clearer tests.", encoding="utf-8")

            runner = TestCodexRunner()
            with replace_codex_runner(runner):
                result = run_problem(RunConfig(problem_path=problem, evidence_dir=evidence, runs_dir=runs))
                run_id = result["run_id"]
                self.assertEqual(result["status"], "waiting_for_gate_1")
                self.assertEqual(result["llm_runner"], "codex-cli")
                self.assertEqual(runner.stages, ["intake"])
                self.assert_no_private_path_values(result, tmp)
                self.approve_gate(self.gate_file(runs, run_id, 1), {"problem_fit": 4, "scope_clarity": 5})

                result = resume_run(ResumeConfig(run_id=run_id, runs_dir=runs))
                self.assertEqual(result["status"], "waiting_for_gate_2")
                self.assertEqual(
                    runner.stages,
                    ["intake", "evidence_synthesis", "mechanism_map", "options_tradeoffs", "red_team"],
                )
                self.assert_no_private_path_values(result, tmp)
                self.approve_gate(
                    self.gate_file(runs, run_id, 2),
                    {"evidence_sufficiency": 4, "risk_surfacing": 5, "option_breadth": 4},
                )

                result = resume_run(ResumeConfig(run_id=run_id, runs_dir=runs))
                self.assertEqual(result["status"], "waiting_for_gate_3")
                self.assertEqual(runner.stages[-1], "blueprint")
                self.assert_no_private_path_values(result, tmp)
                self.approve_gate(
                    self.gate_file(runs, run_id, 3),
                    {"handoff_clarity": 5, "inspection_quality": 4, "anti_gaming_quality": 5},
                )

                result = resume_run(ResumeConfig(run_id=run_id, runs_dir=runs))

            self.assertEqual(result["status"], "complete")
            self.assert_no_private_path_values(result, tmp)

            meta = status(run_id, runs)
            self.assertEqual(meta["status"], "complete")
            self.assertEqual(meta["llm_runner"], "codex-cli")
            self.assert_no_private_path_values(meta, tmp)
            blueprint = show(run_id, "blueprint", runs)
            self.assertIn("AI-Generated Mechanism Blueprint", blueprint)
            self.assertIn("Workflow", blueprint)
            self.assertIn("Anti-Gaming Controls", blueprint)
            self.assertIn("Inspection Plan", blueprint)
            claims = show(run_id, "claims", runs)
            self.assertIn("Claim-Source Appendix", claims)
            manifest = show(run_id, "manifest", runs)
            self.assertIn('"artifact_count": 4', manifest)

    def test_examples_can_start_with_codex_runner(self) -> None:
        examples = ["ai_code_review_mechanism", "product_feedback_triage", "launch_readiness_mechanism"]
        for example in examples:
            with self.subTest(example=example), tempfile.TemporaryDirectory() as tmp:
                runs = Path(tmp) / "runs"
                problem = PROJECT_ROOT / "examples" / example / "problem.md"
                evidence = PROJECT_ROOT / "examples" / example / "evidence"
                runner = TestCodexRunner()

                with replace_codex_runner(runner):
                    result = run_problem(RunConfig(problem_path=problem, evidence_dir=evidence, runs_dir=runs))

                self.assertEqual(result["status"], "waiting_for_gate_1")
                self.assertEqual(result["llm_runner"], "codex-cli")
                self.assertEqual(runner.stages, ["intake"])

    def test_legacy_run_without_codex_marker_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            runs = Path(tmp) / "runs"
            run_dir = runs / "old-run"
            run_dir.mkdir(parents=True)
            (run_dir / "meta.json").write_text(
                json.dumps({"run_id": "old-run", "gate_pending": 1}),
                encoding="utf-8",
            )

            with self.assertRaises(ValueError):
                resume_run(ResumeConfig(run_id="old-run", runs_dir=runs))

    def test_shallow_blueprint_payload_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            validate_stage_payload(
                "blueprint",
                {
                    "title": "Too Shallow",
                    "purpose": "Test",
                    "chosen_mechanism": "Test",
                    "operating_cadence": "Test",
                    "owners": ["owner"],
                    "artifacts": ["artifact"],
                    "success_metrics": ["metric"],
                    "inspection_plan": "Inspect.",
                    "revision_plan": "Revise.",
                    "claims": [{"claim_id": "C001", "claim": "Claim.", "source_ids": ["S001"]}],
                    "risks": ["risk"],
                },
            )

    def test_sample_project_contains_no_local_personal_identifiers(self) -> None:
        blocked = [
            "".join(("daniel", "oliveira")),
            "Daniel " + "Oliveira",
            "/" + "Users" + "/",
            "src/" + "mbiz/" + "substack",
        ]
        suffixes = {".json", ".md", ".py", ".txt", ".toml", ".yaml", ".yml", ".gitignore"}
        offenders: list[str] = []
        for path in PROJECT_ROOT.rglob("*"):
            if not path.is_file() or "__pycache__" in path.parts:
                continue
            if path.suffix not in suffixes and path.name not in {".gitignore", "README.md"}:
                continue
            text = path.read_text(encoding="utf-8", errors="replace")
            for pattern in blocked:
                if pattern in text:
                    offenders.append(str(path.relative_to(PROJECT_ROOT)))
                    break
        self.assertEqual(offenders, [])

    @staticmethod
    def approve_gate(path: Path, scores: dict[str, int]) -> None:
        text = path.read_text(encoding="utf-8")
        text = text.replace("status: pending", "status: approved")
        for key, value in scores.items():
            text = text.replace(f"  {key}: null", f"  {key}: {value}")
        text = text.replace('overall_comments: ""', 'overall_comments: "Approved in test"')
        path.write_text(text, encoding="utf-8")

    @staticmethod
    def gate_file(runs_dir: Path, run_id: str, gate_number: int) -> Path:
        matches = sorted((runs_dir / run_id / "gates").glob(f"gate{gate_number}_*.review.md"))
        assert matches
        return matches[0]

    def assert_no_private_path_values(self, payload: dict, temp_root: str) -> None:
        text = json.dumps(payload, sort_keys=True)
        blocked = [
            "".join(("daniel", "oliveira")),
            "Daniel " + "Oliveira",
            "/" + "Users" + "/",
            "src/" + "mbiz/" + "substack",
            temp_root,
        ]
        for pattern in blocked:
            self.assertNotIn(pattern, text)


class replace_codex_runner:
    def __init__(self, runner: TestCodexRunner) -> None:
        self.runner = runner
        self.original = orchestrator_module.CodexLLMRunner

    def __enter__(self) -> TestCodexRunner:
        orchestrator_module.CodexLLMRunner = lambda: self.runner
        return self.runner

    def __exit__(self, exc_type, exc, tb) -> None:
        orchestrator_module.CodexLLMRunner = self.original


class TestCodexRunner:
    def __init__(self) -> None:
        self.stages: list[str] = []

    def run_json(self, stage: str, prompt: str, run_dir: Path) -> dict:
        self.stages.append(stage)
        payload = stage_payload(stage)
        validate_stage_payload(stage, payload)
        return payload


def stage_payload(stage: str) -> dict:
    payloads = {
        "intake": {
            "problem_statement": "A recurring mechanism-design problem needs structured AI-assisted synthesis.",
            "desired_behavior": "Evidence, tradeoffs, gates, and handoff artifacts are produced consistently.",
            "scope_boundaries": ["sample evidence", "human gates", "mechanism blueprint"],
            "stakeholders": ["owner", "reviewer", "operator"],
            "success_criteria": ["evidence is preserved", "gates pause execution", "handoff is detailed"],
            "open_questions": ["Which pilot team should run it first?"],
        },
        "evidence_synthesis": {
            "evidence_cards": [
                {
                    "evidence_id": f"E{index:03d}",
                    "source_id": f"S{index:03d}",
                    "summary": f"Synthetic evidence summary {index}.",
                    "claim_supported": "The mechanism should preserve evidence-linked decisions.",
                    "confidence": "moderate",
                    "notes": "Used only by tests.",
                }
                for index in range(1, 7)
            ],
            "evidence_gaps": ["Pilot calibration should be validated with real team usage."],
        },
        "mechanism_map": {
            "current_mechanism": "Current decisions are scattered across notes and conversations.",
            "desired_mechanism": "A structured mechanism routes evidence into gated decisions and handoff artifacts.",
            "decision_rights": ["owner frames problem", "reviewer approves gates", "operator revises mechanism"],
            "incentives": ["clear evidence reduces rework", "inspection rewards better process"],
            "failure_modes": ["shallow evidence", "unclear ownership", "metric gaming"],
            "gaming_vectors": ["skip weak evidence", "overfit to one stakeholder", "treat gates as paperwork"],
        },
        "options_tradeoffs": {
            "options": [
                {
                    "option_id": "O1",
                    "name": "Evidence-gated mechanism workflow",
                    "description": "Use AI synthesis behind fixed human gates and schema-validated outputs.",
                    "tradeoffs": ["strong traceability", "requires gate discipline"],
                    "adoption_cost": "medium",
                    "risks": ["gate fatigue"],
                }
            ],
            "recommended_option_id": "O1",
            "rationale": "It directly tests the control-plane behavior.",
        },
        "red_team": {
            "gaming_risks": ["Teams may optimize for passing gates instead of improving decisions."],
            "bureaucracy_risks": ["The workflow may feel heavy for small problems."],
            "mitigations": ["Right-size required evidence and inspect outcomes."],
            "residual_risks": ["Human judgment remains necessary."],
            "send_back": False,
        },
        "blueprint": blueprint_payload(),
    }
    return payloads[stage]


def blueprint_payload() -> dict:
    return {
        "title": "AI-Generated Mechanism Blueprint",
        "purpose": "Turn scattered evidence into a repeatable, inspectable mechanism.",
        "chosen_mechanism": "Evidence-gated mechanism workflow with human approval gates and revision rules.",
        "operating_cadence": "Run once per mechanism design problem, with weekly inspection during rollout.",
        "owners": ["mechanism owner", "gate reviewer", "implementation lead", "operator"],
        "artifacts": ["intake brief", "evidence card set", "gate record", "handoff bundle"],
        "success_metrics": ["gate completion quality", "evidence coverage", "revision latency", "handoff clarity"],
        "trigger_conditions": [f"Trigger condition {index}" for index in range(1, 5)],
        "workflow_steps": [
            {
                "step_id": f"W{index}",
                "name": f"Workflow step {index}",
                "trigger": "A stage is ready.",
                "owner": "mechanism owner",
                "action": "Review evidence, generate structured output, and record decision context.",
                "output": "Validated stage artifact.",
                "evidence_used": [f"S{index:03d}"],
                "exit_criteria": "Required fields are complete and reviewer can inspect the result.",
            }
            for index in range(1, 7)
        ],
        "roles": [
            {
                "role": f"Role {index}",
                "responsibilities": ["Maintain assigned artifact", "Inspect process health"],
                "decision_rights": ["Approve or escalate assigned decision"],
            }
            for index in range(1, 5)
        ],
        "artifact_specs": [
            {
                "artifact": f"Artifact {index}",
                "purpose": "Preserve mechanism state for review.",
                "owner": "mechanism owner",
                "required_fields": ["owner", "evidence", "decision"],
                "update_cadence": "Per stage",
            }
            for index in range(1, 5)
        ],
        "metric_definitions": [
            {
                "metric": f"Metric {index}",
                "definition": "A process-health signal for the mechanism.",
                "target_signal": "The mechanism improves evidence-linked decision quality.",
                "gaming_risk": "Participants may optimize the metric rather than the decision.",
                "inspection_cadence": "Weekly",
            }
            for index in range(1, 6)
        ],
        "anti_gaming_controls": [
            {
                "risk": f"Gaming risk {index}",
                "control": "Inspect source-linked decisions and compare them with outcomes.",
                "owner": "gate reviewer",
                "inspection_method": "Sample artifacts after each run.",
            }
            for index in range(1, 6)
        ],
        "rollout_plan": [
            {
                "phase": f"Phase {index}",
                "duration": "One week",
                "actions": ["Run the workflow", "Inspect the result"],
                "exit_criteria": "Owner accepts the stage output.",
            }
            for index in range(1, 4)
        ],
        "inspection_plan": "Inspect stage outputs, gate decisions, evidence coverage, and downstream handoff usefulness.",
        "revision_plan": "Revise prompts, schemas, and gate rubrics when inspection finds shallow or brittle outputs.",
        "revision_rules": [
            {
                "trigger": f"Revision trigger {index}",
                "review_owner": "mechanism owner",
                "action": "Update the relevant stage rule and record the reason.",
                "record_to_update": "handoff bundle",
            }
            for index in range(1, 5)
        ],
        "claims": [
            {"claim_id": "C001", "claim": "Evidence-linked decisions are easier to inspect.", "source_ids": ["S001", "S002"]},
            {"claim_id": "C002", "claim": "Human gates keep accountability explicit.", "source_ids": ["S003", "S004"]},
        ],
        "risks": ["gate fatigue", "shallow synthesis", "unclear ownership"],
    }


if __name__ == "__main__":
    unittest.main()
