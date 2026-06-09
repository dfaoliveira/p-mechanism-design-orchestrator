# Phased Risk-Proportional PR Review Mechanism

## Purpose
Make PR review depth proportional to behavior risk and rollback difficulty before review begins, while preserving human accountability for all merged code including generated code, reducing review ambiguity, keeping low-risk changes lightweight, and preventing the workflow from becoming individual surveillance or a code-generation speed contest.

## Chosen Mechanism
Phased Risk-Proportional PR Review: every PR receives a lightweight behavior-based risk label before review starts, evidence expands by risk level, reviewers can escalate labels procedurally, side-channel decisions are copied back into the PR, and team leads inspect workflow health weekly using team-level metrics. The mechanism starts manually, adds audit sampling, then adds non-blocking bot reminders only after the team confirms that labels and artifacts improve review clarity without harming low-risk throughput or creating surveillance pressure.

## Operating Cadence
Every PR: author completes the risk block before requesting review; reviewer checks label and evidence before choosing review depth. During review: escalations and side-channel decisions are recorded before merge. Weekly: calibration reviews escalations, one rework case, low-risk burden, reviewer load, exceptions, audit samples, and copy-back failures. Monthly: revise labels, templates, local critical triggers, bot rules, sampling, privacy controls, and stop conditions.

## Owners
- PR author
- Reviewer
- Code owner
- Tech lead
- Platform or developer-experience owner
- Team lead or engineering manager
- Rotating audit owner

## Artifacts
- PR risk block
- Reviewer escalation comment
- Side-channel copy-back note
- Local critical-risk register
- Exception log
- Post-merge audit sample record
- Team metrics view
- Weekly calibration notes
- Monthly revision decision log

## Success Metrics
- Every PR has an initial risk label before review starts.
- Agent-assisted PRs include agent-use context, generated-code inspection note, manual edits, behavior-change summary, test evidence, and rollback or reversibility evidence appropriate to the label.
- Low-risk PRs keep a short required path and do not show sustained p75 latency increase without quality benefit.
- Reviewer escalation comments are used and resolved procedurally before merge.
- Medium, high, and critical PRs show progressively stronger rationale, risky-path evidence, owner involvement, rollback or containment planning, and post-merge checks where needed.
- Slack or side-channel decisions affecting review are copied back into the PR record before merge or within one business day.
- Sampled audits show improving label accuracy and fewer generated-test evidence failures.
- Missed-risk rework and reviewer context requests decrease or become easier to inspect.
- Reviewer load concentration is visible and acted on without publishing individual rankings.
- Team-level metrics are used only for workflow improvement, not individual productivity, agent-use, speed, or rework ranking.
- Exceptions are logged with mitigation, approver, expiration or follow-up, and weekly disposition.
- Bot reminders, if introduced, reduce missing fields without alert fatigue or low-risk throughput harm.

## Trigger Conditions
- Every PR triggers a pre-review risk label: low, medium, high, or critical.
- Low risk applies only when the change is small, localized, reversible, easy to explain, and does not alter risky customer-visible or service-boundary behavior.
- Medium risk is triggered by customer-visible behavior, service integration, service-boundary behavior by default, generated code larger than the reviewer can inspect quickly, or unclear test coverage.
- High risk is triggered by data migration, billing, auth, rollback complexity, multi-service behavior, plausible customer-visible failure, checkout/retry-like risky paths, or generated code the author cannot fully explain.
- Critical risk is triggered by locally defined security, compliance, destructive migration, production incident mitigation, or launch-blocking change paths.
- Agent assistance triggers agent-use, generated-code inspection, manual-edit, and rejected-generated-code fields, but does not by itself set the risk label.
- Reviewer escalation is triggered by under-labeled behavior risk, missing rationale, weak risky-path evidence, unclear rollback, service-boundary impact, bundled generated refactor, or generated code the author cannot explain.
- Side-channel copy-back is triggered when Slack or another channel changes label, rollback plan, test scope, architecture rationale, or merge condition.
- Exception logging is triggered when owner review, split-review, rollback evidence, or normal risk-routing requirements cannot be followed.
- Post-merge audit is triggered weekly, for every critical merge, for a share of high-risk merges, for at least one medium service-boundary change, and for a random sample of low-labeled risky-surface PRs.
- Monthly revision is triggered on calendar cadence and immediately after severe missed-risk rework, repeated exceptions, surveillance pressure, reviewer overload, or sustained low-risk latency harm.

## Workflow
1. **Label Before Review** (W01)
   - Trigger: Every PR before review request
   - Owner: PR author
   - Action: Author selects low, medium, high, or critical using behavior surface and rollback difficulty, not file count, tests-passing status, agent status, or confidence.
   - Output: Completed PR risk block common section
   - Evidence used: S002, S018, S011, S014, E001, E002
   - Exit criteria: Risk label, behavior-change summary, label reason, test evidence note, and reversibility statement are present before review request.
2. **Declare Agent Context** (W02)
   - Trigger: Any agent-assisted PR
   - Owner: PR author
   - Action: Author completes agent-use context if a coding agent materially contributed to code, tests, refactor suggestions, or review notes.
   - Output: Agent context subsection in PR risk block
   - Evidence used: S001, S004, S014, S015, E005
   - Exit criteria: PR states whether an agent was used, what generated code was inspected or edited, what generated code was rejected or not accepted when applicable, and confirms the author can explain submitted code.
3. **Keep Low-Risk Path Lightweight** (W03)
   - Trigger: PR labeled low risk
   - Owner: PR author
   - Action: Author completes only the short low-risk block when the change is localized, reversible, and easy to explain.
   - Output: Low-risk PR ready for normal review
   - Evidence used: S006, S008, S013, S015, E004
   - Exit criteria: No medium/high/critical trigger is present; summary, test note, and reversibility statement are concise and sufficient.
4. **Add Medium-Risk Evidence** (W04)
   - Trigger: PR labeled or escalated to medium risk
   - Owner: PR author
   - Action: Author completes medium-risk fields for customer-visible behavior, service integration, service-boundary behavior, unclear test coverage, or generated code too large to inspect quickly.
   - Output: Medium-risk evidence block
   - Evidence used: S002, S011, S012, S021, E003
   - Exit criteria: Affected behavior, service boundary or customer-visible path, test type, owner needed, and rollback outline are recorded.
5. **Add High-Risk Evidence** (W05)
   - Trigger: PR labeled or escalated to high risk
   - Owner: PR author
   - Action: Author completes high-risk fields for migration, billing, auth, rollback complexity, multi-service behavior, customer-visible failure, or generated code the author cannot fully explain.
   - Output: High-risk evidence block and owner/tech-lead review request
   - Evidence used: S010, S017, S019, S020, S022, E003, E006
   - Exit criteria: Risky-path evidence, rollback proof or fallback, owner or tech-lead reviewer, observability or post-merge check when relevant, and explicit non-goals are recorded.
6. **Route Critical Risk** (W06)
   - Trigger: PR labeled or escalated to critical risk
   - Owner: PR author with code owner
   - Action: Author follows the local critical checklist and designated owner path for critical-risk categories.
   - Output: Critical-risk approval and audit requirement
   - Evidence used: S018, E015
   - Exit criteria: Local critical trigger, designated owner approval path, rollback or containment plan, and follow-up audit requirement are recorded.
7. **Select Review Depth** (W07)
   - Trigger: Review request received
   - Owner: Reviewer
   - Action: Reviewer reads the label and evidence before the full diff and chooses review depth accordingly.
   - Output: Review depth decision or escalation comment
   - Evidence used: S014, S015, S012, E001, E007
   - Exit criteria: Reviewer either proceeds at the declared depth or posts an escalation comment before merge.
8. **Escalate Under-Labeled Risk** (W08)
   - Trigger: Reviewer finds under-labeled or weakly evidenced risk
   - Owner: Reviewer
   - Action: Reviewer escalates procedurally when the label or evidence understates behavior risk, test weakness, rollback uncertainty, service-boundary impact, or generated-code uncertainty.
   - Output: Reviewer escalation comment
   - Evidence used: S015, S010, S017, S020, E007
   - Exit criteria: Escalation comment includes proposed label, behavior-risk reason, missing evidence, requested action, merge condition, and disposition path.
9. **Resolve Disagreement** (W09)
   - Trigger: Author disagrees with escalation or cannot satisfy evidence request
   - Owner: Author, reviewer, code owner, or tech lead
   - Action: Author updates the PR label/evidence or requests adjudication; code owner handles owned-area disputes and tech lead handles unresolved, high-risk rollback, split-PR, or exception disputes.
   - Output: Final label disposition in PR
   - Evidence used: S003, S010, S013, S020, E007, E012
   - Exit criteria: Final label and evidence are accepted by reviewer, code owner, or tech lead before merge.
10. **Copy Back Side-Channel Decisions** (W10)
   - Trigger: Slack or other side-channel changes label, rollback, test scope, architecture rationale, or merge condition
   - Owner: Author by default; reviewer if they initiated escalation
   - Action: Author or initiating reviewer copies side-channel decisions back into the PR when they affect review-critical facts.
   - Output: Side-channel copy-back note
   - Evidence used: S005, S012, S017, S020, S022, E008
   - Exit criteria: PR contains source/date, participants or roles, final label if changed, reason, test or rollback decision, and merge condition before merge or within one business day.
11. **Log Exceptions** (W11)
   - Trigger: Normal risk-routing or evidence rule cannot be followed
   - Owner: Tech lead
   - Action: Tech lead logs approved deviations from owner review, split-review, rollback evidence, or normal routing.
   - Output: Exception log entry
   - Evidence used: S003, S013, E012
   - Exit criteria: Exception log includes date, PR, risk label, exception type, reason, mitigation, approver, expiration or follow-up, and calibration disposition.
12. **Audit Post-Merge Samples** (W12)
   - Trigger: Weekly audit cadence and every critical merge
   - Owner: Rotating audit owner
   - Action: Rotating audit owner samples merged PRs and compares declared risk, actual behavior surface, test adequacy, rollback evidence, copy-back status, and follow-up fixes.
   - Output: Post-merge audit sample record
   - Evidence used: S008, S017, S019, S022, E006, E009
   - Exit criteria: Audit sample record is complete and findings are ready for weekly calibration.
13. **Run Weekly Calibration** (W13)
   - Trigger: Weekly operating cadence
   - Owner: Team lead or rotating facilitator
   - Action: Team reviews escalations, one rework case, low-risk burden, reviewer load, exceptions, audit findings, and copy-back failures, then records action or no-change decision.
   - Output: Weekly calibration notes
   - Evidence used: S013, S004, S006, S016, S003, E009, E010, E013
   - Exit criteria: Weekly calibration notes list decisions, owners, due dates, and any explicit no-change decisions.
14. **Gate Automation** (W14)
   - Trigger: Monthly revision after manual pilot
   - Owner: Platform owner with team lead
   - Action: Platform owner and team lead review whether manual artifacts justify non-blocking bot reminders and whether any blocking check is still out of scope.
   - Output: Monthly bot and merge-check decision
   - Evidence used: S007, S006, S013, E011
   - Exit criteria: Bot rules are added, revised, deferred, or disabled based on artifact usefulness, low-risk latency, reviewer load, and surveillance controls.
15. **Revise Mechanism** (W15)
   - Trigger: Monthly cadence or immediate stop/revision trigger
   - Owner: Team lead with tech lead and platform owner
   - Action: Team updates labels, template, local critical definitions, sampling, retention, privacy rules, rollback standards, and stop-condition response.
   - Output: Monthly revision decision log
   - Evidence used: S006, S013, S018, E009, E015
   - Exit criteria: Monthly revision decision log records changes, owners, due dates, and stop-condition assessment.

## Roles And Decision Rights
- **PR author**
  - Responsibilities: Summarize behavior changed and reason for label.; Declare relevant agent assistance.; State what generated code was manually inspected or edited and what generated code was not accepted.; Name test evidence and risky path covered.; Provide reversibility or rollback evidence according to risk level.; Copy side-channel decisions back to the PR by the deadline unless the reviewer owns the copy-back.
  - Decision rights: Choose the initial risk label before requesting review.; Request review only after the required risk block is complete.; Update label and evidence after reviewer escalation or request adjudication.; Remain accountable for all submitted and merged code, including generated code.
- **Reviewer**
  - Responsibilities: Use procedural escalation language with proposed label, behavior-risk reason, missing evidence, and merge condition.; Inspect generated-test evidence for risky-path coverage.; Check that side-channel decisions affecting review are copied back.; Avoid treating agent assistance alone as the risk label.
  - Decision rights: Choose review depth based on label and evidence before reading the full diff.; Escalate label at any time before merge when behavior risk, test adequacy, rollback clarity, or rationale is insufficient.; Request split PRs when generated refactor obscures behavior change, subject to tech-lead adjudication if disputed.; Hold merge until escalation is resolved.
- **Code owner**
  - Responsibilities: Maintain service-area risk examples and owner routing.; Review service-boundary behavior and local critical categories.; Confirm rollback or containment expectations for owned high/critical surfaces.; Participate in monthly local critical-risk review.
  - Decision rights: Approve medium-or-higher changes in owned service areas.; Decide owned-area risk disputes when author and reviewer disagree.; Define local critical-risk triggers with tech lead approval.; Approve or reject owner-review exceptions only through the exception path.
- **Tech lead**
  - Responsibilities: Facilitate or sponsor weekly calibration.; Review repeated exceptions and reviewer load concentration.; Ensure critical changes follow local designated owner paths.; Convert audit findings into revisions rather than blame.
  - Decision rights: Adjudicate unresolved label disputes.; Approve high-risk rollback adequacy and owner-unavailable exceptions.; Require split PRs or aggregate risk evidence for related risky changes.; Pause or revise the mechanism when stop conditions are triggered.
- **Platform or developer-experience owner**
  - Responsibilities: Implement conditional template sections by risk level.; Maintain metric definitions and minimum sample suppression.; Support audit sampling workflow.; Keep bot behavior aligned to agreed artifacts and non-surveillance governance.
  - Decision rights: Maintain PR template, dashboard, audit checklist, reminder bot, and retention controls.; Introduce non-blocking bot reminders only after rollout gates are met.; Disable or revise noisy automation.
- **Team lead or engineering manager**
  - Responsibilities: Review team-level adoption, friction, latency, rework, reviewer burden, exceptions, and copy-back rate.; Protect the mechanism from surveillance drift.; Ensure weekly calibration produces decisions or explicit no-change records.
  - Decision rights: Inspect team-level workflow health only.; Block publication or use of individual productivity, speed, agent-use, or rework leaderboards.; Approve monthly revision decisions and stop-condition response.
- **Rotating audit owner**
  - Responsibilities: Audit label accuracy against behavior risk and rollback difficulty.; Check generated-test rubric results.; Record follow-up fixes and missed-risk root causes.; Report findings at team level without ranking individuals.
  - Decision rights: Select weekly audit samples according to the sampling rule.; Classify sampled PR findings for calibration discussion.; Request remediation records for missing evidence, copy-back, or exception follow-up.

## Artifact Specifications
- **PR risk block**
  - Purpose: Make review depth selectable before the reviewer reads the full diff.
  - Owner: Author
  - Required fields: risk_label: low, medium, high, or critical; behavior_change_summary; reason_for_label; test_evidence_note naming the behavior or risky path covered; reversibility_statement; agent_use_note when agent-assisted; generated_code_inspection_note when agent-assisted; manual_edits_made when agent-assisted; generated_code_rejected_or_not_accepted when applicable; medium_block: affected behavior, service boundary or customer-visible path, test type, owner needed, rollback outline; high_block: risky-path evidence, rollback proof or fallback, owner/tech-lead reviewer, observability or post-merge check when relevant, explicit non-goals; critical_block: local critical checklist, designated owner path, containment or rollback plan, required follow-up audit
  - Update cadence: Completed before review request; updated whenever label, evidence, rollback, or scope changes.
- **Reviewer escalation comment**
  - Purpose: Create a procedural, non-personal way to request deeper evidence or a higher label.
  - Owner: Reviewer
  - Required fields: proposed_label; behavior_risk_reason; missing_or_weak_evidence; requested_author_action; merge_condition; final_disposition_or_link_to_adjudication
  - Update cadence: Posted when reviewer believes the PR is under-labeled; resolved before merge.
- **Side-channel copy-back note**
  - Purpose: Preserve Slack or other side-channel decisions in the PR record.
  - Owner: Author by default; reviewer if reviewer initiated escalation
  - Required fields: decision_source; date; participants_or_roles; final_label_if_changed; behavior_risk_reason; test_scope_decision; rollback_decision; required_evidence_or_merge_condition; link_or_reference_to_comment
  - Update cadence: Before merge or within one business day of the side-channel decision, whichever comes first.
- **Local critical-risk register**
  - Purpose: Define repository or service-area triggers for critical changes without inventing generic company-wide thresholds.
  - Owner: Code owner with tech lead approval
  - Required fields: service_or_repository_area; critical_triggers for security, compliance, billing, auth, destructive migration, production incident, and launch-blocking changes where applicable; designated_owner_path; required approvals; rollback_or_containment_standard; post-merge audit requirement; last_reviewed_date
  - Update cadence: Monthly and after incidents, severe missed-risk rework, or ownership changes.
- **Exception log**
  - Purpose: Record approved deviations from owner review, split-review, rollback, or evidence requirements.
  - Owner: Tech lead
  - Required fields: date; pr; risk_label; exception_type; reason; mitigation; approver; expiration_or_follow_up_date; calibration_disposition
  - Update cadence: Updated at exception approval; reviewed weekly.
- **Post-merge audit sample record**
  - Purpose: Check whether labels matched actual behavior risk and whether evidence was adequate.
  - Owner: Rotating audit owner
  - Required fields: sample_period; pr; declared_label; actual_behavior_surface; rollback_difficulty; test_adequacy; generated_test_rubric_result; side_channel_copy_back_status; follow_up_fixes; audit_finding; remediation_owner; remediation_due_date
  - Update cadence: Weekly sample; immediate record for every critical merge.
- **Team metrics view**
  - Purpose: Inspect workflow health without ranking individuals.
  - Owner: Platform or developer-experience owner
  - Required fields: label_presence_rate; reviewer_escalation_rate; review_latency_by_risk_label; missed_risk_rework; reviewer_context_request_count; slack_decision_copy_back_rate; exception_count_by_label; low_risk_latency; reviewer_load_concentration with minimum sample suppression; dashboard_use_notice prohibiting individual ranking
  - Update cadence: Refreshed weekly; metric definitions reviewed monthly.
- **Weekly calibration notes**
  - Purpose: Convert evidence from escalations, audits, exceptions, and metrics into recurring process adjustments.
  - Owner: Team lead or rotating facilitator
  - Required fields: period; label_escalations_reviewed; one_rework_case_reviewed; low_risk_burden_decision; reviewer_load_decision; exceptions_reviewed; copy_back_failures_reviewed; actions_taken; no_change_decisions; owners; due_dates
  - Update cadence: Weekly.

## Metric Definitions
- **Label presence rate**
  - Definition: PRs with a valid risk label recorded before review request divided by all PRs in the period.
  - Target signal: Every PR enters review with an initial risk label.
  - Gaming risk: Authors may add a label mechanically without meaningful evidence.
  - Inspection cadence: Weekly
- **Reviewer escalation rate**
  - Definition: Reviewer-escalated PRs divided by labeled PRs, segmented by starting label and final label at team level.
  - Target signal: Reviewers use the escalation path when behavior risk is under-labeled.
  - Gaming risk: A low escalation rate may mean reviewers avoid conflict rather than labels are accurate.
  - Inspection cadence: Weekly with audit comparison monthly
- **Review latency by risk label**
  - Definition: Elapsed time from review request to approval or merge-ready state, reported by risk label with low-risk p50 and p75 highlighted.
  - Target signal: Low-risk throughput stays light while medium/high/critical reviews receive appropriate depth.
  - Gaming risk: Teams may optimize for speed by approving before evidence is complete.
  - Inspection cadence: Weekly
- **Missed-risk rework**
  - Definition: Post-merge fixes where root cause includes under-labeling, weak evidence, missing rollback/test rationale, or lost side-channel context.
  - Target signal: Fewer or more inspectable follow-up fixes tied to review ambiguity.
  - Gaming risk: Teams may avoid classifying follow-up fixes as missed-risk rework.
  - Inspection cadence: Weekly case review; monthly trend
- **Reviewer context-request count**
  - Definition: Count of reviewer requests before substantive review for rationale, behavior explanation, test adequacy, rollback, service-boundary impact, or generated-code inspection.
  - Target signal: Authors provide enough evidence before review starts.
  - Gaming risk: Reviewers may stop asking for context to improve the metric.
  - Inspection cadence: Weekly
- **Slack decision copy-back rate**
  - Definition: Side-channel decisions copied into the PR divided by side-channel decisions discovered during review or audit.
  - Target signal: Review decisions remain inspectable in the PR record.
  - Gaming risk: Teams may avoid mentioning side-channel decisions or fail to discover them during audit.
  - Inspection cadence: Weekly
- **Exception count and recurrence**
  - Definition: Logged exceptions per period by risk label, exception type, approver, mitigation, and recurrence pattern.
  - Target signal: Deviations are visible, mitigated, and revised when repeated.
  - Gaming risk: Teams may avoid logging exceptions to keep counts low.
  - Inspection cadence: Weekly; repeated patterns reviewed monthly
- **Low-risk burden guardrail**
  - Definition: Low-risk p50 and p75 review latency plus low-risk context-request count before and after rollout.
  - Target signal: The lightweight path remains lightweight without hiding risky work.
  - Gaming risk: Low-risk labels may be overused to preserve speed.
  - Inspection cadence: Weekly
- **Reviewer load concentration**
  - Definition: Team-level distribution of high-risk PR count, total PR count, and context-request load by reviewer with minimum sample suppression and no ranking publication.
  - Target signal: High-risk review work is balanced or capacity issues are surfaced.
  - Gaming risk: The metric can become an individual performance signal if exposed carelessly.
  - Inspection cadence: Weekly for balancing; monthly governance check
- **Sampled label accuracy**
  - Definition: Sampled PRs where audit agrees that declared label and evidence matched actual behavior surface and rollback difficulty divided by sampled PRs.
  - Target signal: Labels reflect behavior risk rather than weak proxies.
  - Gaming risk: Teams may overfit to audited categories or dispute audit classifications.
  - Inspection cadence: Weekly sample; monthly trend
- **Agent-context completeness**
  - Definition: Share of agent-assisted PRs with agent-use note, generated-code inspection note, manual edits made, and rejected generated code noted when applicable.
  - Target signal: Agent assistance is visible as review context without becoming the risk label itself.
  - Gaming risk: Authors may under-disclose agent use if disclosure increases stigma.
  - Inspection cadence: Weekly during pilot; monthly after stabilization
- **Rollback evidence completeness**
  - Definition: Share of medium/high/critical PRs with required rollback outline, proof, fallback, containment, or local critical rollback standard satisfied.
  - Target signal: Higher-risk PRs have credible rollback or containment before merge.
  - Gaming risk: Rollback notes may be vague unless reviewers inspect feasibility.
  - Inspection cadence: Weekly for high/critical; monthly for medium trend

## Anti-Gaming Controls
- **Authors under-label risky behavior as low risk to avoid owner review or delay.**
  - Control: Reviewer escalation pauses merge until the author updates the PR risk block or a code owner/tech lead records adjudication.
  - Owner: Reviewer for escalation; tech lead for disputed cases
  - Inspection method: Weekly calibration samples escalated PRs and checks that final label, reason, missing evidence, and disposition were recorded before merge.
- **Weak proxies replace behavior-based risk assessment.**
  - Control: Reject file count, passing tests, author confidence, and agent/non-agent status as sufficient risk evidence.
  - Owner: Audit owner
  - Inspection method: Post-merge audit compares declared label against affected behavior, rollback difficulty, service boundary impact, and actual follow-up work.
- **Generated test evidence looks complete but misses customer-visible failure modes.**
  - Control: Generated tests count only when they name and prove the risky behavior path, not just helper calls, snapshots, or implementation structure.
  - Owner: Reviewer; audit owner for sampled PRs
  - Inspection method: Reviewer and audit checklist verify failure mode, behavior affected, test type, assertion, and why mocks are sufficient.
- **Important review rationale is lost outside the PR record.**
  - Control: Side-channel decisions that change label, rollback, test scope, architecture rationale, or merge conditions must be copied back into the PR before merge or within one business day, whichever comes first.
  - Owner: Author by default; reviewer if they initiated escalation
  - Inspection method: Weekly copy-back audit compares known Slack/side-channel decisions against PR comments and risk blocks.
- **Authors split one high-risk change into several low-risk PRs.**
  - Control: Related PRs touching the same risky path in a short rollout window must declare the parent behavior change and aggregate risk.
  - Owner: Reviewer; tech lead for required split or aggregation decisions
  - Inspection method: Audit checks linked PRs, branch names, issue links, and reviewer notes for split risk that was labeled low in each PR.
- **Large generated changes hide the risky path and increase review ambiguity.**
  - Control: Generated refactors that obscure behavior change can be required to split from the behavior change before review continues.
  - Owner: Reviewer; tech lead for unresolved disputes
  - Inspection method: Escalation comments and exception log are reviewed weekly for bundled refactor patterns.
- **Exception logging becomes a rubber stamp for bypassing owner review.**
  - Control: Exceptions require mitigation, approver, expiration or follow-up date, and weekly calibration disposition.
  - Owner: Tech lead
  - Inspection method: Exception log review flags repeated owner-unavailable, rollback-missing, or generated-refactor exceptions.
- **The mechanism drifts into surveillance or individual stack ranking.**
  - Control: Metrics are published only as team-level workflow health signals with suppression of individual author, reviewer, agent-use, speed, and rework leaderboards.
  - Owner: Team lead or engineering manager
  - Inspection method: Monthly governance review checks dashboard fields, meeting notes, and any downstream use in performance or productivity discussions.
- **Low-risk work accumulates ceremony without quality benefit.**
  - Control: Low-risk burden guardrail: low-risk PRs use only the common short block unless escalated.
  - Owner: Platform owner and team lead
  - Inspection method: Weekly calibration reviews low-risk p75 latency, context-request count, and author friction notes.
- **Premature automation trains checklist compliance and blocks low-risk throughput.**
  - Control: Bot reminders start non-blocking and become eligible only after manual artifacts prove useful and low-risk latency remains stable.
  - Owner: Platform or developer-experience owner
  - Inspection method: Monthly rollout gate checks label use, reviewer adoption, low-risk latency, reviewer load, and surveillance stop conditions.

## Rollout Plan
1. **Phase 1: Manual Template And Escalation** (Weeks 1-2)
   - Actions: Install manual conditional PR risk block in the template.; Define low, medium, high, and critical labels using existing draft language.; Train authors and reviewers on behavior-based labels and non-personal escalation comments.; Keep low-risk PRs non-blocking and short.; Start weekly calibration with escalation review, one rework case, low-risk burden, reviewer load, exceptions, and copy-back failures.
   - Exit criteria: At least one weekly calibration completed; reviewers can use labels to choose review depth; low-risk path remains short; no surveillance or individual-ranking use appears.
2. **Phase 2: Audit And Local Risk Definition** (Weeks 3-4)
   - Actions: Start exception log with mitigation, approver, expiration, and calibration disposition.; Start post-merge audit sampling: all critical merges, a fixed share of high-risk merges, at least one medium service-boundary change, and a small random sample of low-labeled risky-surface PRs.; Add side-channel copy-back note format.; Begin tracking team-level metrics with minimum sample suppression.; Draft local critical-risk registers for active repositories or service areas.
   - Exit criteria: Audit records produce actionable label or evidence findings; exception log is reviewed weekly; side-channel copy-back failures are visible; local critical-risk gaps are assigned owners.
3. **Phase 3: First Revision Gate** (End of pilot month)
   - Actions: Run monthly revision of labels, template wording, generated-test rubric, rollback evidence standards, critical-risk registers, sampling, retention, and privacy rules.; Decide whether missing-field patterns are stable enough for non-blocking bot reminders.; Confirm low-risk latency is stable and reviewer load is manageable.; Confirm metrics have not been used for individual ranking or productivity review.
   - Exit criteria: Team agrees labels and artifacts are useful; low-risk p75 latency has not risen without quality benefit; reviewer escalations are used; dashboard remains team-level.
4. **Phase 4: Non-Blocking Automation** (Month 2)
   - Actions: Add non-blocking bot comments for missing risk label, missing agent-use note when applicable, missing high-risk risky-path evidence, missing rollback evidence on high/critical PRs, and missing side-channel copy-back references.; Keep bot reminders advisory for low-risk PRs.; Review bot noise weekly and adjust prompts or disable rules that do not improve evidence quality.
   - Exit criteria: Bot comments reduce forgotten fields without increasing low-risk latency or alert fatigue; weekly calibration still focuses on behavior risk, not checklist completion.
5. **Phase 5: Optional Limited Merge Checks** (After at least one stable monthly revision cycle)
   - Actions: Consider narrow merge checks only for fields the team has validated as essential, such as missing risk label before review or missing critical-risk owner path.; Do not add blocking checks for low-risk evidence during early operation.; Require one full monthly revision cycle without stop conditions before any blocking check is enabled.; Document rollback criteria for any check.
   - Exit criteria: Blocking checks are approved only if artifacts are useful, low-risk latency is stable, reviewer load is manageable, label accuracy is healthy, and surveillance controls remain intact.

## Inspection Plan
Weekly calibration is the primary inspection loop. The facilitator reviews all label escalations, one missed-risk or rework case, low-risk p75 latency and context requests, reviewer load concentration, exception log entries, and Slack copy-back failures. The audit owner samples all critical merges, a fixed share of high-risk merges, at least one medium service-boundary change, and a small random sample of low-labeled PRs touching risky keywords or surfaces. Monthly revision reviews metric definitions, local critical-risk triggers, retention and privacy controls, bot reminder eligibility, sampling design, repeated exceptions, and stop conditions. Inspection is team-level and process-focused; raw notes are not used for individual ranking.

## Revision Plan
Weekly calibration may make small wording, example, routing, or evidence-prompt changes when inspection finds ambiguity or burden. Monthly revision is the formal control point for label taxonomy, local critical-risk definitions, bot eligibility, sampling design, exception thresholds, retention/privacy rules, and rollback evidence standards. Immediate revision is triggered by severe missed-risk rework, repeated exceptions, ignored labels, reviewer overload, surveillance pressure, or low-risk latency harm without quality benefit. Blocking merge checks remain out of scope until at least one full monthly revision cycle shows stable low-risk latency, useful artifacts, manageable reviewer load, and no surveillance misuse.

## Revision Rules
- **Trigger:** Low-risk p75 review latency rises for two consecutive inspection periods without a corresponding drop in missed-risk rework or context requests.
  - Review owner: Team lead with platform owner
  - Action: Shorten low-risk fields, remove newly added low-risk prompts, or pause low-risk automation.
  - Record to update: PR risk block and bot rules
- **Trigger:** Sampled label accuracy declines, repeated under-labeling appears, or reviewers report that labels are ignored.
  - Review owner: Tech lead
  - Action: Add examples, clarify label wording, or strengthen reviewer escalation norms.
  - Record to update: Risk label guide and weekly calibration notes
- **Trigger:** Incident, severe missed-risk rework, launch-blocking dispute, compliance/security concern, or monthly register review.
  - Review owner: Code owner with tech lead approval
  - Action: Update local critical triggers and owner paths.
  - Record to update: Local critical-risk register
- **Trigger:** Generated refactor obscures behavior change or related low-risk PRs collectively touch a risky path.
  - Review owner: Tech lead
  - Action: Require split PRs or aggregate risk declaration for related PRs.
  - Record to update: PR risk block, escalation comment, and exception log if waived
- **Trigger:** Audits find generated tests proving helpers, snapshots, or structure instead of risky behavior.
  - Review owner: Platform owner with reviewer representatives
  - Action: Revise generated-test rubric and evidence prompts.
  - Record to update: PR risk block and audit checklist
- **Trigger:** Manual pilot shows high usefulness of labels/artifacts, stable low-risk latency, manageable reviewer load, and repeated missing fields that reminders can catch.
  - Review owner: Platform owner
  - Action: Add or adjust non-blocking bot reminders.
  - Record to update: Bot rules and team metrics view
- **Trigger:** Automation creates alert fatigue, blocks low-risk work, or appears before the team has accepted the artifacts as useful.
  - Review owner: Team lead
  - Action: Keep merge checks disabled or roll them back.
  - Record to update: Bot rules and monthly revision decision log
- **Trigger:** High-risk review or context-request load concentrates on a small set of reviewers across two weekly inspections.
  - Review owner: Tech lead
  - Action: Reroute owner review, add backup owners, or schedule capacity review.
  - Record to update: Owner routing table and weekly calibration notes
- **Trigger:** Same exception type recurs in two inspection periods or an exception expires without follow-up.
  - Review owner: Tech lead
  - Action: Escalate repeated exceptions into a process change or ownership decision.
  - Record to update: Exception log and monthly revision decision log
- **Trigger:** Metrics are used or requested for individual productivity, agent-use, speed, promotion, performance review, or stack-ranking discussions.
  - Review owner: Engineering manager or team lead
  - Action: Suppress metrics, restrict raw notes, or pause reporting until governance is restored.
  - Record to update: Team metrics view and privacy/retention rules
- **Trigger:** High or critical PRs merge with vague rollback notes, or post-merge audit finds rollback was not executable.
  - Review owner: Code owner with tech lead
  - Action: Revise rollback evidence standards by risk level.
  - Record to update: Risk label guide and PR risk block
- **Trigger:** Developers report surveillance pressure, labels are consistently ignored, reviewer overload persists, or low-risk burden rises without quality benefit.
  - Review owner: Team lead with stakeholder review
  - Action: Pause or redesign the mechanism.
  - Record to update: Monthly revision decision log
