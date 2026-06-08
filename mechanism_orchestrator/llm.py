from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any
import json
import re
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


@dataclass
class MockLLMRunner:
    """Deterministic runner for examples and tests. No network or model calls."""

    def run_json(self, stage: str, prompt: str, run_dir: Path) -> dict[str, Any]:  # noqa: ARG002
        scenario = detect_scenario(run_dir)
        sources = read_evidence_sources(run_dir)
        if stage == "intake":
            payload = intake_payload(scenario)
        elif stage == "evidence_synthesis":
            payload = evidence_synthesis_payload(scenario, sources)
        elif stage == "mechanism_map":
            payload = mechanism_map_payload(scenario)
        elif stage == "options_tradeoffs":
            payload = options_tradeoffs_payload(scenario)
        elif stage == "red_team":
            payload = red_team_payload(scenario)
        elif stage == "blueprint":
            payload = blueprint_payload(scenario, source_ids(sources))
        else:
            raise LLMRunnerError(f"Unknown mock stage {stage!r}")
        validate_stage_payload(stage, payload)
        return payload


def detect_scenario(run_dir: Path) -> str:
    problem_path = run_dir / "inputs" / "problem.md"
    problem = problem_path.read_text(encoding="utf-8", errors="replace").lower() if problem_path.exists() else ""
    if "product feedback" in problem or "scattered feedback" in problem:
        return "product_feedback"
    if "launch readiness" in problem or "launch faster" in problem:
        return "launch_readiness"
    return "code_review"


def read_evidence_sources(run_dir: Path) -> list[dict[str, Any]]:
    path = run_dir / "evidence" / "excerpts.json"
    if not path.exists():
        return []
    return json.loads(path.read_text(encoding="utf-8"))


def source_ids(sources: list[dict[str, Any]]) -> list[str]:
    ids = [str(source.get("source_id")) for source in sources if source.get("source_id")]
    return ids or ["S001", "S002", "S003", "S004", "S005", "S006"]


def first_sentence(text: str) -> str:
    cleaned = re.sub(r"\s+", " ", text).strip()
    if not cleaned:
        return "Synthetic evidence packet with scenario notes."
    match = re.search(r"(.+?[.!?])\s", cleaned)
    return (match.group(1) if match else cleaned[:180]).strip()


def evidence_synthesis_payload(scenario: str, sources: list[dict[str, Any]]) -> dict[str, Any]:
    claims = {
        "code_review": [
            "Review depth should be chosen from visible PR risk signals before review begins.",
            "The mechanism needs pull request evidence, reviewer context, and post-merge inspection.",
            "The design should avoid ranking individuals by raw agent-assisted output.",
            "Slack, ticket, and PR data show that unclear rationale creates review delay.",
        ],
        "product_feedback": [
            "Feedback should be triaged by evidence quality, customer segment, and product strategy fit.",
            "The mechanism needs a visible decision log so repeated themes are not rediscovered.",
            "Revenue pressure and loud anecdotes should be separated from validated product demand.",
            "Customer feedback, tickets, sales notes, and interviews need a shared classification path.",
        ],
        "launch_readiness": [
            "Launch readiness should become visible earlier than the final week.",
            "The mechanism needs named owners, explicit unblock paths, and decision rights.",
            "Cross-functional evidence shows late legal, support, QA, and marketing changes create hidden risk.",
            "Readiness checks should inspect real launch risk without becoming paperwork for minor changes.",
        ],
    }[scenario]
    cards = []
    for index, source in enumerate(sources, start=1):
        cards.append(
            {
                "evidence_id": f"E{index:03d}",
                "source_id": source.get("source_id", f"S{index:03d}"),
                "summary": f"{source.get('filename', 'source')} records {first_sentence(source.get('excerpt', ''))}",
                "claim_supported": claims[(index - 1) % len(claims)],
                "confidence": "moderate" if index % 5 else "high",
                "notes": "Synthetic public teaching evidence; not tied to a real company, customer, or repository.",
            }
        )
    return {
        "evidence_cards": cards,
        "evidence_gaps": {
            "code_review": [
                "Pilot teams should validate label thresholds against real repository history.",
                "Developer sentiment should be collected before and after the pilot.",
                "Downstream defect attribution should avoid individual performance scoring.",
            ],
            "product_feedback": [
                "The team should calibrate evidence scores against a quarter of real roadmap decisions.",
                "Customer segment weights need executive agreement before launch.",
                "Feedback without consent to quote should remain internal-only.",
            ],
            "launch_readiness": [
                "Owner capacity needs validation before adding readiness obligations.",
                "Minor-release exemptions should be defined during the pilot.",
                "The inspection cadence should be tested against at least two launch sizes.",
            ],
        }[scenario],
    }


def intake_payload(scenario: str) -> dict[str, Any]:
    payloads = {
        "code_review": {
            "problem_statement": "Coding agents are increasing implementation volume, but review depth, risk labels, and accountability are inconsistent across pull requests.",
            "desired_behavior": "AI-assisted changes enter review with visible risk, concise evidence, proportional review depth, and explicit human merge accountability.",
            "scope_boundaries": ["team-level workflow", "pull request review", "test expectations", "post-merge inspection", "not individual performance ranking"],
            "stakeholders": ["engineers", "reviewers", "tech leads", "engineering managers", "platform team"],
            "success_criteria": ["risk is visible before review", "high-risk changes receive deeper review", "reviewers get enough context", "rework is inspected", "metrics are not used for stack ranking"],
            "open_questions": ["Which repositories join the pilot?", "Which PR metadata can be captured without new tooling?", "Who owns weekly calibration?"],
        },
        "product_feedback": {
            "problem_statement": "Product feedback arrives through many channels, but evidence quality, segment relevance, and decision status are not consistently visible.",
            "desired_behavior": "Feedback becomes a traceable input to product decisions with explicit evidence strength, customer segment, decision outcome, and revisit triggers.",
            "scope_boundaries": ["feedback intake", "triage review", "roadmap decision support", "decision log", "not automatic roadmap ranking"],
            "stakeholders": ["product managers", "support", "sales", "customer success", "design", "engineering leads"],
            "success_criteria": ["feedback sources are preserved", "evidence quality is visible", "decisions are logged", "repeated themes are re-evaluated", "loud anecdotes do not dominate alone"],
            "open_questions": ["Which customer segments get weighting?", "Who resolves conflicting signals?", "How often should stale decisions be revisited?"],
        },
        "launch_readiness": {
            "problem_statement": "Launch risks are discovered late because readiness signals live across product, engineering, support, legal, QA, and marketing artifacts.",
            "desired_behavior": "Launch readiness becomes inspectable early through named owners, risk thresholds, unblock paths, and explicit launch/no-launch decisions.",
            "scope_boundaries": ["major feature launches", "cross-functional readiness", "risk ownership", "rollback criteria", "not heavyweight gates for every minor change"],
            "stakeholders": ["product", "engineering", "QA", "support", "legal", "marketing", "launch owner"],
            "success_criteria": ["readiness gaps surface two weeks early", "owners are named", "rollback criteria are explicit", "late copy/legal/support changes are visible", "paperwork is right-sized"],
            "open_questions": ["Which launch sizes require the full mechanism?", "Who can approve launch with residual risk?", "Which readiness signals already exist in tools?"],
        },
    }
    return payloads[scenario]


def mechanism_map_payload(scenario: str) -> dict[str, Any]:
    payloads = {
        "code_review": {
            "current_mechanism": "Review depth is mostly negotiated after a PR opens, using ad hoc reviewer judgment, incomplete author notes, and scattered Slack context.",
            "desired_mechanism": "Authors classify PR risk upfront, attach evidence, and route review depth through a lightweight escalation and inspection loop.",
            "decision_rights": ["author proposes risk label", "reviewer can escalate risk", "tech lead approves high-risk exceptions", "engineering manager owns weekly inspection", "platform team maintains templates"],
            "incentives": ["small batches move faster", "clear evidence reduces review back-and-forth", "high-risk work gets explicit support", "inspection focuses on mechanism health instead of individual scoring"],
            "failure_modes": ["authors under-label risk", "reviewers ignore labels", "large agent-generated diffs hide behavior changes", "metrics reward latency over quality", "templates become check-the-box paperwork"],
            "gaming_vectors": ["split risky change into misleading low-risk PRs", "claim broad test coverage without risky-path evidence", "move decisions to Slack to avoid recordkeeping", "optimize for merge speed"],
        },
        "product_feedback": {
            "current_mechanism": "Feedback is discussed in support, sales, Slack, customer calls, and PM notes, but decisions are often informal and hard to revisit.",
            "desired_mechanism": "Every material feedback theme receives a source-linked evidence score, segment context, decision owner, explicit disposition, and revisit trigger.",
            "decision_rights": ["PM owns triage disposition", "support validates issue frequency", "sales/customer success add account context", "product leadership resolves roadmap conflicts", "design/engineering estimate solution shape"],
            "incentives": ["high-quality evidence gets faster review", "sales pressure is visible without becoming automatic priority", "closed-loop decisions reduce repeated debates", "customer-facing teams can see what happened"],
            "failure_modes": ["loud accounts dominate", "feedback gets over-normalized into bland themes", "decision log becomes stale", "PMs score evidence to justify preselected roadmap items", "low-volume strategic feedback gets ignored"],
            "gaming_vectors": ["inflate ARR impact", "duplicate tickets to raise frequency", "quote only favorable customer lines", "label speculative requests as blockers", "bury rejected decisions"],
        },
        "launch_readiness": {
            "current_mechanism": "Readiness is checked near the launch date through fragmented meetings, late checklists, and owner discovery across several functions.",
            "desired_mechanism": "Launches enter a staged readiness lane with explicit owners, risk thresholds, blocker aging, rollback criteria, and launch decision records.",
            "decision_rights": ["launch owner runs readiness review", "functional owners sign off their domain", "engineering lead owns technical risk", "legal/support/marketing own launch-specific readiness", "executive sponsor accepts residual risk"],
            "incentives": ["early blockers get management attention", "function owners can ask for help before launch week", "launch decisions are documented", "minor launches can use a lighter path"],
            "failure_modes": ["checklist completion masks unresolved risk", "owners approve without capacity", "late marketing or legal changes invalidate QA", "rollback criteria stay implicit", "teams create shadow status docs"],
            "gaming_vectors": ["mark items green with unresolved dependencies", "downgrade launch size to avoid review", "hide blockers until a decision meeting", "treat all checklist items as equal"],
        },
    }
    return payloads[scenario]


def options_tradeoffs_payload(scenario: str) -> dict[str, Any]:
    payloads = {
        "code_review": {
            "options": [
                {"option_id": "O1", "name": "Risk-labeled PR review", "description": "Authors add risk labels, evidence, and test notes; reviewers use labels to choose proportional review depth.", "tradeoffs": ["low tooling cost", "requires reviewer discipline", "keeps humans accountable", "needs weekly calibration"], "adoption_cost": "medium", "risks": ["label drift", "template fatigue", "under-labeling"]},
                {"option_id": "O2", "name": "Automated metadata gate", "description": "Block merge until risk metadata, test evidence, and owner signoffs are present.", "tradeoffs": ["strong enforcement", "higher bureaucracy risk", "more implementation work", "can produce false blockers"], "adoption_cost": "high", "risks": ["teams route around automation", "workflow slows low-risk work"]},
                {"option_id": "O3", "name": "Reviewer rotation with post-merge audit", "description": "Assign calibrated reviewers and inspect a weekly sample of merged PRs for risk-label quality.", "tradeoffs": ["improves calibration", "does not require hard gates", "adds reviewer scheduling overhead"], "adoption_cost": "medium", "risks": ["uneven reviewer load", "audit becomes punitive"]},
            ],
            "recommended_option_id": "O1",
            "rationale": "Start with risk-labeled review plus inspection because it makes risk visible without hard-blocking every agent-assisted change.",
        },
        "product_feedback": {
            "options": [
                {"option_id": "O1", "name": "Evidence-scored feedback triage", "description": "Score feedback by source quality, segment, frequency, job-to-be-done clarity, and strategy fit before roadmap discussion.", "tradeoffs": ["visible evidence quality", "preserves PM judgment", "requires disciplined source capture"], "adoption_cost": "medium", "risks": ["score inflation", "overweighting easy-to-count signals"]},
                {"option_id": "O2", "name": "Central feedback queue with SLA", "description": "All feedback enters one queue with intake fields, PM disposition, and response SLA.", "tradeoffs": ["simple to explain", "better closure for support/sales", "can turn into ticket processing"], "adoption_cost": "medium", "risks": ["volume overwhelms PMs", "quality varies by submitter"]},
                {"option_id": "O3", "name": "Quarterly voice-of-customer council", "description": "Review synthesized themes with customer-facing leaders and product leadership once per planning cycle.", "tradeoffs": ["good for alignment", "too slow for urgent patterns", "depends on meeting quality"], "adoption_cost": "low", "risks": ["anecdotes dominate", "decisions lack traceability"]},
            ],
            "recommended_option_id": "O1",
            "rationale": "Evidence-scored triage best addresses scattered inputs while preserving judgment and making weak evidence visible.",
        },
        "launch_readiness": {
            "options": [
                {"option_id": "O1", "name": "Staged readiness lane", "description": "Major launches pass through readiness checkpoints at four, two, and one week with owner signoff and risk review.", "tradeoffs": ["early visibility", "clear ownership", "requires calendar discipline", "can be right-sized by launch tier"], "adoption_cost": "medium", "risks": ["paperwork for small launches", "checkbox completion"]},
                {"option_id": "O2", "name": "Hard launch gate", "description": "Block launch until every readiness item is green and signed off.", "tradeoffs": ["strong enforcement", "simple go/no-go rule", "can delay useful launches", "encourages greenwashing"], "adoption_cost": "high", "risks": ["teams downgrade risk", "residual risks hidden"]},
                {"option_id": "O3", "name": "Launch risk standup", "description": "Run short cross-functional blocker reviews during the final two weeks.", "tradeoffs": ["lightweight", "helps late execution", "does not fix early discovery"], "adoption_cost": "low", "risks": ["still too late", "status theatre"]},
            ],
            "recommended_option_id": "O1",
            "rationale": "A staged lane creates earlier inspection and named ownership while avoiding a one-size-fits-all hard gate.",
        },
    }
    return payloads[scenario]


def red_team_payload(scenario: str) -> dict[str, Any]:
    payloads = {
        "code_review": {
            "gaming_risks": ["Authors may under-label risky PRs to speed review.", "Teams may optimize p75 review latency while quality falls.", "Generated tests may be counted as coverage even when risky paths are untested.", "Review decisions may move to Slack to avoid recorded escalation."],
            "bureaucracy_risks": ["Templates can become check-the-box paperwork.", "Low-risk changes may receive too much ceremony.", "Weekly audits can feel punitive if framed around individual output."],
            "mitigations": ["Audit labels during retro", "Sample merged PRs for rework", "Keep high-ceremony path reserved for high-risk changes", "Report metrics at team/workflow level", "Escalate labels without blame language"],
            "residual_risks": ["Risk labeling needs calibration over time.", "Reviewers still need judgment for novel architecture changes."],
            "send_back": False,
        },
        "product_feedback": {
            "gaming_risks": ["Submitters may inflate revenue or churn risk.", "PMs may score evidence to support preferred roadmap items.", "Duplicate tickets may be used as fake frequency.", "Strategic but low-volume feedback may be underweighted."],
            "bureaucracy_risks": ["Triage can become a queue-management ritual.", "Customer-facing teams may stop submitting feedback if decisions disappear into a log.", "Scoring can create false precision."],
            "mitigations": ["Separate evidence score from priority decision", "Require source links for high-impact claims", "Review rejected decisions monthly", "Track strategic exceptions explicitly", "Publish decision summaries to submitters"],
            "residual_risks": ["Weighting customer segments remains a judgment call.", "Evidence quality varies by channel."],
            "send_back": False,
        },
        "launch_readiness": {
            "gaming_risks": ["Teams may mark items green despite unresolved dependencies.", "Launch tier may be downgraded to avoid review.", "Owners may hide late blockers until go/no-go.", "Checklist completion may substitute for risk discussion."],
            "bureaucracy_risks": ["Minor launches can be slowed by major-launch ceremony.", "Readiness meetings can become status recitation.", "Functional signoffs can diffuse accountability."],
            "mitigations": ["Use launch tiers", "Require blocker age and owner fields", "Sample green items for evidence", "Record residual risk acceptances", "Keep final decision owner explicit"],
            "residual_risks": ["Urgent launches may still require exception paths.", "Cross-functional capacity can constrain adoption."],
            "send_back": False,
        },
    }
    return payloads[scenario]


def pick(ids: list[str], start: int, count: int) -> list[str]:
    if not ids:
        return []
    return [ids[(start + offset) % len(ids)] for offset in range(count)]


def blueprint_payload(scenario: str, ids: list[str]) -> dict[str, Any]:
    if scenario == "product_feedback":
        return product_feedback_blueprint(ids)
    if scenario == "launch_readiness":
        return launch_readiness_blueprint(ids)
    return code_review_blueprint(ids)


def common_blueprint_sections(ids: list[str], artifacts: list[str], metrics: list[str]) -> dict[str, Any]:
    return {
        "artifacts": artifacts,
        "success_metrics": metrics,
        "claims": [
            {"claim_id": "C001", "claim": "The mechanism should be evidence-linked rather than based on memory or status theatre.", "source_ids": pick(ids, 0, 3)},
            {"claim_id": "C002", "claim": "Human judgment should remain accountable at the points where trade-offs and residual risk are accepted.", "source_ids": pick(ids, 3, 3)},
            {"claim_id": "C003", "claim": "Inspection and revision need to be part of the mechanism, not an afterthought.", "source_ids": pick(ids, 6, 3)},
        ],
    }


def code_review_blueprint(ids: list[str]) -> dict[str, Any]:
    base = common_blueprint_sections(
        ids,
        ["PR risk-label guide", "risk-aware review template", "review escalation log", "weekly inspection dashboard", "pilot retro template"],
        ["p75 review latency by risk label", "risk-label escalation rate", "post-merge rework rate", "risky-path test evidence coverage", "developer sentiment about review clarity"],
    )
    return {
        **base,
        "title": "AI-Assisted Code Review Mechanism",
        "purpose": "Make AI-assisted code review reliable without turning productivity measurement into individual surveillance.",
        "chosen_mechanism": "Risk-labeled PR review with explicit evidence, escalation rules, reviewer override rights, and weekly post-merge inspection.",
        "operating_cadence": "Four-week pilot; labels applied on every PR; high-risk exceptions reviewed immediately; weekly calibration with a sampled audit.",
        "owners": ["engineering manager", "tech lead", "reviewer on duty", "author", "platform representative"],
        "trigger_conditions": ["Any PR with coding-agent assistance", "Any PR touching more than one service boundary", "Any PR changing auth, billing, data migration, or customer-visible behavior", "Any generated diff larger than the team's calibrated low-risk threshold"],
        "workflow_steps": [
            {"step_id": "W1", "name": "Author labels risk before review", "trigger": "PR opened or moved out of draft", "owner": "author", "action": "Select low, medium, high, or critical risk and attach agent-use notes.", "output": "Risk-labeled PR with rationale", "evidence_used": pick(ids, 0, 2), "exit_criteria": "Label, rationale, test evidence, and affected surfaces are present."},
            {"step_id": "W2", "name": "Template captures review evidence", "trigger": "Risk label is present", "owner": "author", "action": "Fill review template with tests run, generated code edits, risky paths, and manual verification.", "output": "Complete review evidence block", "evidence_used": pick(ids, 2, 2), "exit_criteria": "Reviewer can identify behavior change and test coverage without Slack archaeology."},
            {"step_id": "W3", "name": "Reviewer calibrates review depth", "trigger": "Reviewer starts review", "owner": "reviewer on duty", "action": "Accept label or escalate it, then choose proportional review depth.", "output": "Review-depth decision", "evidence_used": pick(ids, 4, 2), "exit_criteria": "Escalation reason is recorded when reviewer changes risk."},
            {"step_id": "W4", "name": "High-risk path gets tech-lead checkpoint", "trigger": "PR is high or critical risk", "owner": "tech lead", "action": "Review architecture impact, rollback path, and risky-path tests before merge.", "output": "High-risk approval or requested changes", "evidence_used": pick(ids, 6, 2), "exit_criteria": "Tech lead records approval, defer, or split decision."},
            {"step_id": "W5", "name": "Merge decision stays human-owned", "trigger": "Review requirements are met", "owner": "reviewer on duty", "action": "Approve or block merge based on code, evidence, tests, and residual risk.", "output": "Human merge decision", "evidence_used": pick(ids, 8, 2), "exit_criteria": "Approver is named and residual risk is visible."},
            {"step_id": "W6", "name": "Weekly calibration inspects samples", "trigger": "Weekly review calibration slot", "owner": "engineering manager", "action": "Sample merged PRs, compare labels to outcomes, inspect rework and reviewer friction.", "output": "Calibration notes and template revisions", "evidence_used": pick(ids, 10, 3), "exit_criteria": "Action items are assigned without individual stack ranking."},
        ],
        "roles": [
            {"role": "Author", "responsibilities": ["Declare agent use and manual edits", "Provide risk rationale and test evidence"], "decision_rights": ["Propose initial risk label"]},
            {"role": "Reviewer on duty", "responsibilities": ["Validate evidence quality", "Choose review depth and request changes"], "decision_rights": ["Escalate risk label", "Approve or block merge"]},
            {"role": "Tech lead", "responsibilities": ["Review high-risk architecture and rollback paths", "Calibrate risk definitions"], "decision_rights": ["Approve high-risk exceptions"]},
            {"role": "Engineering manager", "responsibilities": ["Own weekly inspection", "Protect metrics from individual surveillance"], "decision_rights": ["Revise pilot operating rules"]},
            {"role": "Platform representative", "responsibilities": ["Maintain templates and dashboard", "Identify automation opportunities"], "decision_rights": ["Recommend tooling changes after pilot"]},
        ],
        "artifact_specs": [
            {"artifact": "PR risk-label guide", "purpose": "Define risk labels with examples and escalation triggers.", "owner": "tech lead", "required_fields": ["risk label", "examples", "escalation triggers", "last updated"], "update_cadence": "Weekly during pilot"},
            {"artifact": "Risk-aware review template", "purpose": "Capture agent use, rationale, tests, and risky paths in the PR.", "owner": "platform representative", "required_fields": ["agent use", "manual edits", "tests run", "affected surfaces"], "update_cadence": "Whenever label definitions change"},
            {"artifact": "Review escalation log", "purpose": "Record reviewer label changes and high-risk decisions.", "owner": "reviewer on duty", "required_fields": ["PR link", "original label", "new label", "reason"], "update_cadence": "Per escalation"},
            {"artifact": "Weekly inspection dashboard", "purpose": "Inspect mechanism health at team level.", "owner": "engineering manager", "required_fields": ["latency by label", "escalation rate", "rework sample", "sentiment notes"], "update_cadence": "Weekly"},
        ],
        "metric_definitions": [
            {"metric": "p75 review latency by risk label", "definition": "Time from ready-for-review to approval grouped by risk label.", "target_signal": "High-risk work takes longer for explicit reasons; low-risk work is not slowed unnecessarily.", "gaming_risk": "Teams may under-label risk to improve latency.", "inspection_cadence": "Weekly"},
            {"metric": "risk-label escalation rate", "definition": "Share of PRs where reviewer changed the author's initial risk label.", "target_signal": "Escalations decline as calibration improves.", "gaming_risk": "Reviewers may avoid escalation to reduce friction.", "inspection_cadence": "Weekly"},
            {"metric": "post-merge rework rate", "definition": "Sampled merged PRs requiring follow-up fixes tied to missed review risk.", "target_signal": "Missed-risk rework trends down.", "gaming_risk": "Teams may relabel fixes as unrelated work.", "inspection_cadence": "Weekly sample"},
            {"metric": "risky-path test evidence coverage", "definition": "High-risk PRs with tests or verification notes for the riskiest path.", "target_signal": "High-risk PRs include meaningful evidence before approval.", "gaming_risk": "Generated tests may be counted without asserting behavior.", "inspection_cadence": "Per high-risk PR and weekly sample"},
            {"metric": "developer sentiment about review clarity", "definition": "Short pulse on whether authors and reviewers understand expectations.", "target_signal": "Clarity improves without perceived surveillance.", "gaming_risk": "Respondents may self-censor if results feel punitive.", "inspection_cadence": "Biweekly"},
        ],
        "anti_gaming_controls": [
            {"risk": "Under-labeling risky PRs", "control": "Reviewer can escalate labels and sampled audits compare labels to actual change impact.", "owner": "reviewer on duty", "inspection_method": "Weekly escalation and rework sample"},
            {"risk": "Optimizing merge speed over quality", "control": "Dashboard pairs latency with rework and risky-path evidence.", "owner": "engineering manager", "inspection_method": "Weekly dashboard review"},
            {"risk": "Template fatigue", "control": "Low-risk path keeps required fields minimal while high-risk path asks for deeper evidence.", "owner": "platform representative", "inspection_method": "Biweekly sentiment pulse"},
            {"risk": "Individual surveillance", "control": "Report metrics at team and workflow level, not author leaderboard level.", "owner": "engineering manager", "inspection_method": "Review dashboard before publication"},
            {"risk": "Decision context moves to Slack", "control": "Escalation reasons and residual risk must be copied into the PR record.", "owner": "reviewer on duty", "inspection_method": "Sample PRs for missing decision records"},
        ],
        "rollout_plan": [
            {"phase": "Pilot setup", "duration": "Week 0", "actions": ["Select two repositories", "Publish label guide and PR template", "Brief reviewers on escalation rights"], "exit_criteria": "Pilot teams know labels, owners, and inspection cadence."},
            {"phase": "Live pilot", "duration": "Weeks 1-4", "actions": ["Apply labels to every PR", "Run weekly calibration", "Record escalations and rework samples"], "exit_criteria": "At least four weekly inspections completed."},
            {"phase": "Decision and scale", "duration": "Week 5", "actions": ["Compare metrics and sentiment", "Revise labels", "Decide whether to automate metadata capture"], "exit_criteria": "Owner approves continue, revise, or stop decision."},
        ],
        "inspection_plan": "Inspect weekly samples of merged PRs, comparing risk labels, review depth, tests, escalations, defects, rework, and reviewer sentiment. Treat findings as mechanism calibration, not individual ranking.",
        "revision_plan": "Revise label definitions, required evidence, and high-risk thresholds after each weekly inspection when drift or friction is visible; keep prior versions in the run record.",
        "revision_rules": [
            {"trigger": "Escalation rate exceeds 30 percent for two weeks", "review_owner": "tech lead", "action": "Recalibrate label definitions and examples.", "record_to_update": "PR risk-label guide"},
            {"trigger": "Low-risk p75 latency increases without rework improvement", "review_owner": "engineering manager", "action": "Remove unnecessary template fields from low-risk path.", "record_to_update": "Risk-aware review template"},
            {"trigger": "High-risk PR has post-merge missed-risk rework", "review_owner": "tech lead", "action": "Add a risky-path evidence requirement or escalation trigger.", "record_to_update": "Review escalation log"},
            {"trigger": "Developers report surveillance concern", "review_owner": "engineering manager", "action": "Adjust reporting aggregation and communication.", "record_to_update": "Weekly inspection dashboard"},
        ],
        "risks": ["label gaming", "template fatigue", "overuse of high-ceremony review", "reviewer load concentration", "metrics perceived as individual scoring"],
    }


def product_feedback_blueprint(ids: list[str]) -> dict[str, Any]:
    base = common_blueprint_sections(
        ids,
        ["feedback intake form", "evidence score rubric", "decision log", "monthly theme review packet", "submitter response template"],
        ["feedback items with source links", "evidence score distribution", "decision closure rate", "revisited decisions with new evidence", "submitter confidence pulse"],
    )
    return {
        **base,
        "title": "Product Feedback Triage Mechanism",
        "purpose": "Turn scattered product feedback into traceable product decisions while preserving judgment and reducing anecdote-driven roadmap churn.",
        "chosen_mechanism": "Evidence-scored triage with source-linked feedback, explicit dispositions, segment context, decision logs, and scheduled revisit triggers.",
        "operating_cadence": "Weekly triage for new high-signal feedback, monthly theme review, and quarterly calibration against roadmap outcomes.",
        "owners": ["product manager", "support lead", "sales/customer success lead", "design lead", "engineering lead"],
        "trigger_conditions": ["New feedback from strategic account or repeated segment", "Support ticket cluster crosses threshold", "Sales or customer success submits revenue-risk note", "User interview reveals unclear job-to-be-done or workflow blocker"],
        "workflow_steps": [
            {"step_id": "W1", "name": "Capture source-linked feedback", "trigger": "Feedback arrives through support, sales, interview, email, or Slack", "owner": "submitter", "action": "Record source, customer segment, verbatim signal, and consent/visibility notes.", "output": "Feedback intake item", "evidence_used": pick(ids, 0, 2), "exit_criteria": "Feedback has a source and enough context to triage."},
            {"step_id": "W2", "name": "Score evidence quality", "trigger": "New feedback item enters queue", "owner": "product manager", "action": "Score frequency, segment fit, job clarity, revenue/churn context, and product strategy fit separately.", "output": "Evidence-scored feedback item", "evidence_used": pick(ids, 2, 2), "exit_criteria": "Evidence score and uncertainty are visible."},
            {"step_id": "W3", "name": "Group into candidate themes", "trigger": "Weekly triage review", "owner": "product manager", "action": "Cluster related items without erasing source differences or contradictory signals.", "output": "Theme candidate with supporting and conflicting evidence", "evidence_used": pick(ids, 4, 2), "exit_criteria": "Theme has source count, segment, and evidence caveats."},
            {"step_id": "W4", "name": "Make disposition decision", "trigger": "Theme reaches review threshold or strategic exception", "owner": "product manager", "action": "Choose accept, reject, defer, learn more, or attach to existing roadmap item.", "output": "Decision log entry", "evidence_used": pick(ids, 6, 2), "exit_criteria": "Disposition, reason, owner, and revisit trigger are recorded."},
            {"step_id": "W5", "name": "Review high-impact conflicts", "trigger": "High revenue pressure conflicts with evidence quality or strategy", "owner": "product leadership", "action": "Resolve trade-off with customer-facing context and product strategy.", "output": "Escalated decision record", "evidence_used": pick(ids, 8, 2), "exit_criteria": "Accepted trade-off is explicit and visible."},
            {"step_id": "W6", "name": "Close the loop with submitters", "trigger": "Decision is logged", "owner": "support or customer success lead", "action": "Send summary back to relevant submitters and explain disposition.", "output": "Submitter response", "evidence_used": pick(ids, 10, 2), "exit_criteria": "Submitter can see decision and next trigger."},
            {"step_id": "W7", "name": "Inspect decisions monthly", "trigger": "Monthly product review", "owner": "product manager", "action": "Audit decisions, stale themes, repeated rejects, and evidence-score drift.", "output": "Theme review packet", "evidence_used": pick(ids, 12, 3), "exit_criteria": "Revision actions are assigned."},
        ],
        "roles": [
            {"role": "Submitter", "responsibilities": ["Capture source context", "Preserve verbatim feedback when allowed"], "decision_rights": ["Request triage review"]},
            {"role": "Product manager", "responsibilities": ["Score evidence", "Own disposition and decision log"], "decision_rights": ["Accept, reject, defer, or request more discovery"]},
            {"role": "Support lead", "responsibilities": ["Validate ticket frequency", "Represent operational pain"], "decision_rights": ["Escalate repeated support themes"]},
            {"role": "Sales/customer success lead", "responsibilities": ["Provide account context", "Separate revenue pressure from product evidence"], "decision_rights": ["Escalate strategic-account conflict"]},
            {"role": "Product leadership", "responsibilities": ["Resolve roadmap trade-offs", "Approve strategic exceptions"], "decision_rights": ["Override default disposition with documented rationale"]},
        ],
        "artifact_specs": [
            {"artifact": "Feedback intake form", "purpose": "Capture source, segment, verbatim signal, and context.", "owner": "submitter", "required_fields": ["source", "segment", "customer job", "verbatim signal"], "update_cadence": "Per feedback item"},
            {"artifact": "Evidence score rubric", "purpose": "Separate evidence quality from priority.", "owner": "product manager", "required_fields": ["frequency score", "segment fit", "job clarity", "confidence"], "update_cadence": "Monthly calibration"},
            {"artifact": "Decision log", "purpose": "Record product disposition and revisit trigger.", "owner": "product manager", "required_fields": ["decision", "rationale", "owner", "revisit trigger"], "update_cadence": "Per decision"},
            {"artifact": "Monthly theme review packet", "purpose": "Inspect stale themes and repeated decisions.", "owner": "product manager", "required_fields": ["theme", "supporting sources", "conflicting signals", "recommended action"], "update_cadence": "Monthly"},
        ],
        "metric_definitions": [
            {"metric": "feedback items with source links", "definition": "Share of triaged items with source, segment, and context.", "target_signal": "Most decisions can be traced back to evidence.", "gaming_risk": "Submitters may attach weak or duplicate sources.", "inspection_cadence": "Weekly"},
            {"metric": "evidence score distribution", "definition": "Distribution of quality scores by channel and segment.", "target_signal": "The team sees which channels produce decision-grade evidence.", "gaming_risk": "Scores may inflate over time.", "inspection_cadence": "Monthly"},
            {"metric": "decision closure rate", "definition": "Share of reviewed themes with explicit disposition.", "target_signal": "Feedback does not disappear into informal discussion.", "gaming_risk": "PMs may close items too quickly.", "inspection_cadence": "Monthly"},
            {"metric": "revisited decisions with new evidence", "definition": "Count of logged decisions reopened because trigger conditions were met.", "target_signal": "The mechanism learns from new signals.", "gaming_risk": "Teams may reopen too many decisions to avoid saying no.", "inspection_cadence": "Monthly"},
            {"metric": "submitter confidence pulse", "definition": "Short pulse on whether support/sales/design know what happened to feedback.", "target_signal": "Submitters trust the loop enough to keep contributing.", "gaming_risk": "Responses may reflect relationship friction instead of mechanism quality.", "inspection_cadence": "Quarterly"},
        ],
        "anti_gaming_controls": [
            {"risk": "Revenue pressure dominates evidence", "control": "Score revenue impact separately from evidence quality and require product leadership rationale for overrides.", "owner": "product leadership", "inspection_method": "Monthly exception review"},
            {"risk": "Duplicate feedback inflates frequency", "control": "Cluster by customer/job and dedupe before frequency scoring.", "owner": "product manager", "inspection_method": "Theme packet audit"},
            {"risk": "Weak evidence gets scored high", "control": "Require source link and confidence note for high-scoring items.", "owner": "product manager", "inspection_method": "Random source audit"},
            {"risk": "Decision log goes stale", "control": "Every defer/reject decision gets a revisit trigger or explicit no-revisit reason.", "owner": "product manager", "inspection_method": "Monthly stale-decision report"},
            {"risk": "Strategic low-volume feedback is ignored", "control": "Allow strategic exception lane with explicit rationale and product-lead approval.", "owner": "product leadership", "inspection_method": "Quarterly exception review"},
        ],
        "rollout_plan": [
            {"phase": "Design and calibration", "duration": "Week 0", "actions": ["Select feedback fields", "Calibrate evidence scoring with past examples", "Train support and sales submitters"], "exit_criteria": "Submitters can create decision-grade items."},
            {"phase": "Pilot triage", "duration": "Weeks 1-4", "actions": ["Run weekly triage", "Record dispositions", "Close loop with submitters"], "exit_criteria": "At least 30 items triaged and decisions logged."},
            {"phase": "Monthly operating rhythm", "duration": "Month 2 onward", "actions": ["Publish theme review packet", "Audit stale decisions", "Tune scoring rubric"], "exit_criteria": "Leadership approves mechanism as recurring product ritual."},
        ],
        "inspection_plan": "Inspect weekly queue quality and monthly theme decisions, paying special attention to high-pressure requests, stale rejected themes, conflicting evidence, and submitter trust.",
        "revision_plan": "Revise scoring weights, required fields, and revisit triggers when source quality drifts, decision logs stale, or roadmap decisions repeatedly reopen.",
        "revision_rules": [
            {"trigger": "More than 20 percent of items lack usable source context", "review_owner": "product manager", "action": "Revise intake fields and submitter guidance.", "record_to_update": "Feedback intake form"},
            {"trigger": "Evidence scores cluster at the top for two reviews", "review_owner": "product manager", "action": "Recalibrate rubric examples and require confidence notes.", "record_to_update": "Evidence score rubric"},
            {"trigger": "Rejected theme reappears in three channels", "review_owner": "product leadership", "action": "Reopen decision and inspect prior rationale.", "record_to_update": "Decision log"},
            {"trigger": "Submitter confidence drops below pilot baseline", "review_owner": "support lead", "action": "Improve closure messages and decision visibility.", "record_to_update": "Submitter response template"},
        ],
        "risks": ["score inflation", "anecdote dominance", "decision-log staleness", "submitter fatigue", "strategic feedback underweighted"],
    }


def launch_readiness_blueprint(ids: list[str]) -> dict[str, Any]:
    base = common_blueprint_sections(
        ids,
        ["launch tier rubric", "readiness owner matrix", "blocker register", "go/no-go decision record", "rollback criteria checklist"],
        ["readiness items green two weeks before launch", "blocker age by owner", "late readiness changes", "residual risks accepted", "post-launch support escalations"],
    )
    return {
        **base,
        "title": "Launch Readiness Mechanism",
        "purpose": "Make launch readiness inspectable earlier while preserving explicit decision rights and avoiding paperwork for minor releases.",
        "chosen_mechanism": "Tiered launch readiness lane with early checkpoints, named functional owners, blocker aging, rollback criteria, and explicit residual-risk acceptance.",
        "operating_cadence": "Launch tier assigned at planning; readiness inspected at four weeks, two weeks, one week, and go/no-go; post-launch retro closes the loop.",
        "owners": ["launch owner", "engineering lead", "QA lead", "support lead", "legal/marketing owners", "executive sponsor"],
        "trigger_conditions": ["Major feature or customer-visible launch", "Launch touches legal, support, marketing, or data-risk surfaces", "Rollback requires coordination across teams", "Late scope, copy, or compliance changes appear after QA starts"],
        "workflow_steps": [
            {"step_id": "W1", "name": "Assign launch tier", "trigger": "Launch enters planning", "owner": "launch owner", "action": "Classify launch tier based on customer impact, data risk, support load, and rollback complexity.", "output": "Launch tier and readiness path", "evidence_used": pick(ids, 0, 2), "exit_criteria": "Tier and required checkpoints are recorded."},
            {"step_id": "W2", "name": "Name functional owners", "trigger": "Tier requires readiness lane", "owner": "launch owner", "action": "Assign owners for engineering, QA, support, legal, marketing, analytics, and rollback.", "output": "Readiness owner matrix", "evidence_used": pick(ids, 2, 2), "exit_criteria": "Every required domain has one accountable owner."},
            {"step_id": "W3", "name": "Open readiness register", "trigger": "Owners assigned", "owner": "launch owner", "action": "Create blocker register with status, dependency, risk, due date, and unblock path.", "output": "Blocker register", "evidence_used": pick(ids, 4, 2), "exit_criteria": "All known risks have owner, due date, and next action."},
            {"step_id": "W4", "name": "Two-week readiness inspection", "trigger": "Two weeks before launch", "owner": "launch owner", "action": "Review blocker age, support/legal/marketing readiness, rollback criteria, and residual risks.", "output": "Two-week readiness decision", "evidence_used": pick(ids, 6, 2), "exit_criteria": "Red/yellow items have escalation path or launch date risk."},
            {"step_id": "W5", "name": "Go/no-go decision", "trigger": "Final readiness checkpoint", "owner": "executive sponsor", "action": "Accept, defer, or narrow launch based on readiness evidence and residual risk.", "output": "Go/no-go record", "evidence_used": pick(ids, 8, 2), "exit_criteria": "Decision, residual risks, and rollback path are recorded."},
            {"step_id": "W6", "name": "Launch-day monitoring", "trigger": "Launch begins", "owner": "engineering lead", "action": "Monitor support signals, rollback thresholds, key metrics, and customer-facing issues.", "output": "Launch monitoring notes", "evidence_used": pick(ids, 10, 2), "exit_criteria": "Launch passes monitoring window or rollback criteria are invoked."},
            {"step_id": "W7", "name": "Post-launch inspection", "trigger": "Monitoring window closes", "owner": "launch owner", "action": "Compare readiness signals to actual launch outcomes and revise tier/checklist rules.", "output": "Launch retro and revision actions", "evidence_used": pick(ids, 12, 3), "exit_criteria": "Mechanism revisions are assigned."},
        ],
        "roles": [
            {"role": "Launch owner", "responsibilities": ["Run readiness cadence", "Maintain blocker register"], "decision_rights": ["Escalate owner misses and readiness gaps"]},
            {"role": "Engineering lead", "responsibilities": ["Own technical readiness and rollback", "Confirm monitoring signals"], "decision_rights": ["Block launch for unresolved technical risk"]},
            {"role": "Functional owners", "responsibilities": ["Own support, legal, marketing, QA, and analytics readiness", "Provide evidence for signoff"], "decision_rights": ["Flag domain-specific launch blockers"]},
            {"role": "Executive sponsor", "responsibilities": ["Accept residual risk", "Resolve cross-functional conflicts"], "decision_rights": ["Approve, defer, or narrow launch"]},
            {"role": "Customer-facing lead", "responsibilities": ["Represent customer impact", "Coordinate advisory messaging"], "decision_rights": ["Escalate customer-readiness gaps"]},
        ],
        "artifact_specs": [
            {"artifact": "Launch tier rubric", "purpose": "Right-size readiness ceremony by launch risk.", "owner": "launch owner", "required_fields": ["customer impact", "data risk", "rollback complexity", "support load"], "update_cadence": "Quarterly and after major retro"},
            {"artifact": "Readiness owner matrix", "purpose": "Make every domain owner explicit.", "owner": "launch owner", "required_fields": ["domain", "owner", "backup", "signoff evidence"], "update_cadence": "Per launch"},
            {"artifact": "Blocker register", "purpose": "Track readiness gaps and unblock paths.", "owner": "launch owner", "required_fields": ["blocker", "owner", "age", "next action"], "update_cadence": "At every checkpoint"},
            {"artifact": "Go/no-go decision record", "purpose": "Record launch decision and residual risk.", "owner": "executive sponsor", "required_fields": ["decision", "accepted risks", "rollback path", "approver"], "update_cadence": "Per go/no-go"},
        ],
        "metric_definitions": [
            {"metric": "readiness items green two weeks before launch", "definition": "Share of required readiness items green at the two-week checkpoint.", "target_signal": "Important gaps surface before launch week.", "gaming_risk": "Owners may mark green without evidence.", "inspection_cadence": "Per launch"},
            {"metric": "blocker age by owner", "definition": "Days blockers remain open grouped by functional owner.", "target_signal": "Escalation happens before late blockers accumulate.", "gaming_risk": "Blockers may be split or renamed to reset age.", "inspection_cadence": "Twice weekly during launch window"},
            {"metric": "late readiness changes", "definition": "Readiness-impacting changes after QA, legal, or support signoff.", "target_signal": "Late changes become visible and reviewed.", "gaming_risk": "Teams may treat changes as non-readiness-impacting.", "inspection_cadence": "Per checkpoint"},
            {"metric": "residual risks accepted", "definition": "Risks explicitly accepted at go/no-go with owner and mitigation.", "target_signal": "Launch risk is owned instead of hidden.", "gaming_risk": "Everything becomes accepted residual risk.", "inspection_cadence": "Go/no-go and retro"},
            {"metric": "post-launch support escalations", "definition": "Support issues tied to missed readiness assumptions.", "target_signal": "Mechanism revisions target real launch misses.", "gaming_risk": "Issues may be labeled unrelated to launch.", "inspection_cadence": "Post-launch retro"},
        ],
        "anti_gaming_controls": [
            {"risk": "Greenwashing readiness", "control": "Green status requires evidence link or owner note at checkpoints.", "owner": "launch owner", "inspection_method": "Sample green items before go/no-go"},
            {"risk": "Downgrading launch tier", "control": "Tier changes require launch owner and sponsor rationale.", "owner": "executive sponsor", "inspection_method": "Tier-change audit"},
            {"risk": "Late blocker hiding", "control": "Blocker register tracks age and missing owner fields.", "owner": "launch owner", "inspection_method": "Checkpoint review"},
            {"risk": "Paperwork for minor launches", "control": "Use tier rubric to exempt low-risk launches from full lane.", "owner": "launch owner", "inspection_method": "Quarterly exemption review"},
            {"risk": "Checklist replaces judgment", "control": "Go/no-go requires residual-risk narrative, not only status counts.", "owner": "executive sponsor", "inspection_method": "Decision-record review"},
        ],
        "rollout_plan": [
            {"phase": "Pilot setup", "duration": "Week 0", "actions": ["Define launch tiers", "Create owner matrix template", "Pick two upcoming launches"], "exit_criteria": "Pilot launch owners understand cadence and artifacts."},
            {"phase": "Run readiness lane", "duration": "Next two launches", "actions": ["Hold checkpoints", "Track blockers", "Record go/no-go decisions"], "exit_criteria": "Each launch has complete readiness and decision records."},
            {"phase": "Mechanism revision", "duration": "After pilot launches", "actions": ["Compare readiness signals to outcomes", "Adjust tiers", "Remove unnecessary fields"], "exit_criteria": "Sponsor approves revised recurring mechanism."},
        ],
        "inspection_plan": "Inspect launch readiness at each checkpoint and after launch, comparing green status, blocker aging, late changes, residual risks, support escalations, and rollback readiness.",
        "revision_plan": "Revise tier thresholds, owner requirements, blocker fields, and checkpoint timing after each launch retro when late risk, greenwashing, or paperwork burden appears.",
        "revision_rules": [
            {"trigger": "Green item lacks evidence at go/no-go", "review_owner": "launch owner", "action": "Add evidence requirement or sample check for that domain.", "record_to_update": "Readiness owner matrix"},
            {"trigger": "Blocker older than seven days without escalation", "review_owner": "launch owner", "action": "Escalate to sponsor and revise blocker-aging rule.", "record_to_update": "Blocker register"},
            {"trigger": "Minor launch uses full ceremony without risk justification", "review_owner": "launch owner", "action": "Adjust launch tier rubric.", "record_to_update": "Launch tier rubric"},
            {"trigger": "Post-launch issue maps to missed readiness assumption", "review_owner": "engineering lead", "action": "Add or revise checkpoint evidence requirement.", "record_to_update": "Go/no-go decision record"},
        ],
        "risks": ["greenwashing status", "paperwork for minor launches", "late legal or marketing change", "diffuse accountability", "residual risk overuse"],
    }
