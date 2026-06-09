from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any
import json
import subprocess

from .schemas import validate_stage_payload, write_schema


class LLMRunnerError(RuntimeError):
    pass


@dataclass
class CodexLLMRunner:
    """Codex-backed JSON runner.

    To swap in another LLM provider, implement the same `run_json(stage, prompt,
    run_dir)` method and return JSON matching `schemas.SCHEMAS[stage]`.
    The orchestrator is intentionally independent of Codex-specific details.
    """

    def run_json(self, stage: str, prompt: str, run_dir: Path) -> dict[str, Any]:
        output_dir = run_dir / ".llm-output"
        schema_dir = run_dir / "schemas"
        output_dir.mkdir(parents=True, exist_ok=True)
        schema_dir.mkdir(parents=True, exist_ok=True)
        output_path = output_dir / f"{stage}.json"
        schema_path = schema_dir / f"{stage}.schema.json"
        write_schema(stage, schema_path)
        cmd = [
            "codex",
            "exec",
            "--skip-git-repo-check",
            "--ephemeral",
            "--sandbox",
            "read-only",
            "--color",
            "never",
            "--output-schema",
            str(schema_path),
            "-o",
            str(output_path),
            "-",
        ]
        result = subprocess.run(cmd, input=prompt, text=True, cwd=run_dir, capture_output=True, check=False)
        if result.returncode != 0:
            raise LLMRunnerError(f"Codex stage {stage!r} failed: {result.stderr or result.stdout}")
        payload = json.loads(output_path.read_text(encoding="utf-8"))
        validate_stage_payload(stage, payload)
        return payload
