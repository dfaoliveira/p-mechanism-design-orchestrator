# Product Feedback Evidence Ledger and Weekly Triage Mechanism

## Purpose
Convert scattered support, sales, customer success, interview, win/loss, and customer-call feedback into recurring, durable, inspectable product decisions while preserving PM judgment. Source IDs in claims refer to user-provided evidence folder materials, not public citations.

## Chosen Mechanism
Evidence Ledger with Weekly Product Triage. The mechanism uses a lightweight intake record, weekly PM-led evidence triage, account-level deduplication, a theme register, an inspectable decision log, submitter follow-up, and leadership-visible exception handling. Scores inform product judgment but never automatically decide roadmap priority.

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

## Trigger Conditions
- A customer, user, prospect, or internal customer-facing team reports a specific product workflow problem, support burden, onboarding confusion, compliance need, adoption friction, or roadmap-related request.
- A signal is tied to renewal, expansion, churn risk, strategic account pressure, or late-stage sales pressure, even when evidence quality is weak.
- A support ticket cluster, customer success note, sales note, user interview, win/loss note, or customer call produces a repeated account signal or a new job-to-be-done hypothesis.
- A theme is raised again after prior defer, reject, learn-more, or discovery disposition.
- A previously logged revisit trigger is met by new evidence.
- A high-pressure request conflicts with existing evidence quality or strategy fit and may require strategic-exception review.
- A vague comment lacks customer workflow, decision implication, support burden, or product relevance; it enters a below-threshold observation queue rather than weekly material triage.

## Workflow
1. **Capture Material Feedback** (W01)
   - Trigger: Any material trigger condition is observed.
   - Owner: Feedback submitter
   - Action: Submitter creates a short intake record with source channel, account or anonymized group, segment, evidence summary, job guess, business impact, confidence, visibility note, source link where permitted, and revenue-pressure flag.
   - Output: Feedback intake record
   - Evidence used: S003, S005, S018
   - Exit criteria: Record is created within two business days or explicitly marked as below-threshold observation.
2. **Materiality Screen** (W02)
   - Trigger: New intake records arrive before weekly triage.
   - Owner: PM triage owner
   - Action: PM triage owner screens new records for spam, non-product items, and below-threshold observations. Weak evidence is labeled, not rejected, if it could later support a theme.
   - Output: Intake lane assignment
   - Evidence used: S005, S003
   - Exit criteria: Each new record is assigned material, below-threshold, duplicate, or non-product status.
3. **Deduplicate and Cluster** (W03)
   - Trigger: Material records are ready for triage.
   - Owner: PM triage owner
   - Action: Product links records to existing themes or creates a new theme, collapses repeated notes from the same account, and records independent-account count and clustered-account ratio.
   - Output: Updated theme register
   - Evidence used: S009, S013, S017
   - Exit criteria: Theme register shows linked intake IDs, independent-account count, total note count, and duplicate-account notes.
4. **Score Evidence Dimensions** (W04)
   - Trigger: Theme is active or due for review.
   - Owner: PM triage owner with design or research and engineering input
   - Action: Triage separates source quality, job clarity, frequency, segment fit, strategy fit, urgency, revenue pressure, and solution complexity. The score is recorded as evidence for judgment, not an automatic decision.
   - Output: Evidence score components
   - Evidence used: S004, S006, S011, S013
   - Exit criteria: Each reviewed theme has score components and separate urgency and revenue-pressure fields.
5. **Assign Disposition** (W05)
   - Trigger: Scored theme is discussed in weekly triage.
   - Owner: Accountable PM
   - Action: PM assigns disposition: accept for discovery, learn more, defer, reject, strategic exception, link to existing roadmap theme, or below threshold. Rationale must explain trade-offs and any score-versus-judgment divergence.
   - Output: Draft product decision
   - Evidence used: S007, S008, S010, S013
   - Exit criteria: Disposition is selected and accountable owner is named.
6. **Handle Strategic Exception** (W06)
   - Trigger: Revenue or strategic pressure conflicts with evidence quality or normal disposition.
   - Owner: Leadership exception reviewer
   - Action: If deal value, renewal timing, or named-account pressure would override weaker evidence, leadership reviews an exception record with current-user evidence status, rationale, owner, expected learning, expiration date, and revisit condition.
   - Output: Strategic exception docket entry
   - Evidence used: S011, S012, S014, S021
   - Exit criteria: Exception is approved, rejected, or returned for more evidence; decision is visible in the exception docket.
7. **Log Durable Decision** (W07)
   - Trigger: A disposition is assigned.
   - Owner: PM triage owner
   - Action: Before a disposition is final, PM records evidence summary, score components, rationale, known trade-offs, independent-account count, follow-up text, revisit trigger, validator, expiration or archive date, and permitted source links.
   - Output: Decision log entry
   - Evidence used: S007, S008, S010, S015
   - Exit criteria: Decision-log entry is complete; incomplete decisions remain pending.
8. **Close the Loop** (W08)
   - Trigger: Decision-log entry becomes complete.
   - Owner: Theme owner or PM triage owner
   - Action: Owner sends a visibility-safe status update to the submitter with disposition, rationale, evidence used, evidence needed next, and revisit trigger.
   - Output: Submitter follow-up message
   - Evidence used: S015, S007, S008
   - Exit criteria: Follow-up is sent within two business days and logged in the follow-up queue.
9. **Run Discovery or Learn-More Work** (W09)
   - Trigger: Theme disposition is accept for discovery or learn more.
   - Owner: Design or research partner with PM and engineering lead
   - Action: Design or research validates job clarity and workflow conflicts for discovery and learn-more themes; engineering adds feasibility and sequencing notes where needed.
   - Output: Discovery or learn-more plan
   - Evidence used: S014, S019, S020
   - Exit criteria: Discovery plan states hypothesis, evidence needed, workflow risks, feasibility questions, and next review date.
10. **Inspect Hygiene and Gaming Signals** (W10)
   - Trigger: Monthly operating review.
   - Owner: Product operations or mechanism steward
   - Action: Monthly review checks missing rationale, overdue follow-up, source-link validity, duplicate collapse, unsupported sales notes, exception aging, and reopened decisions without triggers.
   - Output: Monthly hygiene report
   - Evidence used: S018, S013, S015
   - Exit criteria: Corrections are assigned owners and revision-rule triggers are evaluated.
11. **Calibrate Mechanism** (W11)
   - Trigger: Quarterly metric review or pre-roadmap planning.
   - Owner: Product lead
   - Action: Quarterly review compares decisions across accepted, learn-more, deferred, rejected, and exception themes to recalibrate scoring, segment definitions, strategy filters, and adoption burden.
   - Output: Quarterly calibration notes
   - Evidence used: S004, S006, S018
   - Exit criteria: Calibration notes record which fields, weights, lanes, and thresholds are kept, changed, or removed.

## Roles And Decision Rights
- **Feedback submitter**
  - Responsibilities: Capture source channel, account or anonymized group, segment, evidence summary, job guess, confidence, and visibility note.; Distinguish direct user evidence, buyer claim, renewal pressure, support burden, and inference.; Avoid lobbying outside the mechanism when a logged revisit trigger is required.
  - Decision rights: Create material intake records within two business days.; Mark confidence and visibility constraints.; Add new evidence after triage.
- **PM triage owner**
  - Responsibilities: Deduplicate by independent account.; Score evidence dimensions.; Maintain theme register and decision log.; Send or delegate submitter follow-up within two business days.; Escalate strategic exceptions when revenue pressure conflicts with evidence quality.
  - Decision rights: Facilitate weekly triage.; Assign disposition for normal themes.; Accept weak evidence as labeled rather than blocking submission.; Determine whether an item links to an existing theme or creates a new theme.
- **Accountable product lead**
  - Responsibilities: Protect weekly mechanism capacity.; Ensure the score informs but does not replace product judgment.; Review trade-offs and adoption burden after pilot and quarterly.
  - Decision rights: Set strategy-fit definitions and approve quarterly scoring calibration.; Resolve normal score-versus-judgment divergence when the PM triage owner requests review.
- **Design or research partner**
  - Responsibilities: Inspect whether feedback describes a real job to be done.; Identify conflicts such as advanced configuration worsening activation clarity.; Define evidence needed for discovery lanes.
  - Decision rights: Validate job clarity and workflow conflict assessments.; Recommend discovery, usability research, or rejection of solution framing before commitment.
- **Engineering lead**
  - Responsibilities: Advise on solution complexity without owning product priority.; Surface sequencing risks before roadmap commitment.
  - Decision rights: Add feasibility, complexity, dependency, and discovery-spike sizing notes.; Flag implementation constraints that affect decision lane.
- **Support lead**
  - Responsibilities: Provide representative ticket summaries and duplicate-account context.; Help validate support-burden impact and follow-up quality for support submitters.
  - Decision rights: Escalate support burden and ticket-cluster evidence.; Confirm whether support signals represent repeated accounts or independent accounts.
- **Sales lead**
  - Responsibilities: Separate buyer claims from direct user workflow evidence.; Provide quotes or source-linked summaries where permitted.; Avoid treating estimated deal value as evidence breadth.
  - Decision rights: Escalate renewal, expansion, or prospect pressure as commercial context.; Request strategic-exception review when commercial pressure conflicts with evidence quality.
- **Customer success lead**
  - Responsibilities: Separate account health, support burden, and product opportunity.; Capture workflow evidence from business reviews or customer calls with visibility notes.
  - Decision rights: Escalate account health and adoption friction.; Validate whether a request reflects recurring customer workflow or one-off account management pressure.
- **Leadership exception reviewer**
  - Responsibilities: Review exception rationale, current-user evidence status, owner, expected learning, and expiration date.; Keep exception volume visible before roadmap planning.
  - Decision rights: Approve or reject strategic exceptions that override weak evidence.; Expire or continue exception records during audits.
- **Product operations or mechanism steward**
  - Responsibilities: Maintain dashboard quality.; Sample records for gaming and source validity.; Prepare monthly and quarterly inspection packets.
  - Decision rights: Define dashboard calculations and run hygiene checks.; Recommend field, cadence, and scoring changes based on metrics.

## Artifact Specifications
- **Feedback intake record**
  - Purpose: Capture every material feedback item within two business days while keeping frontline burden low.
  - Owner: Submitter creates; PM triage owner maintains required-field quality
  - Required fields: intake_id; submission_date; submitter; source_channel; account_identifier_or_anonymized_group; customer_segment; customer_job_to_be_done_or_job_guess; verbatim_evidence_or_permitted_summary; business_impact; urgency; frequency_signal; confidence_level; consent_or_visibility_note; source_link_where_permitted; revenue_pressure_flag; materiality_lane
  - Update cadence: Created within two business days of trigger; weak evidence accepted but labeled; non-material observations batched monthly.
- **Theme register**
  - Purpose: Group related feedback into durable themes and separate breadth from raw volume.
  - Owner: PM triage owner
  - Required fields: theme_id; theme_name; problem_statement; linked_intake_ids; independent_account_count; total_note_count; clustered_account_ratio; channel_mix; affected_segments; source_quality_score; job_clarity_score; frequency_score; segment_fit_score; strategy_fit_score; urgency_rating; revenue_pressure_rating; solution_complexity_note; current_disposition; theme_owner; next_review_date; duplicate_account_notes
  - Update cadence: Updated during weekly triage and audited monthly.
- **Decision log**
  - Purpose: Make product judgment inspectable and prevent relitigation after meetings.
  - Owner: Accountable PM
  - Required fields: decision_id; theme_id; decision_date; disposition; accountable_pm; evidence_summary; score_components; judgment_rationale; known_trade_offs; independent_account_count; clustered_account_ratio; leadership_exception_flag; exception_owner_if_any; follow_up_text; revisit_trigger; new_evidence_validator; expiration_or_archive_date; links_to_permitted_sources
  - Update cadence: Required before any disposition is considered final; hygiene checked monthly.
- **Strategic exception docket**
  - Purpose: Expose cases where deal value, renewal timing, or named-account pressure may override weaker evidence.
  - Owner: Leadership reviewer with PM triage owner
  - Required fields: exception_id; theme_id; commercial_pressure_summary; current_user_evidence_status; reason_normal_evidence_lane_is_insufficient; leadership_decision; accountable_owner; expected_learning; expiration_date; audit_outcome; revisit_or_close_condition
  - Update cadence: Created when an exception is requested; reviewed before roadmap planning and at least quarterly.
- **Weekly triage agenda**
  - Purpose: Timebox recurring review and prevent meetings from becoming open-ended lobbying sessions.
  - Owner: PM triage owner
  - Required fields: new_material_intake_count; below_threshold_batch_count; themes_needing_disposition; themes_needing_dedupe; exceptions_requested; decisions_missing_follow_up; stale_themes_due_for_review; capacity_limit_for_session
  - Update cadence: Prepared before weekly triage.
- **Submitter follow-up message**
  - Purpose: Close the loop with support, sales, CS, research, or interview submitters without requiring them to attend every review.
  - Owner: Theme owner or PM triage owner
  - Required fields: recipient; theme_or_intake_id; status; rationale_summary; evidence_used; evidence_needed_next; revisit_trigger; visibility_safe_summary; owner; send_date
  - Update cadence: Sent within two business days after disposition.
- **Mechanism health dashboard**
  - Purpose: Inspect adoption, evidence quality, gaming risk, and decision durability.
  - Owner: Product operations or PM triage owner
  - Required fields: intake_completeness_rate; clear_job_rate; source_link_coverage; segment_coverage; independent_accounts_per_theme; clustered_account_ratio; rationale_gap_rate; follow_up_latency; unsupported_sales_note_rate; exception_rate; reopened_without_trigger_rate; submitter_participation; triage_timebox_overrun_rate
  - Update cadence: Updated weekly where automated; reviewed monthly for hygiene and quarterly for calibration.

## Metric Definitions
- **intake_completeness_rate**
  - Definition: Complete material intake records divided by all material intake records created in the period. A complete record has channel, segment, job or job guess, evidence summary, business impact, confidence, visibility note, and revenue-pressure flag.
  - Target signal: Adoption and minimum evidence capture without excessive form burden.
  - Gaming risk: Teams can fill fields with generic text to raise completeness.
  - Inspection cadence: Weekly dashboard; monthly quality sample.
- **clear_job_rate**
  - Definition: Material intake records with a specific customer workflow or job hypothesis divided by all material intake records.
  - Target signal: Evidence is framed as user workflow, not just solution requests.
  - Gaming risk: Submitters can write formulaic job statements that do not reflect real evidence.
  - Inspection cadence: Weekly dashboard; monthly sample by PM and research.
- **source_link_coverage**
  - Definition: Records with a permitted source link divided by records where linking is allowed under visibility rules.
  - Target signal: Evidence trail durability.
  - Gaming risk: Invalid links or inaccessible sources can be added to satisfy the field.
  - Inspection cadence: Monthly source-link validity sample.
- **segment_coverage**
  - Definition: Records with a customer segment or approved anonymized segment label divided by all material intake records.
  - Target signal: Ability to inspect segment fit and avoid vague demand claims.
  - Gaming risk: Submitters may select favorable segment labels if segment weighting matters.
  - Inspection cadence: Monthly sample; quarterly segment calibration.
- **independent_account_breadth**
  - Definition: Unique accounts or anonymized account groups linked to a theme after duplicate collapse.
  - Target signal: Breadth of evidence independent of raw ticket volume.
  - Gaming risk: Multiple contacts from one account can be counted as independent accounts without identity resolution.
  - Inspection cadence: Weekly during triage; monthly duplicate audit.
- **clustered_account_ratio**
  - Definition: Repeated notes from already-counted accounts divided by total notes linked to a theme.
  - Target signal: Visibility into loud-account concentration.
  - Gaming risk: Under-grouping accounts hides clustering; over-grouping can suppress real breadth.
  - Inspection cadence: Weekly for active themes; monthly audit for high-volume themes.
- **rationale_gap_rate**
  - Definition: Decisions missing rationale, trade-off note, owner, follow-up text, or revisit trigger divided by all decisions logged in the period.
  - Target signal: Decision durability and inspectability.
  - Gaming risk: Generic rationale can satisfy the field without explaining judgment.
  - Inspection cadence: Monthly hygiene review.
- **follow_up_latency**
  - Definition: Business days from disposition timestamp to submitter follow-up sent timestamp.
  - Target signal: Submitter closure and reduced informal lobbying.
  - Gaming risk: Shallow status updates can be sent quickly without useful rationale.
  - Inspection cadence: Weekly overdue queue; monthly quality sample.
- **unsupported_sales_note_rate**
  - Definition: Sales-submitted records without a direct user quote, observed workflow, or source-linked workflow summary divided by all sales-submitted records.
  - Target signal: Separation of commercial pressure from product evidence.
  - Gaming risk: Vague buyer language can be rewritten as user workflow evidence.
  - Inspection cadence: Monthly sales-note audit.
- **revisit_validity_rate**
  - Definition: Reopened decisions with logged new evidence matching the revisit trigger divided by all reopened decisions.
  - Target signal: Themes are revisited because evidence changed, not because lobbying resumed.
  - Gaming risk: Reopen triggers may be written too broadly or validated loosely.
  - Inspection cadence: Monthly decision-log hygiene; quarterly calibration.
- **exception_rate**
  - Definition: Strategic exceptions opened in the period divided by total material theme decisions.
  - Target signal: Visibility into how often judgment overrides normal evidence lanes.
  - Gaming risk: Exception lane can normalize commercial overrides if used frequently.
  - Inspection cadence: Monthly aging review; pre-roadmap audit.
- **submitter_participation**
  - Definition: Submitters with at least one accepted or below-threshold intake record in the period, by function, plus drop-off from prior period.
  - Target signal: Adoption burden and whether teams are still using the mechanism.
  - Gaming risk: Participation can be inflated by low-quality submissions.
  - Inspection cadence: Monthly adoption review.

## Anti-Gaming Controls
- **Submitters can inflate demand by splitting one account's issue across tickets, channels, or contacts.**
  - Control: Collapse repeated notes from the same account into one breadth unit and show clustered-account ratio beside total note count.
  - Owner: Product operations or PM triage owner
  - Inspection method: Monthly sample of theme registers checks account identity grouping, duplicate notes, and themes where total notes materially exceed independent-account count.
- **Revenue pressure can silently override stronger validated workflow evidence.**
  - Control: Record revenue pressure, renewal timing, and strategic account pressure in fields separate from evidence quality and job clarity.
  - Owner: PM triage owner with sales and CS leads
  - Inspection method: Monthly review of high-pressure themes verifies that disposition rationale distinguishes user workflow evidence from commercial pressure.
- **The strategic-exception lane can become a back door for lobbying.**
  - Control: Require leadership-visible exception records when weak evidence is overridden for strategic reasons.
  - Owner: Leadership reviewer
  - Inspection method: Pre-roadmap audit reviews every exception for rationale, owner, expiration date, current-user evidence status, and expected learning.
- **Buyer claims can be relabeled as user evidence with vague job language.**
  - Control: Give source-quality credit to sales, CS, and win/loss notes only when they include a direct workflow quote, observed behavior, or source-linked summary.
  - Owner: Product operations
  - Inspection method: Monthly 10 percent sample of sales- and CS-submitted records checks quote or workflow validity.
- **Submitters may optimize fields to raise scores instead of improving evidence.**
  - Control: Lock scoring fields after triage; submitters may add new evidence but cannot edit score components directly.
  - Owner: PM triage owner
  - Inspection method: System-of-record audit compares submitter edits after triage against score changes and owner approvals.
- **Themes can be relitigated through meetings without new evidence.**
  - Control: Reopen deferred, rejected, or learn-more themes only when the recorded revisit trigger is met or leadership approves an exception review.
  - Owner: PM triage owner
  - Inspection method: Monthly decision-log hygiene review checks reopened decisions for linked new evidence and named validator.
- **Completeness metrics can be gamed with generic field filling.**
  - Control: Sample completed intake records for quality, not only completeness.
  - Owner: Product operations or research partner
  - Inspection method: Monthly sample checks source-link validity, segment accuracy, job specificity, consent or visibility note, and whether follow-up explains the actual decision.
- **Teams can label accounts as strategic or target-segment to raise theme priority.**
  - Control: Maintain explicit segment eligibility and strategy-fit definitions before applying segment weighting.
  - Owner: Product lead
  - Inspection method: Quarterly calibration compares accepted, deferred, and exception themes for inconsistent segment labels or vague strategy-fit claims.

## Rollout Plan
1. **Phase 0: Setup** (1 week)
   - Actions: Choose the system of record for intake, theme register, decision log, follow-up queue, and dashboard.; Define privacy and visibility rules for account names, verbatim quotes, source links, and submitter-facing summaries.; Set the initial materiality threshold and triage timebox.; Name the PM triage owner, leadership exception reviewer, and artifact owners.; Baseline current completeness, clear-job coverage, source-link coverage, rationale gaps, relitigation examples, and follow-up latency using existing records.
   - Exit criteria: Owners, visibility rules, fields, timebox, and baseline measures are agreed before intake opens.
2. **Phase 1: Pilot** (One feedback cycle, recommended 4 weeks unless the team already uses a different cycle length)
   - Actions: Pilot with product, support, sales, customer success, design or research, and engineering for one feedback cycle.; Use the shortest viable submitter form; product owns dedupe, scoring, theme linking, disposition, and follow-up.; Run weekly triage and monthly hygiene review.; Track adoption friction and time spent, not only evidence quality.
   - Exit criteria: At least one full cycle of material intake, triage, decision logging, follow-up, and hygiene review is completed without exceeding the agreed timebox.
3. **Phase 2: Pilot Inspection** (1 week)
   - Actions: Compare pilot metrics against baseline for completeness, clear-job rate, source-link coverage, rationale gaps, follow-up latency, clustered-account visibility, and reopened decisions.; Interview submitters about burden and closure quality.; Review strategic exceptions and score-judgment divergence.; Decide which fields to remove, clarify, or make product-owned.
   - Exit criteria: Revision list is approved and any blocker around privacy, capacity, or system-of-record fragmentation is resolved or explicitly accepted.
4. **Phase 3: Controlled Expansion** (4-8 weeks)
   - Actions: Expand to all relevant support, sales, CS, research, and interview channels.; Add dashboard automation only for stable fields.; Publish role-specific guidance and examples for direct workflow evidence, buyer claims, revenue pressure, and below-threshold notes.; Start quarterly calibration.
   - Exit criteria: Monthly hygiene review shows acceptable artifact completeness, follow-up is consistently sent, and gaming indicators are visible enough to manage.
5. **Phase 4: Operating Rhythm** (Ongoing quarterly cycle)
   - Actions: Audit exceptions before roadmap planning.; Review stale themes for archive, revisit, or continued learning.; Calibrate scoring with real accepted, deferred, rejected, and exception cases.; Adjust cadence and staffing if the ledger becomes stale.
   - Exit criteria: Mechanism remains current, submitters receive closure, and roadmap discussions use logged evidence rather than reconstructed memory.

## Inspection Plan
Run weekly triage for new material intake, deduplication, scoring, disposition, and overdue follow-up. Run monthly hygiene review for decision-log completeness, source quality, duplicate-account collapse, follow-up latency, and gaming indicators. Run quarterly calibration on score weights, segment definitions, strategy-fit application, exception rate, and score-versus-judgment divergence. Before roadmap planning, audit every strategic exception and every high-pressure theme where revenue pressure conflicts with evidence quality.

## Revision Plan
Treat the first cycle as a calibration pilot, not a finished operating model. After the pilot, revise materiality thresholds, required fields, scoring weights, exception criteria, privacy rules, and cadence using observed adoption burden, missing evidence, relitigation, and gaming signals. Keep the mechanism lightweight until the team has stable fields and enough examples to justify automation.

## Revision Rules
- **Trigger:** More than an agreed share of weekly triage time is spent on vague notes without customer workflow, decision implication, support burden, revenue risk, or roadmap relevance.
  - Review owner: PM triage owner
  - Action: Narrow the formal intake threshold and route vague comments to monthly observation review.
  - Record to update: Materiality policy and intake form
- **Trigger:** Submitter participation drops, completion quality declines, or frontline teams report that the form exceeds the intended lightweight burden.
  - Review owner: Product operations
  - Action: Reduce required submitter fields and move synthesis fields to product-owned completion.
  - Record to update: Feedback intake record
- **Trigger:** Clustered-account ratio is high or raw volume repeatedly conflicts with independent-account breadth.
  - Review owner: Product operations
  - Action: Tighten duplicate-account rules and inspect identity grouping for high-volume themes.
  - Record to update: Theme register and dedupe policy
- **Trigger:** Unsupported-sales-note rate remains high or buyer claims are repeatedly submitted as direct user evidence.
  - Review owner: PM triage owner with sales lead
  - Action: Revise source-quality rules and sales-note coaching.
  - Record to update: Evidence score rubric and sales intake guidance
- **Trigger:** Quarterly review finds inconsistent strategy-fit rationale, favorable segment labeling, or frequent score-judgment divergence.
  - Review owner: Product lead
  - Action: Calibrate segment and strategy-fit weights using real accepted, deferred, rejected, and exception examples.
  - Record to update: Evidence score rubric and strategy filter
- **Trigger:** Exception rate rises, exceptions age without learning, or weak-evidence overrides recur before roadmap planning.
  - Review owner: Leadership exception reviewer
  - Action: Escalate exception review frequency and require stricter expiration conditions.
  - Record to update: Strategic exception docket
- **Trigger:** Rationale gap rate remains high or logged rationales are generic during monthly hygiene review.
  - Review owner: PM triage owner
  - Action: Require stronger rationale templates and owner review before disposition is final.
  - Record to update: Decision log
- **Trigger:** Decisions are reopened without logged new evidence or revisit triggers are too subjective to validate.
  - Review owner: PM triage owner
  - Action: Tighten reopen governance by naming measurable revisit conditions and a validator role.
  - Record to update: Decision log and revisit policy
- **Trigger:** Pilot shows consistent field usage, acceptable source-link validity, and recurring manual reconciliation work.
  - Review owner: Product operations
  - Action: Add automation only for stable fields with demonstrated quality.
  - Record to update: System-of-record workflow and dashboard
- **Trigger:** Weekly triage exceeds the agreed timebox, follow-up latency stays overdue, or the ledger becomes stale due to insufficient product capacity.
  - Review owner: Product lead
  - Action: Pause expansion and redesign cadence or staffing.
  - Record to update: Rollout plan and operating cadence
