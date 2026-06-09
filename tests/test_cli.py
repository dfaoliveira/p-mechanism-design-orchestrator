from __future__ import annotations

import contextlib
import io
from pathlib import Path
import tempfile
import unittest

import mechanism_orchestrator.cli as cli_module


class CliTest(unittest.TestCase):
    def test_run_command_returns_zero(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            problem = root / "problem.md"
            evidence = root / "evidence"
            runs = root / "runs"
            evidence.mkdir()
            problem.write_text("# Problem\nDesign a mechanism.", encoding="utf-8")
            (evidence / "note.txt").write_text("Synthetic evidence.", encoding="utf-8")

            original = cli_module.command_run
            cli_module.command_run = lambda args: {"status": "waiting_for_gate_1", "runs_dir": str(runs)}
            try:
                stdout = io.StringIO()
                with contextlib.redirect_stdout(stdout):
                    exit_code = cli_module.main(
                        [
                            "run",
                            str(problem),
                            "--evidence",
                            str(evidence),
                            "--runs-dir",
                            str(runs),
                        ]
                    )
            finally:
                cli_module.command_run = original

        self.assertEqual(exit_code, 0)
        self.assertIn("waiting_for_gate_1", stdout.getvalue())

    def test_removed_mock_flag_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            problem = root / "problem.md"
            evidence = root / "evidence"
            evidence.mkdir()
            problem.write_text("# Problem\nDesign a mechanism.", encoding="utf-8")

            stderr = io.StringIO()
            with contextlib.redirect_stderr(stderr), self.assertRaises(SystemExit) as raised:
                cli_module.build_parser().parse_args(
                    [
                        "run",
                        str(problem),
                        "--evidence",
                        str(evidence),
                        "--mock",
                    ]
                )

        self.assertEqual(raised.exception.code, 2)
        self.assertIn("unrecognized arguments: --mock", stderr.getvalue())
        self.assertNotIn("--mock", cli_module.build_parser().format_help())


if __name__ == "__main__":
    unittest.main()
