# Mechanism Design Orchestrator

A small public teaching implementation of a deterministic control plane for AI-assisted mechanism design.

The premise: if you use an LLM to design a mechanism, the LLM conversation itself needs a mechanism around it. This project fixes the phase graph, evidence requirements, human gates, red-team review, and handoff format while letting an LLM help with synthesis.

This is intentionally **not** a production enterprise workflow system. It has no private integrations, no Slack/Drive/CRM connectors, no company-specific data, and no hidden dependencies on private repositories.

All bundled examples use synthetic public teaching data. The fictional Slack excerpts, emails, tickets, customer notes, metrics, pull request records, meeting notes, and decision logs are designed to feel operationally realistic without representing a real company, customer, repository, or person.

## What It Produces

Given a problem file and an evidence folder, it produces:

- structured phase outputs
- human gate review files
- evidence cards
- a claim-source appendix
- an anti-gaming and bureaucracy-creep risk review
- a detailed mechanism blueprint with triggers, workflow steps, roles, artifact specs, metrics, anti-gaming controls, rollout plan, inspection plan, and revision rules
- an artifact inventory
- a handoff manifest

## Supported Evidence

Evidence folders can contain:

- `.md`
- `.txt`
- `.json`
- `.docx`
- `.pdf`

PDF extraction uses `pypdf` when available. The fallback extractor is only meant for simple/synthetic examples and should not be used for high-stakes evidence.

## Run With Codex

The orchestrator calls Codex CLI for each schema-constrained JSON stage. Install and authenticate Codex before running the examples:

```bash
python3 -m mechanism_orchestrator.cli run examples/ai_code_review_mechanism/problem.md   --evidence examples/ai_code_review_mechanism/evidence
```

The run pauses at Gate 1. Open the printed gate file, set `status: approved`, fill the required rubric scores, then resume:

```bash
python3 -m mechanism_orchestrator.cli resume <run_id>
```

Repeat for Gate 2 and Gate 3.

You can run any bundled example the same way:

```bash
python3 -m mechanism_orchestrator.cli run examples/launch_readiness_mechanism/problem.md   --evidence examples/launch_readiness_mechanism/evidence
```

The Codex adapter lives in `mechanism_orchestrator/llm.py`. To use another model/provider, replace that adapter with one that returns JSON matching the stage schemas.

## Phase Graph

1. Intake and framing -> Gate 1
2. Evidence synthesis
3. Mechanism map
4. Options and trade-off comparison
5. Anti-gaming / bureaucracy-creep red team -> Gate 2
6. Blueprint and handoff bundle -> Gate 3

See `docs/orchestrator-high-level-flow.svg` for a rendered high-level diagram of the main orchestrator steps. The Mermaid source is in `docs/orchestrator-high-level-flow.mmd`.

## Examples

- `examples/ai_code_review_mechanism/`: synthetic pull request datasets, review Slack threads, rework tickets, reviewer interviews, audit samples, and review-policy notes.
- `examples/product_feedback_triage/`: synthetic support tickets, customer emails, sales notes, user interviews, Slack triage threads, roadmap decision logs, win/loss notes, and feedback scoring drafts.
- `examples/launch_readiness_mechanism/`: synthetic readiness snapshots, owner matrices, blocker registers, launch Slack threads, legal/support/marketing emails, QA defects, rollback notes, and launch retros.

The evidence packs are intentionally larger than minimal examples so the orchestrator has enough material to produce non-trivial evidence cards, risk reviews, and blueprints.

The `runs/` folder contains completed Codex-backed sample runs for the three bundled examples. Each run includes phase JSON, human gate files, raw `.llm-output/` JSON, emitted schemas, and the final handoff bundle.
