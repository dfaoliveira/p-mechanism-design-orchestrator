from __future__ import annotations

import json
from pathlib import Path
import tempfile
import unittest

from mechanism_orchestrator.orchestrator import ResumeConfig, RunConfig, resume_run, run_problem, show, status
from mechanism_orchestrator.schemas import validate_stage_payload


PROJECT_ROOT = Path(__file__).resolve().parents[1]


class MockOrchestratorTest(unittest.TestCase):
    def test_mock_run_pauses_at_each_gate_and_completes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            problem = root / "problem.md"
            evidence = root / "evidence"
            runs = root / "runs"
            evidence.mkdir()
            problem.write_text("# Problem\nCreate a better AI-assisted review mechanism.", encoding="utf-8")
            (evidence / "notes.md").write_text("Reviewers need risk labels and clearer tests.", encoding="utf-8")

            result = run_problem(RunConfig(problem_path=problem, evidence_dir=evidence, runs_dir=runs, mock=True))
            run_id = result["run_id"]
            self.assertEqual(result["status"], "waiting_for_gate_1")
            self.assert_no_private_path_values(result, tmp)
            self.approve_gate(self.gate_file(runs, run_id, 1), {"problem_fit": 4, "scope_clarity": 5})

            result = resume_run(ResumeConfig(run_id=run_id, runs_dir=runs))
            self.assertEqual(result["status"], "waiting_for_gate_2")
            self.assert_no_private_path_values(result, tmp)
            self.approve_gate(
                self.gate_file(runs, run_id, 2),
                {"evidence_sufficiency": 4, "risk_surfacing": 5, "option_breadth": 4},
            )

            result = resume_run(ResumeConfig(run_id=run_id, runs_dir=runs))
            self.assertEqual(result["status"], "waiting_for_gate_3")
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
            self.assert_no_private_path_values(meta, tmp)
            blueprint = show(run_id, "blueprint", runs)
            self.assertIn("AI-Assisted Code Review Mechanism", blueprint)
            self.assertIn("Workflow", blueprint)
            self.assertIn("Anti-Gaming Controls", blueprint)
            self.assertIn("Inspection Plan", blueprint)
            claims = show(run_id, "claims", runs)
            self.assertIn("Claim-Source Appendix", claims)

    def test_mock_examples_complete_with_scenario_specific_blueprints(self) -> None:
        examples = [
            ("ai_code_review_mechanism", "AI-Assisted Code Review Mechanism", "Risk-labeled PR review"),
            ("product_feedback_triage", "Product Feedback Triage Mechanism", "Evidence-scored triage"),
            ("launch_readiness_mechanism", "Launch Readiness Mechanism", "Tiered launch readiness lane"),
        ]
        for example, expected_title, expected_mechanism in examples:
            with self.subTest(example=example), tempfile.TemporaryDirectory() as tmp:
                runs = Path(tmp) / "runs"
                problem = PROJECT_ROOT / "examples" / example / "problem.md"
                evidence = PROJECT_ROOT / "examples" / example / "evidence"

                result = run_problem(RunConfig(problem_path=problem, evidence_dir=evidence, runs_dir=runs, mock=True))
                run_id = result["run_id"]
                self.approve_gate(self.gate_file(runs, run_id, 1), {"problem_fit": 4, "scope_clarity": 5})

                result = resume_run(ResumeConfig(run_id=run_id, runs_dir=runs))
                self.approve_gate(
                    self.gate_file(runs, run_id, 2),
                    {"evidence_sufficiency": 4, "risk_surfacing": 5, "option_breadth": 4},
                )

                result = resume_run(ResumeConfig(run_id=run_id, runs_dir=runs))
                self.approve_gate(
                    self.gate_file(runs, run_id, 3),
                    {"handoff_clarity": 5, "inspection_quality": 4, "anti_gaming_quality": 5},
                )

                result = resume_run(ResumeConfig(run_id=run_id, runs_dir=runs))
                self.assertEqual(result["status"], "complete")

                blueprint = show(run_id, "blueprint", runs)
                self.assertIn(expected_title, blueprint)
                self.assertIn(expected_mechanism, blueprint)
                self.assertIn("Trigger Conditions", blueprint)
                self.assertIn("Artifact Specifications", blueprint)
                self.assertIn("Metric Definitions", blueprint)
                self.assertIn("Revision Rules", blueprint)

                manifest = show(run_id, "manifest", runs)
                self.assertIn('"artifact_count": 4', manifest)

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


if __name__ == "__main__":
    unittest.main()
