from __future__ import annotations

from argparse import ArgumentParser, Namespace
from pathlib import Path
import json
import sys

from .orchestrator import ResumeConfig, RunConfig, resume_run, run_problem, show, status


DEFAULT_RUNS_DIR = Path("runs")


def build_parser() -> ArgumentParser:
    parser = ArgumentParser(
        prog="mechanism-orchestrator",
        description="Run a deterministic control plane for AI-assisted mechanism design.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    run = subparsers.add_parser("run", help="Start a new mechanism-design run.")
    run.add_argument("problem_path", type=Path, help="Path to a problem statement markdown file.")
    run.add_argument("--evidence", required=True, type=Path, help="Folder containing evidence files.")
    run.add_argument("--runs-dir", default=DEFAULT_RUNS_DIR, type=Path, help="Where run artifacts should be stored.")
    run.add_argument("--mock", action="store_true", help="Use deterministic mock outputs instead of Codex CLI.")

    resume = subparsers.add_parser("resume", help="Resume a run after approving its pending gate file.")
    resume.add_argument("run_id", help="Run id printed by the run command.")
    resume.add_argument("--runs-dir", default=DEFAULT_RUNS_DIR, type=Path, help="Where run artifacts are stored.")
    resume.add_argument("--mock", action="store_true", help="Use deterministic mock outputs even if the run was not created in mock mode.")

    stat = subparsers.add_parser("status", help="Show run status metadata.")
    stat.add_argument("run_id", help="Run id.")
    stat.add_argument("--runs-dir", default=DEFAULT_RUNS_DIR, type=Path, help="Where run artifacts are stored.")

    show_cmd = subparsers.add_parser("show", help="Print a run artifact.")
    show_cmd.add_argument("run_id", help="Run id.")
    show_cmd.add_argument("target", help="One of blueprint, claims, risks, manifest, gate:<n>, or phase:<n>.")
    show_cmd.add_argument("--runs-dir", default=DEFAULT_RUNS_DIR, type=Path, help="Where run artifacts are stored.")

    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        if args.command == "run":
            result = command_run(args)
        elif args.command == "resume":
            result = command_resume(args)
        elif args.command == "status":
            result = status(args.run_id, args.runs_dir)
        elif args.command == "show":
            sys.stdout.write(show(args.run_id, args.target, args.runs_dir))
            return 0
        else:  # pragma: no cover - argparse prevents this branch.
            raise ValueError(f"Unknown command: {args.command}")
    except Exception as exc:  # noqa: BLE001 - CLI should surface concise errors.
        print(f"error: {exc}", file=sys.stderr)
        return 1

    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


def command_run(args: Namespace) -> dict:
    return run_problem(
        RunConfig(
            problem_path=args.problem_path,
            evidence_dir=args.evidence,
            runs_dir=args.runs_dir,
            mock=args.mock,
        )
    )


def command_resume(args: Namespace) -> dict:
    return resume_run(ResumeConfig(run_id=args.run_id, runs_dir=args.runs_dir, mock=args.mock))


if __name__ == "__main__":
    raise SystemExit(main())
