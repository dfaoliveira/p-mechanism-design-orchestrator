from __future__ import annotations

from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from mechanism_orchestrator.cli import main


class CliTest(unittest.TestCase):
    def test_run_command_returns_zero_in_mock_mode(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            problem = root / "problem.md"
            evidence = root / "evidence"
            runs = root / "runs"
            evidence.mkdir()
            problem.write_text("# Problem\nDesign a mechanism.", encoding="utf-8")
            (evidence / "note.txt").write_text("Synthetic evidence.", encoding="utf-8")

            with patch("builtins.print") as printed:
                exit_code = main(
                    [
                        "run",
                        str(problem),
                        "--evidence",
                        str(evidence),
                        "--runs-dir",
                        str(runs),
                        "--mock",
                    ]
                )

        self.assertEqual(exit_code, 0)
        output = printed.call_args[0][0]
        self.assertIn("waiting_for_gate_1", output)


if __name__ == "__main__":
    unittest.main()
