# Claim-Source Appendix

## C001: The PR template should require a risk label, behavior-change summary, test evidence, rollback or reversibility note, and agent-use/manual-inspection fields when applicable because reviewers repeatedly lacked these signals before review.
- S011: Evidence card not found in synthesized evidence.
- S014: Evidence card not found in synthesized evidence.
- S012: Evidence card not found in synthesized evidence.
- E001: Evidence card not found in synthesized evidence.

## C002: Risk labels should be based on affected behavior and rollback difficulty rather than file count, agent status, passing tests, or author confidence.
- S002: Evidence card not found in synthesized evidence.
- S017: Evidence card not found in synthesized evidence.
- S018: The draft risk labels define critical risk broadly but do not provide repository-specific thresholds or examples.
- S010: Evidence card not found in synthesized evidence.
- E002: Evidence card not found in synthesized evidence.

## C003: Service-boundary behavior changes should default to at least medium risk, and unclear rollback, migration, or plausible customer-visible failure should raise the label to high.
- S002: Evidence card not found in synthesized evidence.
- S021: Evidence card not found in synthesized evidence.
- S020: Evidence card not found in synthesized evidence.
- S010: Evidence card not found in synthesized evidence.
- E003: Evidence card not found in synthesized evidence.

## C004: Low-risk PRs need a short path so the mechanism does not add ceremony to small, localized, reversible changes.
- S006: Evidence card not found in synthesized evidence.
- S008: Evidence card not found in synthesized evidence.
- S013: Evidence card not found in synthesized evidence.
- S015: Evidence card not found in synthesized evidence.
- E004: Evidence card not found in synthesized evidence.

## C005: Agent use should be disclosed as review context, but agent assistance should not automatically make a PR high risk.
- S001: Evidence card not found in synthesized evidence.
- S004: Evidence card not found in synthesized evidence.
- S015: Evidence card not found in synthesized evidence.
- S014: Evidence card not found in synthesized evidence.
- E005: Evidence card not found in synthesized evidence.

## C006: Generated tests should count as evidence only when they cover the risky behavior path rather than implementation details or helper calls.
- S008: Evidence card not found in synthesized evidence.
- S017: Evidence card not found in synthesized evidence.
- S019: Evidence card not found in synthesized evidence.
- S022: Evidence card not found in synthesized evidence.
- S015: Evidence card not found in synthesized evidence.
- E006: Evidence card not found in synthesized evidence.

## C007: Reviewers need explicit authority to escalate risk labels, and the escalation should be recorded procedurally so it is not personalized.
- S015: Evidence card not found in synthesized evidence.
- S010: Evidence card not found in synthesized evidence.
- S020: Evidence card not found in synthesized evidence.
- S017: Evidence card not found in synthesized evidence.
- E007: Evidence card not found in synthesized evidence.

## C008: Slack or side-channel decisions that affect label, rollback, test scope, architecture rationale, or merge condition should be copied back into the PR record.
- S005: Evidence card not found in synthesized evidence.
- S012: Evidence card not found in synthesized evidence.
- S017: Evidence card not found in synthesized evidence.
- S020: Evidence card not found in synthesized evidence.
- S022: Evidence card not found in synthesized evidence.
- E008: Evidence card not found in synthesized evidence.

## C009: Weekly calibration should inspect label escalations, one rework case, low-risk burden, reviewer load, exceptions, and copy-back failures; monthly review should revise labels, templates, local critical definitions, bot rules, sampling, and stop conditions.
- S013: Evidence card not found in synthesized evidence.
- S004: Evidence card not found in synthesized evidence.
- S006: Evidence card not found in synthesized evidence.
- S016: Evidence card not found in synthesized evidence.
- S003: Evidence card not found in synthesized evidence.
- E009: Evidence card not found in synthesized evidence.

## C010: Team-level metrics should improve workflow health and must not be used to rank individual productivity, generation speed, agent use, or rework.
- S001: Evidence card not found in synthesized evidence.
- S004: Evidence card not found in synthesized evidence.
- S006: Evidence card not found in synthesized evidence.
- S013: Evidence card not found in synthesized evidence.
- E010: Evidence card not found in synthesized evidence.

## C011: Manual rollout should precede bot reminders or merge checks because the evidence supports automation only after humans agree the labels and artifacts are useful.
- S007: Evidence card not found in synthesized evidence.
- S006: Evidence card not found in synthesized evidence.
- S013: Evidence card not found in synthesized evidence.
- E011: Evidence card not found in synthesized evidence.

## C012: Exception logging is needed when normal owner-review, split-review, rollback, or evidence rules cannot be followed.
- S003: Evidence card not found in synthesized evidence.
- S013: Evidence card not found in synthesized evidence.
- E012: Evidence card not found in synthesized evidence.

## C013: Reviewer load must be monitored so high-risk review does not concentrate on a few people and produce latency or burnout.
- S016: Evidence card not found in synthesized evidence.
- S004: Evidence card not found in synthesized evidence.
- S006: Evidence card not found in synthesized evidence.
- E013: Evidence card not found in synthesized evidence.

## C014: The baseline showed low label coverage and recurring review ambiguity, so label presence, follow-up fixes, reviewer rework notes, and uncopied Slack context should be tracked during rollout.
- S005: Evidence card not found in synthesized evidence.
- S012: Evidence card not found in synthesized evidence.
- S021: Evidence card not found in synthesized evidence.
- E014: Evidence card not found in synthesized evidence.

## C015: Critical-risk categories require local repository or service-area definitions, especially for security, compliance, billing, auth, destructive migration, production incident, and launch-blocking changes.
- S018: The draft risk labels define critical risk broadly but do not provide repository-specific thresholds or examples.
- E015: Evidence card not found in synthesized evidence.
