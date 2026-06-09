# Gate 3: Blueprint and Handoff

## What to check

- Is the blueprint actionable?
- Are inspection and revision paths clear?
- Are claim sources and risks visible?

## Phase outputs

# Blueprint

## Anti Gaming Controls
- **Item**: {"control": "Collapse repeated notes from the same account into one breadth unit and show clustered-account ratio beside total note count.", "inspection_method": "Monthly sample of theme registers checks account identity grouping, duplicate notes, and themes where total notes materially exceed independent-account count.", "owner": "Product operations or PM triage owner", "risk": "Submitters can inflate demand by splitting one account's issue across tickets, channels, or contacts."}
- **Item**: {"control": "Record revenue pressure, renewal timing, and strategic account pressure in fields separate from evidence quality and job clarity.", "inspection_method": "Monthly review of high-pressure themes verifies that disposition rationale distinguishes user workflow evidence from commercial pressure.", "owner": "PM triage owner with sales and CS leads", "risk": "Revenue pressure can silently override stronger validated workflow evidence."}
- **Item**: {"control": "Require leadership-visible exception records when weak evidence is overridden for strategic reasons.", "inspection_method": "Pre-roadmap audit reviews every exception for rationale, owner, expiration date, current-user evidence status, and expected learning.", "owner": "Leadership reviewer", "risk": "The strategic-exception lane can become a back door for lobbying."}
- **Item**: {"control": "Give source-quality credit to sales, CS, and win/loss notes only when they include a direct workflow quote, observed behavior, or source-linked summary.", "inspection_method": "Monthly 10 percent sample of sales- and CS-submitted records checks quote or workflow validity.", "owner": "Product operations", "risk": "Buyer claims can be relabeled as user evidence with vague job language."}
- **Item**: {"control": "Lock scoring fields after triage; submitters may add new evidence but cannot edit score components directly.", "inspection_method": "System-of-record audit compares submitter edits after triage against score changes and owner approvals.", "owner": "PM triage owner", "risk": "Submitters may optimize fields to raise scores instead of improving evidence."}
- **Item**: {"control": "Reopen deferred, rejected, or learn-more themes only when the recorded revisit trigger is met or leadership approves an exception review.", "inspection_method": "Monthly decision-log hygiene review checks reopened decisions for linked new evidence and named validator.", "owner": "PM triage owner", "risk": "Themes can be relitigated through meetings without new evidence."}
- **Item**: {"control": "Sample completed intake records for quality, not only completeness.", "inspection_method": "Monthly sample checks source-link validity, segment accuracy, job specificity, consent or visibility note, and whether follow-up explains the actual decision.", "owner": "Product operations or research partner", "risk": "Completeness metrics can be gamed with generic field filling."}
- **Item**: {"control": "Maintain explicit segment eligibility and strategy-fit definitions before applying segment weighting.", "inspection_method": "Quarterly calibration compares accepted, deferred, and exception themes for inconsistent segment labels or vague strategy-fit claims.", "owner": "Product lead", "risk": "Teams can label accounts as strategic or target-segment to raise theme priority."}

## Artifact Specs
- **Item**: {"artifact": "Feedback intake record", "owner": "Submitter creates; PM triage owner maintains required-field quality", "purpose": "Capture every material feedback item within two business days while keeping frontline burden low.", "required_fields": ["intake_id", "submission_date", "submitter", "source_channel", "account_identifier_or_anonymized_group", "customer_segment", "customer_job_to_be_done_or_job_guess", "verbatim_evidence_or_permitted_summary", "business_impact", "urgency", "frequency_signal", "confidence_level", "consent_or_visibility_note", "source_link_where_permitted", "revenue_pressure_flag", "materiality_lane"], "update_cadence": "Created within two business days of trigger; weak evidence accepted but labeled; non-material observations batched monthly."}
- **Item**: {"artifact": "Theme register", "owner": "PM triage owner", "purpose": "Group related feedback into durable themes and separate breadth from raw volume.", "required_fields": ["theme_id", "theme_name", "problem_statement", "linked_intake_ids", "independent_account_count", "total_note_count", "clustered_account_ratio", "channel_mix", "affected_segments", "source_quality_score", "job_clarity_score", "frequency_score", "segment_fit_score", "strategy_fit_score", "urgency_rating", "revenue_pressure_rating", "solution_complexity_note", "current_disposition", "theme_owner", "next_review_date", "duplicate_account_notes"], "update_cadence": "Updated during weekly triage and audited monthly."}
- **Item**: {"artifact": "Decision log", "owner": "Accountable PM", "purpose": "Make product judgment inspectable and prevent relitigation after meetings.", "required_fields": ["decision_id", "theme_id", "decision_date", "disposition", "accountable_pm", "evidence_summary", "score_components", "judgment_rationale", "known_trade_offs", "independent_account_count", "clustered_account_ratio", "leadership_exception_flag", "exception_owner_if_any", "follow_up_text", "revisit_trigger", "new_evidence_validator", "expiration_or_archive_date", "links_to_permitted_sources"], "update_cadence": "Required before any disposition is considered final; hygiene checked monthly."}
- **Item**: {"artifact": "Strategic exception docket", "owner": "Leadership reviewer with PM triage owner", "purpose": "Expose cases where deal value, renewal timing, or named-account pressure may override weaker evidence.", "required_fields": ["exception_id", "theme_id", "commercial_pressure_summary", "current_user_evidence_status", "reason_normal_evidence_lane_is_insufficient", "leadership_decision", "accountable_owner", "expected_learning", "expiration_date", "audit_outcome", "revisit_or_close_condition"], "update_cadence": "Created when an exception is requested; reviewed before roadmap planning and at least quarterly."}
- **Item**: {"artifact": "Weekly triage agenda", "owner": "PM triage owner", "purpose": "Timebox recurring review and prevent meetings from becoming open-ended lobbying sessions.", "required_fields": ["new_material_intake_count", "below_threshold_batch_count", "themes_needing_disposition", "themes_needing_dedupe", "exceptions_requested", "decisions_missing_follow_up", "stale_themes_due_for_review", "capacity_limit_for_session"], "update_cadence": "Prepared before weekly triage."}
- **Item**: {"artifact": "Submitter follow-up message", "owner": "Theme owner or PM triage owner", "purpose": "Close the loop with support, sales, CS, research, or interview submitters without requiring them to attend every review.", "required_fields": ["recipient", "theme_or_intake_id", "status", "rationale_summary", "evidence_used", "evidence_needed_next", "revisit_trigger", "visibility_safe_summary", "owner", "send_date"], "update_cadence": "Sent within two business days after disposition."}
- **Item**: {"artifact": "Mechanism health dashboard", "owner": "Product operations or PM triage owner", "purpose": "Inspect adoption, evidence quality, gaming risk, and decision durability.", "required_fields": ["intake_completeness_rate", "clear_job_rate", "source_link_coverage", "segment_coverage", "independent_accounts_per_theme", "clustered_account_ratio", "rationale_gap_rate", "follow_up_latency", "unsupported_sales_note_rate", "exception_rate", "reopened_without_trigger_rate", "submitter_participation", "triage_timebox_overrun_rate"], "update_cadence": "Updated weekly where automated; reviewed monthly for hygiene and quarterly for calibration."}

## Artifacts
- Feedback intake record
- Theme register
- Decision log
- Strategic exception docket
- Weekly triage agenda
- Submitter follow-up message
- Mechanism health dashboard
- Evidence score rubric
- Quarterly calibration notes

## Chosen Mechanism
Evidence Ledger with Weekly Product Triage. The mechanism uses a lightweight intake record, weekly PM-led evidence triage, account-level deduplication, a theme register, an inspectable decision log, submitter follow-up, and leadership-visible exception handling. Scores inform product judgment but never automatically decide roadmap priority.

## Claims
- **C001**: {"claim": "The evidence score should separate source quality, segment fit, job clarity, frequency, and strategy fit, and should inform rather than replace product judgment.", "claim_id": "C001", "source_ids": ["S004", "S006", "S011", "S013"]}
- **C002**: {"claim": "Admin activation clarity is supported by multiple independent signals describing setup confidence, sequencing, defaults, and completion-state confusion.", "claim_id": "C002", "source_ids": ["S001", "S003", "S009", "S016", "S019", "S021"]}
- **C003**: {"claim": "Audit export reflects a real compliance workflow, but raw ticket volume overstates breadth when several notes cluster around one renewal account.", "claim_id": "C003", "source_ids": ["S002", "S009", "S010", "S011", "S013", "S017"]}
- **C004**: {"claim": "Advanced role inheritance should use a strategic-exception lane because current-user evidence is weak and advanced controls may worsen onboarding confusion.", "claim_id": "C004", "source_ids": ["S009", "S012", "S014", "S020", "S021"]}
- **C005**: {"claim": "Weak evidence should be accepted and labeled instead of blocked at submission time so frontline teams can keep the intake lightweight.", "claim_id": "C005", "source_ids": ["S003", "S005", "S018"]}
- **C006**: {"claim": "Durable decision logs with disposition, rationale, owner, and revisit trigger are needed because informal decisions have been relitigated when rationale was hard to find.", "claim_id": "C006", "source_ids": ["S007", "S008", "S010", "S013"]}
- **C007**: {"claim": "Submitter follow-up is part of the mechanism because examples show support, sales, and CS need status, rationale, and evidence needed next.", "claim_id": "C007", "source_ids": ["S015", "S007", "S008"]}
- **C008**: {"claim": "Weekly triage should deduplicate account clusters, separate urgency from evidence quality, and record decisions rather than choosing by the loudest request.", "claim_id": "C008", "source_ids": ["S008", "S009", "S013", "S014"]}
- **C009**: {"claim": "Sales, renewal, and win/loss notes are useful supporting evidence but should not drive roadmap decisions alone without direct workflow evidence.", "claim_id": "C009", "source_ids": ["S011", "S012", "S021"]}
- **C010**: {"claim": "Mechanism health can be inspected through completeness, clear-job coverage, source-link coverage, rationale gaps, sales notes without user quotes, and decisions revisited after new evidence.", "claim_id": "C010", "source_ids": ["S018"]}

## Inspection Plan
Run weekly triage for new material intake, deduplication, scoring, disposition, and overdue follow-up. Run monthly hygiene review for decision-log completeness, source quality, duplicate-account collapse, follow-up latency, and gaming indicators. Run quarterly calibration on score weights, segment definitions, strategy-fit application, exception rate, and score-versus-judgment divergence. Before roadmap planning, audit every strategic exception and every high-pressure theme where revenue pressure conflicts with evidence quality.

## Metric Definitions
- **Item**: {"definition": "Complete material intake records divided by all material intake records created in the period. A complete record has channel, segment, job or job guess, evidence summary, business impact, confidence, visibility note, and revenue-pressure flag.", "gaming_risk": "Teams can fill fields with generic text to raise completeness.", "inspection_cadence": "Weekly dashboard; monthly quality sample.", "metric": "intake_completeness_rate", "target_signal": "Adoption and minimum evidence capture without excessive form burden."}
- **Item**: {"definition": "Material intake records with a specific customer workflow or job hypothesis divided by all material intake records.", "gaming_risk": "Submitters can write formulaic job statements that do not reflect real evidence.", "inspection_cadence": "Weekly dashboard; monthly sample by PM and research.", "metric": "clear_job_rate", "target_signal": "Evidence is framed as user workflow, not just solution requests."}
- **Item**: {"definition": "Records with a permitted source link divided by records where linking is allowed under visibility rules.", "gaming_risk": "Invalid links or inaccessible sources can be added to satisfy the field.", "inspection_cadence": "Monthly source-link validity sample.", "metric": "source_link_coverage", "target_signal": "Evidence trail durability."}
- **Item**: {"definition": "Records with a customer segment or approved anonymized segment label divided by all material intake records.", "gaming_risk": "Submitters may select favorable segment labels if segment weighting matters.", "inspection_cadence": "Monthly sample; quarterly segment calibration.", "metric": "segment_coverage", "target_signal": "Ability to inspect segment fit and avoid vague demand claims."}
- **Item**: {"definition": "Unique accounts or anonymized account groups linked to a theme after duplicate collapse.", "gaming_risk": "Multiple contacts from one account can be counted as independent accounts without identity resolution.", "inspection_cadence": "Weekly during triage; monthly duplicate audit.", "metric": "independent_account_breadth", "target_signal": "Breadth of evidence independent of raw ticket volume."}
- **Item**: {"definition": "Repeated notes from already-counted accounts divided by total notes linked to a theme.", "gaming_risk": "Under-grouping accounts hides clustering; over-grouping can suppress real breadth.", "inspection_cadence": "Weekly for active themes; monthly audit for high-volume themes.", "metric": "clustered_account_ratio", "target_signal": "Visibility into loud-account concentration."}
- **Item**: {"definition": "Decisions missing rationale, trade-off note, owner, follow-up text, or revisit trigger divided by all decisions logged in the period.", "gaming_risk": "Generic rationale can satisfy the field without explaining judgment.", "inspection_cadence": "Monthly hygiene review.", "metric": "rationale_gap_rate", "target_signal": "Decision durability and inspectability."}
- **Item**: {"definition": "Business days from disposition timestamp to submitter follow-up sent timestamp.", "gaming_risk": "Shallow status updates can be sent quickly without useful rationale.", "inspection_cadence": "Weekly overdue queue; monthly quality sample.", "metric": "follow_up_latency", "target_signal": "Submitter closure and reduced informal lobbying."}
- **Item**: {"definition": "Sales-submitted records without a direct user quote, observed workflow, or source-linked workflow summary divided by all sales-submitted records.", "gaming_risk": "Vague buyer language can be rewritten as user workflow evidence.", "inspection_cadence": "Monthly sales-note audit.", "metric": "unsupported_sales_note_rate", "target_signal": "Separation of commercial pressure from product evidence."}
- **Item**: {"definition": "Reopened decisions with logged new evidence matching the revisit trigger divided by all reopened decisions.", "gaming_risk": "Reopen triggers may be written too broadly or validated loosely.", "inspection_cadence": "Monthly decision-log hygiene; quarterly calibration.", "metric": "revisit_validity_rate", "target_signal": "Themes are revisited because evidence changed, not because lobbying resumed."}
- **Item**: {"definition": "Strategic exceptions opened in the period divided by total material theme decisions.", "gaming_risk": "Exception lane can normalize commercial overrides if used frequently.", "inspection_cadence": "Monthly aging review; pre-roadmap audit.", "metric": "exception_rate", "target_signal": "Visibility into how often judgment overrides normal evidence lanes."}
- **Item**: {"definition": "Submitters with at least one accepted or below-threshold intake record in the period, by function, plus drop-off from prior period.", "gaming_risk": "Participation can be inflated by low-quality submissions.", "inspection_cadence": "Monthly adoption review.", "metric": "submitter_participation", "target_signal": "Adoption burden and whether teams are still using the mechanism."}

## Operating Cadence
Material feedback intake is continuous. Normal material items are triaged weekly. Below-threshold observations are batched monthly. Decision-log hygiene and gaming checks run monthly. Score calibration, segment definitions, and adoption burden are reviewed quarterly. Strategic exceptions are audited before roadmap planning and at least quarterly.

## Owners
- Accountable product lead
- PM triage owner
- Product operations or designated mechanism steward
- Support lead
- Sales lead
- Customer success lead
- Design or research partner
- Engineering lead
- Leadership exception reviewer
- Feedback submitters

## Purpose
Convert scattered support, sales, customer success, interview, win/loss, and customer-call feedback into recurring, durable, inspectable product decisions while preserving PM judgment. Source IDs in claims refer to user-provided evidence folder materials, not public citations.

## Revision Plan
Treat the first cycle as a calibration pilot, not a finished operating model. After the pilot, revise materiality thresholds, required fields, scoring weights, exception criteria, privacy rules, and cadence using observed adoption burden, missing evidence, relitigation, and gaming signals. Keep the mechanism lightweight until the team has stable fields and enough examples to justify automation.

## Revision Rules
- **Item**: {"action": "Narrow the formal intake threshold and route vague comments to monthly observation review.", "record_to_update": "Materiality policy and intake form", "review_owner": "PM triage owner", "trigger": "More than an agreed share of weekly triage time is spent on vague notes without customer workflow, decision implication, support burden, revenue risk, or roadmap relevance."}
- **Item**: {"action": "Reduce required submitter fields and move synthesis fields to product-owned completion.", "record_to_update": "Feedback intake record", "review_owner": "Product operations", "trigger": "Submitter participation drops, completion quality declines, or frontline teams report that the form exceeds the intended lightweight burden."}
- **Item**: {"action": "Tighten duplicate-account rules and inspect identity grouping for high-volume themes.", "record_to_update": "Theme register and dedupe policy", "review_owner": "Product operations", "trigger": "Clustered-account ratio is high or raw volume repeatedly conflicts with independent-account breadth."}
- **Item**: {"action": "Revise source-quality rules and sales-note coaching.", "record_to_update": "Evidence score rubric and sales intake guidance", "review_owner": "PM triage owner with sales lead", "trigger": "Unsupported-sales-note rate remains high or buyer claims are repeatedly submitted as direct user evidence."}
- **Item**: {"action": "Calibrate segment and strategy-fit weights using real accepted, deferred, rejected, and exception examples.", "record_to_update": "Evidence score rubric and strategy filter", "review_owner": "Product lead", "trigger": "Quarterly review finds inconsistent strategy-fit rationale, favorable segment labeling, or frequent score-judgment divergence."}
- **Item**: {"action": "Escalate exception review frequency and require stricter expiration conditions.", "record_to_update": "Strategic exception docket", "review_owner": "Leadership exception reviewer", "trigger": "Exception rate rises, exceptions age without learning, or weak-evidence overrides recur before roadmap planning."}
- **Item**: {"action": "Require stronger rationale templates and owner review before disposition is final.", "record_to_update": "Decision log", "review_owner": "PM triage owner", "trigger": "Rationale gap rate remains high or logged rationales are generic during monthly hygiene review."}
- **Item**: {"action": "Tighten reopen governance by naming measurable revisit conditions and a validator role.", "record_to_update": "Decision log and revisit policy", "review_owner": "PM triage owner", "trigger": "Decisions are reopened without logged new evidence or revisit triggers are too subjective to validate."}
- **Item**: {"action": "Add automation only for stable fields with demonstrated quality.", "record_to_update": "System-of-record workflow and dashboard", "review_owner": "Product operations", "trigger": "Pilot shows consistent field usage, acceptable source-link validity, and recurring manual reconciliation work."}
- **Item**: {"action": "Pause expansion and redesign cadence or staffing.", "record_to_update": "Rollout plan and operating cadence", "review_owner": "Product lead", "trigger": "Weekly triage exceeds the agreed timebox, follow-up latency stays overdue, or the ledger becomes stale due to insufficient product capacity."}

## Risks
- The mechanism adds recurring operating load; without protected PM capacity, the ledger and follow-up queue will decay.
- Judgment remains partly subjective by design; the mechanism makes trade-offs inspectable but cannot remove disagreement about strategy fit, segment importance, or revenue trade-offs.
- Privacy and visibility rules must be settled before launch so account names, source links, and verbatim quotes are handled consistently.
- A disconnected system of record can turn the mechanism into manual reconciliation work.
- Leadership can still normalize strategic overrides unless exception audits have consequences.
- If the score is treated as the decision, the mechanism will create false precision and weaken accountable PM judgment.
- If the intake trigger stays too broad, frontline teams may over-submit weak notes or stop complying.

## Roles
- **Item**: {"decision_rights": ["Create material intake records within two business days.", "Mark confidence and visibility constraints.", "Add new evidence after triage."], "responsibilities": ["Capture source channel, account or anonymized group, segment, evidence summary, job guess, confidence, and visibility note.", "Distinguish direct user evidence, buyer claim, renewal pressure, support burden, and inference.", "Avoid lobbying outside the mechanism when a logged revisit trigger is required."], "role": "Feedback submitter"}
- **Item**: {"decision_rights": ["Facilitate weekly triage.", "Assign disposition for normal themes.", "Accept weak evidence as labeled rather than blocking submission.", "Determine whether an item links to an existing theme or creates a new theme."], "responsibilities": ["Deduplicate by independent account.", "Score evidence dimensions.", "Maintain theme register and decision log.", "Send or delegate submitter follow-up within two business days.", "Escalate strategic exceptions when revenue pressure conflicts with evidence quality."], "role": "PM triage owner"}
- **Item**: {"decision_rights": ["Set strategy-fit definitions and approve quarterly scoring calibration.", "Resolve normal score-versus-judgment divergence when the PM triage owner requests review."], "responsibilities": ["Protect weekly mechanism capacity.", "Ensure the score informs but does not replace product judgment.", "Review trade-offs and adoption burden after pilot and quarterly."], "role": "Accountable product lead"}
- **Item**: {"decision_rights": ["Validate job clarity and workflow conflict assessments.", "Recommend discovery, usability research, or rejection of solution framing before commitment."], "responsibilities": ["Inspect whether feedback describes a real job to be done.", "Identify conflicts such as advanced configuration worsening activation clarity.", "Define evidence needed for discovery lanes."], "role": "Design or research partner"}
- **Item**: {"decision_rights": ["Add feasibility, complexity, dependency, and discovery-spike sizing notes.", "Flag implementation constraints that affect decision lane."], "responsibilities": ["Advise on solution complexity without owning product priority.", "Surface sequencing risks before roadmap commitment."], "role": "Engineering lead"}
- **Item**: {"decision_rights": ["Escalate support burden and ticket-cluster evidence.", "Confirm whether support signals represent repeated accounts or independent accounts."], "responsibilities": ["Provide representative ticket summaries and duplicate-account context.", "Help validate support-burden impact and follow-up quality for support submitters."], "role": "Support lead"}
- **Item**: {"decision_rights": ["Escalate renewal, expansion, or prospect pressure as commercial context.", "Request strategic-exception review when commercial pressure conflicts with evidence quality."], "responsibilities": ["Separate buyer claims from direct user workflow evidence.", "Provide quotes or source-linked summaries where permitted.", "Avoid treating estimated deal value as evidence breadth."], "role": "Sales lead"}
- **Item**: {"decision_rights": ["Escalate account health and adoption friction.", "Validate whether a request reflects recurring customer workflow or one-off account management pressure."], "responsibilities": ["Separate account health, support burden, and product opportunity.", "Capture workflow evidence from business reviews or customer calls with visibility notes."], "role": "Customer success lead"}
- **Item**: {"decision_rights": ["Approve or reject strategic exceptions that override weak evidence.", "Expire or continue exception records during audits."], "responsibilities": ["Review exception rationale, current-user evidence status, owner, expected learning, and expiration date.", "Keep exception volume visible before roadmap planning."], "role": "Leadership exception reviewer"}
- **Item**: {"decision_rights": ["Define dashboard calculations and run hygiene checks.", "Recommend field, cadence, and scoring changes based on metrics."], "responsibilities": ["Maintain dashboard quality.", "Sample records for gaming and source validity.", "Prepare monthly and quarterly inspection packets."], "role": "Product operations or mechanism steward"}

## Rollout Plan
- **Item**: {"actions": ["Choose the system of record for intake, theme register, decision log, follow-up queue, and dashboard.", "Define privacy and visibility rules for account names, verbatim quotes, source links, and submitter-facing summaries.", "Set the initial materiality threshold and triage timebox.", "Name the PM triage owner, leadership exception reviewer, and artifact owners.", "Baseline current completeness, clear-job coverage, source-link coverage, rationale gaps, relitigation examples, and follow-up latency using existing records."], "duration": "1 week", "exit_criteria": "Owners, visibility rules, fields, timebox, and baseline measures are agreed before intake opens.", "phase": "Phase 0: Setup"}
- **Item**: {"actions": ["Pilot with product, support, sales, customer success, design or research, and engineering for one feedback cycle.", "Use the shortest viable submitter form; product owns dedupe, scoring, theme linking, disposition, and follow-up.", "Run weekly triage and monthly hygiene review.", "Track adoption friction and time spent, not only evidence quality."], "duration": "One feedback cycle, recommended 4 weeks unless the team already uses a different cycle length", "exit_criteria": "At least one full cycle of material intake, triage, decision logging, follow-up, and hygiene review is completed without exceeding the agreed timebox.", "phase": "Phase 1: Pilot"}
- **Item**: {"actions": ["Compare pilot metrics against baseline for completeness, clear-job rate, source-link coverage, rationale gaps, follow-up latency, clustered-account visibility, and reopened decisions.", "Interview submitters about burden and closure quality.", "Review strategic exceptions and score-judgment divergence.", "Decide which fields to remove, clarify, or make product-owned."], "duration": "1 week", "exit_criteria": "Revision list is approved and any blocker around privacy, capacity, or system-of-record fragmentation is resolved or explicitly accepted.", "phase": "Phase 2: Pilot Inspection"}
- **Item**: {"actions": ["Expand to all relevant support, sales, CS, research, and interview channels.", "Add dashboard automation only for stable fields.", "Publish role-specific guidance and examples for direct workflow evidence, buyer claims, revenue pressure, and below-threshold notes.", "Start quarterly calibration."], "duration": "4-8 weeks", "exit_criteria": "Monthly hygiene review shows acceptable artifact completeness, follow-up is consistently sent, and gaming indicators are visible enough to manage.", "phase": "Phase 3: Controlled Expansion"}
- **Item**: {"actions": ["Audit exceptions before roadmap planning.", "Review stale themes for archive, revisit, or continued learning.", "Calibrate scoring with real accepted, deferred, rejected, and exception cases.", "Adjust cadence and staffing if the ledger becomes stale."], "duration": "Ongoing quarterly cycle", "exit_criteria": "Mechanism remains current, submitters receive closure, and roadmap discussions use logged evidence rather than reconstructed memory.", "phase": "Phase 4: Operating Rhythm"}

## Success Metrics
- Every material feedback item is formally captured within two business days or explicitly marked below threshold.
- Weekly triage produces a disposition, owner, rationale, and revisit trigger for every material theme reviewed.
- Independent-account breadth and clustered-account ratio are visible for each active theme.
- Revenue pressure and evidence quality are recorded separately on every high-pressure theme.
- Submitter follow-up is sent within two business days after disposition.
- Monthly hygiene review finds no decisions missing rationale, owner, follow-up text, or revisit trigger after correction.
- Strategic exceptions have rationale, owner, expiration date, and audit outcome before roadmap planning.
- Reopened decisions are tied to logged new evidence or leadership-approved exception review.
- Submitter participation remains stable after the pilot without increasing low-quality field completion.
- Quarterly calibration results in explicit keep, change, or remove decisions for scoring weights, required fields, and decision lanes.

## Title
Product Feedback Evidence Ledger and Weekly Triage Mechanism

## Trigger Conditions
- A customer, user, prospect, or internal customer-facing team reports a specific product workflow problem, support burden, onboarding confusion, compliance need, adoption friction, or roadmap-related request.
- A signal is tied to renewal, expansion, churn risk, strategic account pressure, or late-stage sales pressure, even when evidence quality is weak.
- A support ticket cluster, customer success note, sales note, user interview, win/loss note, or customer call produces a repeated account signal or a new job-to-be-done hypothesis.
- A theme is raised again after prior defer, reject, learn-more, or discovery disposition.
- A previously logged revisit trigger is met by new evidence.
- A high-pressure request conflicts with existing evidence quality or strategy fit and may require strategic-exception review.
- A vague comment lacks customer workflow, decision implication, support burden, or product relevance; it enters a below-threshold observation queue rather than weekly material triage.

## Workflow Steps
- **Capture Material Feedback**: {"action": "Submitter creates a short intake record with source channel, account or anonymized group, segment, evidence summary, job guess, business impact, confidence, visibility note, source link where permitted, and revenue-pressure flag.", "evidence_used": ["S003", "S005", "S018"], "exit_criteria": "Record is created within two business days or explicitly marked as below-threshold observation.", "name": "Capture Material Feedback", "output": "Feedback intake record", "owner": "Feedback submitter", "step_id": "W01", "trigger": "Any material trigger condition is observed."}
- **Materiality Screen**: {"action": "PM triage owner screens new records for spam, non-product items, and below-threshold observations. Weak evidence is labeled, not rejected, if it could later support a theme.", "evidence_used": ["S005", "S003"], "exit_criteria": "Each new record is assigned material, below-threshold, duplicate, or non-product status.", "name": "Materiality Screen", "output": "Intake lane assignment", "owner": "PM triage owner", "step_id": "W02", "trigger": "New intake records arrive before weekly triage."}
- **Deduplicate and Cluster**: {"action": "Product links records to existing themes or creates a new theme, collapses repeated notes from the same account, and records independent-account count and clustered-account ratio.", "evidence_used": ["S009", "S013", "S017"], "exit_criteria": "Theme register shows linked intake IDs, independent-account count, total note count, and duplicate-account notes.", "name": "Deduplicate and Cluster", "output": "Updated theme register", "owner": "PM triage owner", "step_id": "W03", "trigger": "Material records are ready for triage."}
- **Score Evidence Dimensions**: {"action": "Triage separates source quality, job clarity, frequency, segment fit, strategy fit, urgency, revenue pressure, and solution complexity. The score is recorded as evidence for judgment, not an automatic decision.", "evidence_used": ["S004", "S006", "S011", "S013"], "exit_criteria": "Each reviewed theme has score components and separate urgency and revenue-pressure fields.", "name": "Score Evidence Dimensions", "output": "Evidence score components", "owner": "PM triage owner with design or research and engineering input", "step_id": "W04", "trigger": "Theme is active or due for review."}
- **Assign Disposition**: {"action": "PM assigns disposition: accept for discovery, learn more, defer, reject, strategic exception, link to existing roadmap theme, or below threshold. Rationale must explain trade-offs and any score-versus-judgment divergence.", "evidence_used": ["S007", "S008", "S010", "S013"], "exit_criteria": "Disposition is selected and accountable owner is named.", "name": "Assign Disposition", "output": "Draft product decision", "owner": "Accountable PM", "step_id": "W05", "trigger": "Scored theme is discussed in weekly triage."}
- **Handle Strategic Exception**: {"action": "If deal value, renewal timing, or named-account pressure would override weaker evidence, leadership reviews an exception record with current-user evidence status, rationale, owner, expected learning, expiration date, and revisit condition.", "evidence_used": ["S011", "S012", "S014", "S021"], "exit_criteria": "Exception is approved, rejected, or returned for more evidence; decision is visible in the exception docket.", "name": "Handle Strategic Exception", "output": "Strategic exception docket entry", "owner": "Leadership exception reviewer", "step_id": "W06", "trigger": "Revenue or strategic pressure conflicts with evidence quality or normal disposition."}
- **Log Durable Decision**: {"action": "Before a disposition is final, PM records evidence summary, score components, rationale, known trade-offs, independent-account count, follow-up text, revisit trigger, validator, expiration or archive date, and permitted source links.", "evidence_used": ["S007", "S008", "S010", "S015"], "exit_criteria": "Decision-log entry is complete; incomplete decisions remain pending.", "name": "Log Durable Decision", "output": "Decision log entry", "owner": "PM triage owner", "step_id": "W07", "trigger": "A disposition is assigned."}
- **Close the Loop**: {"action": "Owner sends a visibility-safe status update to the submitter with disposition, rationale, evidence used, evidence needed next, and revisit trigger.", "evidence_used": ["S015", "S007", "S008"], "exit_criteria": "Follow-up is sent within two business days and logged in the follow-up queue.", "name": "Close the Loop", "output": "Submitter follow-up message", "owner": "Theme owner or PM triage owner", "step_id": "W08", "trigger": "Decision-log entry becomes complete."}
- **Run Discovery or Learn-More Work**: {"action": "Design or research validates job clarity and workflow conflicts for discovery and learn-more themes; engineering adds feasibility and sequencing notes where needed.", "evidence_used": ["S014", "S019", "S020"], "exit_criteria": "Discovery plan states hypothesis, evidence needed, workflow risks, feasibility questions, and next review date.", "name": "Run Discovery or Learn-More Work", "output": "Discovery or learn-more plan", "owner": "Design or research partner with PM and engineering lead", "step_id": "W09", "trigger": "Theme disposition is accept for discovery or learn more."}
- **Inspect Hygiene and Gaming Signals**: {"action": "Monthly review checks missing rationale, overdue follow-up, source-link validity, duplicate collapse, unsupported sales notes, exception aging, and reopened decisions without triggers.", "evidence_used": ["S018", "S013", "S015"], "exit_criteria": "Corrections are assigned owners and revision-rule triggers are evaluated.", "name": "Inspect Hygiene and Gaming Signals", "output": "Monthly hygiene report", "owner": "Product operations or mechanism steward", "step_id": "W10", "trigger": "Monthly operating review."}
- **Calibrate Mechanism**: {"action": "Quarterly review compares decisions across accepted, learn-more, deferred, rejected, and exception themes to recalibrate scoring, segment definitions, strategy filters, and adoption burden.", "evidence_used": ["S004", "S006", "S018"], "exit_criteria": "Calibration notes record which fields, weights, lanes, and thresholds are kept, changed, or removed.", "name": "Calibrate Mechanism", "output": "Quarterly calibration notes", "owner": "Product lead", "step_id": "W11", "trigger": "Quarterly metric review or pre-roadmap planning."}


# Red Team

## Bureaucracy Risks
- The materiality trigger is too broad: almost any support, sales, CS, interview, win/loss, compliance, renewal, or roadmap-related signal can require intake within two business days, so frontline teams may either over-submit weak notes or stop complying.
- Weekly triage plus monthly hygiene plus quarterly metric review plus pre-roadmap exception audits creates four recurring ceremonies; without strict thresholds, option_1 can become a meeting system rather than a decision system.
- The intake record has many required fields, including segment, job, evidence, impact, urgency, frequency, confidence, visibility, source link, and revenue-pressure flag; this may exceed the intended lightweight burden for sales, support, and CS.
- Decision-log completeness can become performative: teams may fill rationale, owner, follow-up, and revisit fields with generic text to satisfy hygiene checks instead of clarifying actual judgment.
- Theme grouping can become backlog administration if product must deduplicate, score, link, and follow up on every weak note manually before a system of record and capacity limits are chosen.
- The mechanism depends heavily on PM/product ops discipline; if ownership is ambiguous, triage, scoring, follow-up, and stale-theme expiry will decay after the pilot.

## Gaming Risks
- Submitters can split one account's issue across channels or contacts to make repeated complaints look like broader independent-account evidence unless account identity resolution is enforced.
- Sales or CS can frame buyer claims as user workflow evidence by adding vague job language without a direct quote, observed behavior, or source link.
- Teams can game segment fit once segment weighting exists by labeling accounts as target, strategic, enterprise, compliance-sensitive, or renewal-risk without defined eligibility rules.
- Submitters can attach requests to broad themes such as audit history or activation clarity to inherit a stronger existing evidence score, even when the new request has a different workflow.
- Revenue pressure can still dominate through the strategic-exception lane if leadership overrides are frequent, loosely expired, or reviewed only before roadmap planning.
- PMs can preserve favored decisions by setting revisit triggers that are too narrow, too subjective, or hard for submitters to satisfy.
- Metrics can be gamed directly: completeness rate can rise through low-quality field filling, clear-job rate can rise through formulaic job statements, and follow-up latency can improve through shallow status updates.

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

## Send Back
True


## Approval

Edit the block below. Set `status` to `approved`, `rejected`, or `revise`; fill required scores from 1 to 5; add comments.

<!-- mechanism-approval-start -->
```yaml
status: approved
scores:
  handoff_clarity: 5
  inspection_quality: 5
  anti_gaming_quality: 5
overall_comments: "Approved for sample run verification"
requested_changes: []
```
<!-- mechanism-approval-end -->
