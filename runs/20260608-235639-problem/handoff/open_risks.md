# Open Risks

## Blueprint Risks
- Trade-off: higher-risk PRs will take more upfront work because risky-path evidence, owner review, and rollback proof take time; the intended benefit is less ambiguous review and fewer missed-risk follow-ups.
- Trade-off: keeping low-risk work lightweight increases the chance of under-labeling; reviewer escalation and audit sampling are compensating controls.
- Adoption burden: the manual template, weekly calibration, audit sampling, and exception log require facilitator discipline before automation exists.
- Adoption burden: local critical-risk registers require code owners and tech leads to define service-area triggers rather than rely on generic labels.
- Gaming vector: authors may label by small file count, passing tests, or confidence instead of affected behavior and rollback difficulty.
- Gaming vector: authors may omit agent-use or manual-inspection notes if disclosure is treated as suspicion rather than context.
- Gaming vector: teams may move disputes to Slack and not copy the final decision back to the PR.
- Gaming vector: managers may convert workflow metrics into individual productivity or agent-use rankings despite the stated purpose.
- Operational risk: reviewer escalation norms may decay without weekly calibration and visible examples.
- Operational risk: code owner and high-risk review work may concentrate on a few reviewers.
- Operational risk: bot reminders may become noisy if introduced before artifacts are trusted.
- Residual risk: audit sampling will miss some under-labeled PRs, and increasing sample size raises process cost.
- Residual risk: no template can replace knowledgeable reviewer judgment for subtle behavior or architecture risk.

## Gaming Risks
- Authors may label risky changes as low by emphasizing small file count, passing tests, or confidence, even when behavior crosses service boundaries or changes customer-visible paths.
- Authors may describe behavior changes as refactors to avoid owner review, especially when generated refactors and behavior changes are bundled together.
- Authors may split a high-risk change into several low-risk PRs so each PR appears reversible while the aggregate change affects a risky path.
- Generated tests may be used as evidence even when they verify helper calls, snapshots, or implementation details rather than the risky behavior path.
- Agent use may be omitted or minimized to avoid scrutiny, particularly if the team informally treats agent-assisted work as suspicious.
- Reviewers may avoid escalating labels to preserve relationships, reduce conflict, or keep latency metrics low, causing labels to become performative.
- Side-channel decisions may remain in Slack because copying them back feels redundant after consensus is reached, leaving future reviewers and auditors without the rationale.
- Teams may optimize for low escalation rate or fast review latency instead of label accuracy, evidence quality, and reduced missed-risk rework.
- Managers may use team metrics to infer individual productivity, agent usage, or review speed despite the stated prohibition, damaging trust and adoption.
- High-risk reviewers may become bottlenecks and then approve with weaker evidence to clear queues, especially if reviewer load concentration is tracked but not acted on.

## Bureaucracy Risks
- Low-risk PRs can accumulate medium/high-risk fields over time, especially if the template is implemented as one large checklist instead of conditional sections. That would raise low-risk latency without improving quality, directly threatening adoption.
- Weekly calibration can become a standing meeting with stale dashboards if each session lacks a fixed decision rule: review escalations, inspect one rework case, check low-risk burden, check reviewer load, review exceptions, then decide whether to change labels, template text, routing, or nothing.
- Owner routing can overload a small set of code owners or tech leads if service-boundary changes default to medium without a load-balancing rule, backup owner list, or exception expiry. The mechanism could then slow exactly the changes it is meant to clarify.
- Exception logging can become a rubber stamp if exceptions are reviewed only for completeness rather than repeated patterns. Owner-unavailable and generated-refactor exceptions need escalation when they recur.
- Bot reminders can turn into noise if introduced before teams agree that labels and artifacts are useful. Early automation may train authors to satisfy fields mechanically rather than surface actual behavior risk.
- Local critical-risk definitions are still under-specified. Without repository-level triggers for security, compliance, billing, auth, destructive migration, production incident, and launch-blocking work, teams may argue late about whether a change is critical.
- Metrics governance is not yet operational enough. Team-level dashboards can still be reverse-engineered into individual rankings when reviewer, author, agent-use, or rework data is visible at low sample sizes.
- Slack copy-back requirements can create extra clerical burden unless the mechanism defines exactly which decisions must be copied back, by whom, and by when.

## Mitigations
- Revise the PR template into conditional blocks. All PRs require risk label, behavior-change summary, label reason, test evidence note, and reversibility statement. Agent-assisted PRs additionally require agent-use note, generated-code inspection note, manual edits made, and generated code rejected. Medium/high/critical blocks appear only when selected or escalated.
- Define escalation authority before rollout. Reviewer escalation pauses merge until the author updates the label/evidence or requests adjudication. Code owner decides owned-area medium/high disputes. Tech lead resolves unresolved label disputes, high-risk rollback adequacy, PR-splitting disputes, and owner-unavailable exceptions. Critical changes follow the local designated owner path.
- Add a side-channel copy-back artifact with required fields: decision source, date, participants or role names, final label if changed, behavior-risk reason, required evidence or merge condition, rollback/test decision, and PR comment link. Owner: author by default; reviewer owns it if they initiated escalation. Deadline: before merge or within one business day, whichever comes first.
- Make generated-test evidence inspectable with a risky-path rubric. Evidence must name the failure mode, user or system behavior affected, test type, assertion proving the behavior, and why mocks/snapshots are sufficient or insufficient. Generated tests that only assert helper calls do not satisfy medium/high evidence.
- Add aggregate-risk controls for PR splitting and bundling. Any series of linked PRs touching the same risky path within a short rollout window must declare the parent behavior change. Reviewers or tech leads can require splitting generated refactors away from behavior changes or combining risk evidence across related PRs.
- Operationalize audit sampling. Weekly sample should include all critical merges, a fixed share of high-risk merges, at least one medium service-boundary change, and a small random sample of low-risk PRs with risky keywords or surfaces. Audit records compare declared label, actual behavior surface, test adequacy, rollback evidence, Slack copy-back, and follow-up fixes.
- Set metric formulas and anti-metric-gaming rules. Track label presence before review, escalation rate, review latency by label, missed-risk rework, context-request count, copy-back rate, exception recurrence, low-risk latency, and reviewer load concentration. Interpret low escalation rate as ambiguous unless audit label accuracy is also healthy.
- Protect metrics from surveillance drift. Publish only team-level aggregates above a minimum sample size, suppress author-level and agent-use rankings, restrict raw audit notes to calibration owners, and add a stop condition if metrics appear in performance review, promotion, or individual productivity discussions.
- Bound low-risk burden with a service-level guardrail. If low-risk p75 review latency rises for two consecutive inspection periods without a corresponding drop in missed-risk rework or context requests, remove fields, shorten prompts, or pause new automation for low-risk PRs.
- Add owner-load balancing. Maintain primary and backup owners per risky surface, rotate audit ownership, inspect high-risk PR count and context-request load weekly, and trigger rerouting or capacity review when high-risk work concentrates on a small set of reviewers.
- Gate bot rollout explicitly. Non-blocking reminders become eligible only after manual label presence is high, reviewers use labels in practice, low-risk latency is stable, and calibration finds the artifacts useful. Blocking checks should remain out of scope until the team has at least one full revision cycle without surveillance or low-risk-burden stop conditions.
- Define revision rules. Weekly calibration may change examples, wording, routing, or evidence prompts. Monthly review updates local critical triggers, bot rules, sampling design, retention, exception thresholds, and rollback evidence standards. Immediate revision is triggered by severe missed-risk rework, repeated exceptions, or evidence that labels are ignored.

## Residual Risks
- The mechanism still depends on reviewer judgment; no template or bot can fully detect subtle behavior risk before a knowledgeable reviewer inspects the change.
- Some adoption burden is unavoidable for high-risk PRs because rollback, owner review, and risky-path evidence take time. The intended trade-off is slower high-risk review for fewer ambiguous merges and missed-risk follow-ups.
- Audit sampling will miss some under-labeled PRs. Increasing sample size improves detection but adds process cost, so the cadence must remain adjustable.
- Local critical-risk definitions can drift as systems change. Monthly review reduces this risk but does not eliminate late disagreement.
- Team-level metrics can still create perceived surveillance if trust is already low. Governance rules and suppression thresholds help, but leaders must consistently avoid individual ranking.
- Non-blocking bot reminders may still produce alert fatigue if labels are ambiguous or PR authors frequently work across services with different local rules.
- Reviewer load concentration may persist if domain expertise is scarce. The mechanism can surface the bottleneck, but staffing, ownership, and training decisions are outside the PR workflow itself.
