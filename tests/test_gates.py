from __future__ import annotations

from pathlib import Path
import tempfile
import unittest

from mechanism_orchestrator.gates import GateStatus, parse_gate_file, render_gate_file


class GateParsingTest(unittest.TestCase):
    def test_parses_approved_gate(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "gate1.review.md"
            render_gate_file(1, "Framing", "body", path)
            text = path.read_text(encoding="utf-8")
            text = text.replace("status: pending", "status: approved")
            text = text.replace("  problem_fit: null", "  problem_fit: 4")
            text = text.replace("  scope_clarity: null", "  scope_clarity: 5")
            text = text.replace('overall_comments: ""', 'overall_comments: "Approved for test"')
            path.write_text(text, encoding="utf-8")

            decision = parse_gate_file(path)

        self.assertIsNotNone(decision)
        assert decision is not None
        self.assertEqual(decision.status, GateStatus.APPROVED)
        self.assertEqual(decision.scores["problem_fit"], 4)
        self.assertEqual(decision.scores["scope_clarity"], 5)
        self.assertEqual(decision.is_complete_for(1), (True, []))

    def test_incomplete_pending_gate_reports_missing_status(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "gate2.review.md"
            render_gate_file(2, "Options", "body", path)
            decision = parse_gate_file(path)

        self.assertIsNotNone(decision)
        assert decision is not None
        ok, missing = decision.is_complete_for(2)
        self.assertFalse(ok)
        self.assertIn("status is pending", missing)


if __name__ == "__main__":
    unittest.main()
