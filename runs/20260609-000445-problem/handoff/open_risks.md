# Open Risks

## Blueprint Risks
- The mechanism adds recurring operating load; without protected PM capacity, the ledger and follow-up queue will decay.
- Judgment remains partly subjective by design; the mechanism makes trade-offs inspectable but cannot remove disagreement about strategy fit, segment importance, or revenue trade-offs.
- Privacy and visibility rules must be settled before launch so account names, source links, and verbatim quotes are handled consistently.
- A disconnected system of record can turn the mechanism into manual reconciliation work.
- Leadership can still normalize strategic overrides unless exception audits have consequences.
- If the score is treated as the decision, the mechanism will create false precision and weaken accountable PM judgment.
- If the intake trigger stays too broad, frontline teams may over-submit weak notes or stop complying.

## Gaming Risks
- Submitters can split one account's issue across channels or contacts to make repeated complaints look like broader independent-account evidence unless account identity resolution is enforced.
- Sales or CS can frame buyer claims as user workflow evidence by adding vague job language without a direct quote, observed behavior, or source link.
- Teams can game segment fit once segment weighting exists by labeling accounts as target, strategic, enterprise, compliance-sensitive, or renewal-risk without defined eligibility rules.
- Submitters can attach requests to broad themes such as audit history or activation clarity to inherit a stronger existing evidence score, even when the new request has a different workflow.
- Revenue pressure can still dominate through the strategic-exception lane if leadership overrides are frequent, loosely expired, or reviewed only before roadmap planning.
- PMs can preserve favored decisions by setting revisit triggers that are too narrow, too subjective, or hard for submitters to satisfy.
- Metrics can be gamed directly: completeness rate can rise through low-quality field filling, clear-job rate can rise through formulaic job statements, and follow-up latency can improve through shallow status updates.

## Bureaucracy Risks
- The materiality trigger is too broad: almost any support, sales, CS, interview, win/loss, compliance, renewal, or roadmap-related signal can require intake within two business days, so frontline teams may either over-submit weak notes or stop complying.
- Weekly triage plus monthly hygiene plus quarterly metric review plus pre-roadmap exception audits creates four recurring ceremonies; without strict thresholds, option_1 can become a meeting system rather than a decision system.
- The intake record has many required fields, including segment, job, evidence, impact, urgency, frequency, confidence, visibility, source link, and revenue-pressure flag; this may exceed the intended lightweight burden for sales, support, and CS.
- Decision-log completeness can become performative: teams may fill rationale, owner, follow-up, and revisit fields with generic text to satisfy hygiene checks instead of clarifying actual judgment.
- Theme grouping can become backlog administration if product must deduplicate, score, link, and follow up on every weak note manually before a system of record and capacity limits are chosen.
- The mechanism depends heavily on PM/product ops discipline; if ownership is ambiguous, triage, scoring, follow-up, and stale-theme expiry will decay after the pilot.

## Mitigations
- Narrow the intake trigger before rollout: require formal intake only when a signal names a user workflow, decision implication, support burden, renewal/expansion risk, repeated account signal, or roadmap request; route vague comments to a lightweight observation queue reviewed in batch.
- Add triage lanes with service levels: below-threshold observations reviewed monthly, normal material items reviewed weekly, high-pressure exceptions reviewed only when revenue pressure conflicts with evidence quality, and urgent customer-impact issues handled outside this mechanism with later logging.
- Define artifact minimums by role: submitters provide channel, account or anonymized group, segment, quote or summary, job guess, confidence, and visibility note; product owns dedupe, scoring, theme linking, disposition, rationale, and follow-up.
- Define metric quality checks, not just completion metrics: sample 10 percent of complete records monthly for source-link validity, direct-workflow evidence, segment accuracy, duplicate-account collapse, and whether follow-up explains the actual decision.
- Separate metric dashboards into health and gaming views: health tracks completeness, clear-job rate, source-link coverage, rationale gap rate, and follow-up latency; gaming view tracks clustered-account ratio, unsupported-sales-note rate, exception rate, reopen-without-trigger rate, and submitter concentration by theme.
- Make exception governance explicit: any override based on deal value, renewal timing, or named-account pressure must include current-user evidence status, owner, rationale, expiration date, expected learning, and quarterly audit outcome.
- Constrain revisit triggers: every defer/reject/learn-more decision must name a measurable reopen condition, the role that validates new evidence, and an expiry date when stale themes are archived unless new evidence arrives.
- Use a pilot kill-switch: after one feedback cycle, revise or pause expansion if submitter completion drops, weekly triage exceeds the agreed timebox, rationale gaps remain high, or more than a set share of decisions are reopened without logged new evidence.
- Calibrate quarterly with real examples from the mechanism: compare accepted discovery, learn-more, deferred, and exception themes for score-judgment divergence, then adjust required fields, segment weights, exception criteria, and thresholds.

## Residual Risks
- Even with controls, this mechanism adds recurring operational load; if product lacks protected weekly capacity, the ledger will become stale and lose trust.
- Judgment remains partly subjective by design; the mechanism can make judgment inspectable, but it cannot eliminate disagreement over strategy fit, segment importance, or revenue trade-offs.
- Privacy and visibility rules remain a blocker unless account names, verbatim quotes, source links, and submitter-facing summaries are governed before launch.
- A weak system of record can undermine adoption; if intake, theme register, decision log, follow-up queue, and dashboard live in disconnected tools, manual reconciliation will become the real process.
- Leadership can still normalize strategic overrides if exception audits have no consequence; the mechanism only exposes the override, it does not prevent it.
- The recommended option should be revised before full rollout because materiality thresholds, decision rights under revenue conflict, metric thresholds, privacy rules, system of record, and review capacity are still unresolved.
