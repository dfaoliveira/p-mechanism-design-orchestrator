# Tiered Evidence-Backed Launch Readiness Mechanism

## Purpose
Make cross-functional launch readiness visible before launch week through a recurring, evidence-backed, tiered operating mechanism that clarifies decision rights, exposes blockers early, preserves a lightweight path for low-risk launches, and prevents readiness from becoming performative paperwork.

## Chosen Mechanism
Tiered Evidence-Backed Launch Readiness Operating Mechanism: every relevant launch enters intake, is classified as minor, standard, or major, and receives evidence and inspection proportional to risk. Minor launches use a capped owner note and audit sampling. Standard launches use a compact readiness record with one-week validation, go/no-go, and relevant 24-hour monitoring. Major launches use full cross-functional checkpoints, evidence-backed readiness, explicit residual-risk acceptance, and post-launch revision.

## Operating Cadence
Minor: intake owner note plus quarterly sampling. Standard: intake, one-week readiness validation, go/no-go within 48 hours, relevant first-24-hour monitoring, one-week retro. Major: intake, four-week evidence-plan checkpoint, two-week blocker review, one-week readiness validation and copy freeze, go/no-go within 48 hours, first-2-hour technical health check, first-24-hour support/analytics monitoring, one-week retro, and quarterly mechanism review.

## Owners
- Launch owner
- Product owner
- Engineering owner
- QA owner
- Support owner
- Legal owner
- Marketing owner
- Analytics owner
- Executive sponsor or delegated approver
- Mechanism owner

## Artifacts
- Launch Tier Rubric
- Minor Launch Owner Note
- Readiness Record
- Owner Matrix
- Blocker Register
- Late-Change Log
- Residual-Risk Register
- Go/No-Go Decision Record
- Post-Launch Monitoring Notes
- Retro And Mechanism Revision Log

## Success Metrics
- All in-scope launches are classified as minor, standard, or major at intake.
- Minor launches remain limited to capped owner note plus sampling unless a risk trigger appears.
- Standard and major launches reach 100% owner coverage before one-week validation.
- Green-without-evidence count is zero for standard and major launches at go/no-go.
- Stale blockers older than seven days have escalation, next action, and due date.
- Late blocker count declines across launches.
- Production analytics confidence is explicit as production-validated or accepted residual risk with manual monitoring.
- Rollback readiness is present before go/no-go for every standard and major launch.
- Support readiness includes first-24-hour escalation path and engineering triage owner before go/no-go.
- Post-QA copy changes are logged and reset affected readiness rather than bypassing retest/review.
- Accepted residual risks have approver, mitigation, monitoring owner, and expiry/review time.
- Quarterly reviews produce versioned revisions and delete or simplify low-value fields.

## Trigger Conditions
- Any customer-visible product release before launch planning closes.
- Any documentation update that creates or changes customer-facing claims.
- Any change expected to affect support workflows, ticket handling, known-issues language, or first-24-hour escalation.
- Any release requiring legal review of customer-facing language, data handling, settings behavior, or claims.
- Any analytics-impacting release where success metrics, production events, dashboards, or rollback confirmation metrics are needed.
- Any rollback-relevant feature where technical rollback, customer communication, or metric confirmation must be defined.
- Any marketing or customer-communication launch with copy that must remain aligned to product behavior and QA/legal review.
- Any proposed tier downgrade or split release that may reduce readiness obligations.

## Workflow
1. **Launch Intake And Tiering** (W01)
   - Trigger: Before launch planning closes for every in-scope launch.
   - Owner: Launch owner
   - Action: Launch owner creates or updates launch intake, proposes minor/standard/major tier, documents customer impact, dependency breadth, rollback complexity, legal/support/analytics needs, and launch date.
   - Output: Tiered launch intake record
   - Evidence used: S008, S010, S012, S015
   - Exit criteria: Tier is recorded with rationale; minor path is allowed only when low-risk criteria are documented; standard/major launches proceed to readiness record creation.
2. **Readiness Record Setup** (W02)
   - Trigger: Immediately after standard or major tier classification.
   - Owner: Launch owner
   - Action: For standard and major launches, create readiness record, assign domain owners and backups, define required evidence by domain, and record escalation paths.
   - Output: Readiness record and owner matrix
   - Evidence used: S011, S016, S020
   - Exit criteria: Every required readiness item has owner, backup, due date, evidence expectation, and escalation path.
3. **Major Four-Week Evidence Plan** (W03)
   - Trigger: Four weeks before launch for major launches.
   - Owner: Launch owner
   - Action: Major-launch owners confirm evidence plan, copy-review timeline, analytics validation plan, rollback criteria draft, support enablement plan, and unresolved dependencies.
   - Output: Updated readiness record and initial blocker register
   - Evidence used: S012, S014, S016, S020
   - Exit criteria: All major-launch domains have evidence plan; missing evidence or owner gaps become blockers with due dates.
4. **Two-Week Blocker Review** (W04)
   - Trigger: Two weeks before launch for major launches and for standard launches with open blockers.
   - Owner: Launch owner
   - Action: Review blocker register for owner, age, status, next action, due date, dependency, and escalation; escalate blockers older than seven days.
   - Output: Aged blocker register
   - Evidence used: S002, S003, S014, S017
   - Exit criteria: No open blocker lacks owner, next action, due date, or escalation path; stale blockers are escalated.
5. **One-Week Readiness Validation** (W05)
   - Trigger: One week before launch for standard and major launches.
   - Owner: Launch owner with functional owners
   - Action: Freeze reviewable customer-facing copy, validate QA/legal against recorded copy version, confirm support escalation path, distinguish staging from production analytics validation, and confirm rollback criteria are written.
   - Output: Validated readiness record and late-change log
   - Evidence used: S001, S005, S006, S007, S013, S014, S018
   - Exit criteria: Copy version is recorded; late changes route through reset rules; support, analytics, rollback, QA, and legal statuses are green or yellow with explicit mitigation plan.
6. **Late-Change Reset** (W06)
   - Trigger: Any readiness-impacting change after QA, legal, or analytics signoff.
   - Owner: Marketing owner with QA, Legal, and Analytics owners
   - Action: If customer-facing copy, claims, workflow descriptions, settings behavior, known-issues language, or analytics instrumentation changes after signoff, reopen affected QA, legal, and analytics readiness and log the reset.
   - Output: Late-change log and reopened readiness items
   - Evidence used: S005, S006, S011, S013
   - Exit criteria: Affected readiness domains are retested, reapproved, or recorded as yellow residual risk with mitigation before go/no-go.
7. **Go/No-Go Decision** (W07)
   - Trigger: Within 48 hours before launch for standard and major launches.
   - Owner: Launch owner
   - Action: Prepare immutable decision record showing launch, delay, scope reduction, or no-launch; all yellow items require residual-risk acceptance; red items block launch unless scope reduction removes the risk.
   - Output: Go/no-go decision record and residual-risk register
   - Evidence used: S001, S009, S018, S019, S021
   - Exit criteria: Decision record is complete; major-launch yellow risks have sponsor/delegated approval; standard-launch yellow risks have launch owner and affected functional-owner acceptance; red risks are resolved, removed from scope, or cause delay/no-launch.
8. **First-2-Hour Technical Health Check** (W08)
   - Trigger: First two hours after launch for major launches and standard launches with technical or analytics risk.
   - Owner: Engineering owner
   - Action: Engineering verifies rollout health, event stream, alerting, rollback readiness, and technical anomalies; unresolved analytics confidence uses the documented manual monitoring plan.
   - Output: Post-launch technical health note
   - Evidence used: S001, S009, S018, S019
   - Exit criteria: Technical health is recorded; severe issues trigger rollback, mitigation, or escalation using written criteria.
9. **First-24-Hour Support And Analytics Monitoring** (W09)
   - Trigger: First 24 hours after standard or major launch where support or analytics readiness applies.
   - Owner: Support owner and Analytics owner
   - Action: Support and analytics review ticket tags, known-issues language use, severity-one escalations, manual monitoring, dashboard confidence, and customer-impact signals.
   - Output: Post-launch monitoring notes
   - Evidence used: S007, S009, S021
   - Exit criteria: First-24-hour support/analytics outcomes are recorded; unresolved residual risks have next action and review time.
10. **One-Week Retro And Revision Proposal** (W10)
   - Trigger: One week after every standard or major launch.
   - Owner: Launch owner and mechanism owner
   - Action: Review late blockers, stale blockers, evidence gaps, accepted residual risks, copy resets, support escalations, analytics gaps, rollback ambiguity, and adoption burden; propose versioned mechanism revisions when triggers are met.
   - Output: Retro notes and revision log entry
   - Evidence used: S011, S013, S015, S018
   - Exit criteria: Retro notes are complete; mechanism changes are proposed with owner, metric, effective date, and simplification review.
11. **Quarterly Mechanism Calibration** (W11)
   - Trigger: Quarterly.
   - Owner: Mechanism owner
   - Action: Audit tier accuracy, downgrade decisions, split-launch patterns, evidence validity, repeated exceptions, residual-risk outcomes, metric trends, and template burden.
   - Output: Quarterly mechanism review and versioned change note
   - Evidence used: S002, S011, S017
   - Exit criteria: Rubric/template revisions are versioned; low-value controls are retired or simplified; repeated failures receive targeted controls.

## Roles And Decision Rights
- **Launch owner**
  - Responsibilities: Create and maintain readiness record.; Schedule required checkpoints by tier.; Ensure owner matrix, blocker register, evidence links, late-change log, and residual-risk register are current.; Copy material Slack, email, and meeting decisions into the record within one business day.; Escalate stale blockers after seven calendar days.
  - Decision rights: Propose launch tier at intake.; Approve minor path when all low-risk criteria are documented.; Accept standard-launch yellow residual risk only with affected functional-owner signoff, mitigation, monitoring owner, and review time.; Prepare go/no-go packet; cannot override a red item unless scope is reduced and recorded.
- **Product owner**
  - Responsibilities: Define customer impact, expected behavior, release-note scope, settings-change clarity, and residual-risk framing.; Confirm customer-facing promises match approved copy and support readiness.
  - Decision rights: Confirm tier rationale from customer-impact perspective.; Recommend launch, delay, or scope reduction.; Cannot unilaterally accept unresolved cross-functional risk for standard or major launches.
- **Engineering owner**
  - Responsibilities: Own rollout plan, monitoring plan, rollback execution, engineering escalation, technical health check, and rollback confirmation metric or manual fallback.; role_failover_note
  - Decision rights: Declare engineering rollout, monitoring, rollback, and first-2-hour technical health green/yellow/red.; Block green rollback status if invocation criteria, execution owner, drill/walkthrough evidence, or confirmation signal is missing.
- **QA owner**
  - Responsibilities: Own regression summary, open defects, retest triggers, and validation that product screens match approved customer-facing copy.; role_failover_note
  - Decision rights: Reopen QA readiness when product behavior, customer-facing copy, or analytics instrumentation changes after QA signoff.; Declare QA green only with regression/open-defect evidence tied to final version.
- **Support owner**
  - Responsibilities: Own support enablement, known-issues language, ticket tagging, first-24-hour escalation path, manual monitoring, and support observations after launch.; role_failover_note
  - Decision rights: Declare support green only when enablement, ticket tag, known-issues language, escalation path, and engineering triage owner are complete.; Require manual monitoring plan when analytics remains yellow.
- **Legal owner**
  - Responsibilities: Review customer-facing claims, data or settings language, and final copy version; record approval timestamp and scope.; role_failover_note
  - Decision rights: Approve legal readiness only for the recorded copy version.; Reopen legal readiness when approved customer-facing language changes.
- **Marketing owner**
  - Responsibilities: Own final launch copy, launch calendar, copy versioning, late-change notifications, and customer-communication consistency.; role_failover_note
  - Decision rights: Freeze reviewable customer-facing copy before one-week checkpoint.; Trigger reset review for post-signoff customer-facing copy changes.
- **Analytics owner**
  - Responsibilities: Own staging and production event validation, dashboard confidence, success metrics, rollback confirmation metric, and manual verification plan.; role_failover_note
  - Decision rights: Declare analytics green only with required production validation or approved exception.; Keep analytics yellow when production event mismatch, dashboard confidence, or rollback confirmation lag lacks mitigation.
- **Executive sponsor or delegated approver**
  - Responsibilities: Review major-launch residual risk and ensure business urgency, customer impact, mitigation, and monitoring are explicit.; role_failover_note
  - Decision rights: Accept major-launch yellow residual risk at go/no-go when mitigation, monitoring owner, functional-owner signoff, and review time are documented.; Cannot approve launch over red status unless scope is reduced to remove the red risk and the decision is recorded.
- **Mechanism owner**
  - Responsibilities: Maintain mechanism artifacts, run quarterly calibration, sample audits, track adoption burden, publish versioned changes, and remove low-value controls.; role_failover_note
  - Decision rights: Review tier downgrades and audit findings.; Revise rubric, templates, evidence standards, and sampling rules prospectively.; Does not become default launch approver.

## Artifact Specifications
- **Launch Tier Rubric**
  - Purpose: Classify every launch as minor, standard, or major using explicit criteria before launch planning closes.
  - Owner: Mechanism owner
  - Required fields: customer visibility; customer or data impact; rollback complexity; support dependency; legal dependency; analytics dependency; marketing/customer-communication reach; functional dependency breadth; executive visibility; tier decision; tier rationale; reviewer for downgrade
  - Update cadence: Reviewed quarterly and versioned prospectively.
- **Minor Launch Owner Note**
  - Purpose: Preserve a lightweight path for low-risk launches without forcing full cross-functional readiness workflow.
  - Owner: Launch owner
  - Required fields: launch owner; change summary; launch date; low-risk rationale; customer/data impact statement; rollback note; confirmation of no new legal/support/analytics dependency
  - Update cadence: Created once at intake; sampled quarterly.
- **Readiness Record**
  - Purpose: Single inspectable source of truth for standard and major launch readiness.
  - Owner: Launch owner
  - Required fields: launch tier; tier rationale; launch date; owner matrix; domain statuses; required evidence by domain; evidence links; approved exceptions; blocker register link; late-change log link; copy version; QA summary; legal approval; support runbook; analytics validation; rollback criteria; go/no-go decision; residual risks; post-launch observations; retro notes; revision log
  - Update cadence: Created at intake; updated at every checkpoint and within one business day of material decisions.
- **Owner Matrix**
  - Purpose: Ensure every readiness domain and customer-facing risk has an accountable owner and backup.
  - Owner: Launch owner
  - Required fields: domain; owner; backup; expected evidence; due date; escalation path
  - Update cadence: Set at intake; rechecked at each checkpoint.
- **Blocker Register**
  - Purpose: Track unresolved readiness gaps with aging, ownership, next action, and escalation.
  - Owner: Launch owner
  - Required fields: blocker id; domain; severity; owner; backup; opened_at; age_days; first_known_source; status; next_action; due_date; escalation_path; dependency; evidence_link; resolution note
  - Update cadence: Reviewed at two-week, one-week, and go/no-go checkpoints; stale blockers escalated after seven calendar days.
- **Late-Change Log**
  - Purpose: Make post-signoff customer-facing copy or instrumentation changes visible and trigger readiness resets.
  - Owner: Marketing owner with QA and Legal owners
  - Required fields: change id; changed artifact; previous version; new version; changed_by; timestamp; affected domains; QA reset required; legal reset required; analytics reset required; decision
  - Update cadence: Updated whenever customer-facing copy, claims, workflow description, settings behavior, known-issues language, or analytics instrumentation changes after signoff.
- **Residual-Risk Register**
  - Purpose: Separate accepted launch risk from unresolved blockers and make acceptance auditable.
  - Owner: Launch owner
  - Required fields: risk; affected customer/workflow; reason green is not possible; functional owner; approver; mitigation; monitoring signal; manual fallback; expiry or review time; decision timestamp; retro outcome
  - Update cadence: Created or updated at go/no-go; reviewed during 24-hour check and one-week retro.
- **Go/No-Go Decision Record**
  - Purpose: Capture immutable launch, delay, scope-reduce, or no-launch decision with evidence and residual-risk handling.
  - Owner: Launch owner
  - Required fields: decision; decision timestamp; attendees or reviewers; domain statuses; open blockers; accepted residual risks; approver; scope changes; launch conditions; post-launch monitoring plan
  - Update cadence: Completed within 48 hours before launch and locked after decision, with append-only corrections.
- **Post-Launch Monitoring Notes**
  - Purpose: Confirm first-2-hour technical health and first-24-hour support/analytics readiness outcomes.
  - Owner: Engineering owner, Support owner, and Analytics owner
  - Required fields: technical health result; event stream confirmation; dashboard confidence; support ticket volume; ticket tags used; severity-one escalations; manual monitoring results; rollback criteria status; follow-up owners
  - Update cadence: Engineering updates within two hours; support and analytics update within 24 hours.
- **Retro And Mechanism Revision Log**
  - Purpose: Convert repeated readiness failures into versioned mechanism changes without uncontrolled process growth.
  - Owner: Mechanism owner with launch owner
  - Required fields: retro date; misses; what worked; recurring gap category; proposed rule change; field deletion or simplification review; decision; owner; effective date; version
  - Update cadence: One week after each standard or major launch; mechanism owner reviews quarterly.

## Metric Definitions
- **Owner coverage**
  - Definition: Count readiness items with a named owner divided by total required readiness items for the launch tier.
  - Target signal: 100% for standard and major launches before one-week validation.
  - Gaming risk: Teams may create fewer readiness items or assign nominal owners without authority.
  - Inspection cadence: At intake, two-week checkpoint for major launches, one-week validation, and go/no-go.
- **Evidence coverage**
  - Definition: Count readiness items with a valid current evidence link or approved exception divided by total required readiness items.
  - Target signal: Rises before launch week; 100% or documented exceptions before go/no-go.
  - Gaming risk: Any link may be attached even if stale, draft, inaccessible, or irrelevant.
  - Inspection cadence: One-week validation, go/no-go, and quarterly evidence-validity audit.
- **Green-without-evidence count**
  - Definition: Count green items lacking a valid evidence link or approved exception.
  - Target signal: Zero for standard and major launches.
  - Gaming risk: Owners may mark green from self-attestation or old documents.
  - Inspection cadence: One-week validation, go/no-go, and quarterly audit.
- **Stale blocker count**
  - Definition: Count open blockers older than seven calendar days from first known discovery, regardless of source or later renaming.
  - Target signal: Declines before go/no-go; every stale blocker has escalation and next action.
  - Gaming risk: Teams may close/reopen blockers, rename them, or convert them to residual risks to reset age.
  - Inspection cadence: Two-week checkpoint, one-week validation, go/no-go, and retro.
- **Late blocker count**
  - Definition: Count blockers first discovered after the one-week checkpoint.
  - Target signal: Declines over successive launches.
  - Gaming risk: Teams may delay creating readiness records or under-scope required items until late.
  - Inspection cadence: Go/no-go and one-week retro.
- **Readiness-at-one-week**
  - Definition: Count required items green or explicitly accepted with mitigation by the one-week checkpoint divided by total required items.
  - Target signal: Improves without increase in poor-quality residual-risk acceptance.
  - Gaming risk: Yellow items may be prematurely accepted to improve the ratio.
  - Inspection cadence: One-week validation and quarterly mechanism review.
- **Production analytics confidence**
  - Definition: Count required production analytics events validated in production divided by total required production events.
  - Target signal: 100% before green analytics status, or yellow residual risk with manual monitoring plan.
  - Gaming risk: Teams may count staging validation or dashboard existence as production confidence.
  - Inspection cadence: One-week validation, go/no-go, two-hour technical health check, and 24-hour analytics review.
- **Post-QA copy reset count**
  - Definition: Count customer-facing copy changes after QA or legal signoff that reopen QA, legal, or analytics readiness.
  - Target signal: Visible resets when changes occur; trend down over time through better copy freeze discipline.
  - Gaming risk: Changes may be labeled minor to avoid reset rules.
  - Inspection cadence: One-week validation, go/no-go, and retro.
- **Rollback readiness**
  - Definition: Binary readiness score requiring written invocation criteria, execution owner, customer communication owner, drill or walkthrough evidence, and confirmation metric or manual fallback.
  - Target signal: Present before go/no-go for every standard or major launch.
  - Gaming risk: Teams may cite technical rollback capability without operational criteria or customer communication plan.
  - Inspection cadence: One-week validation and go/no-go; retro if rollback ambiguity appears.
- **Evidence validity rate**
  - Definition: Audited valid evidence links divided by audited evidence links.
  - Target signal: High and stable; failed audits trigger template or training revision.
  - Gaming risk: High evidence coverage may mask low evidence quality.
  - Inspection cadence: Quarterly audit with higher sampling for major launches and launches with residual-risk acceptance.

## Anti-Gaming Controls
- **Teams may downgrade or split launches to avoid evidence checkpoints.**
  - Control: Tier downgrades require written rationale, product-owner confirmation, and mechanism-steward or neutral release/program review.
  - Owner: Mechanism owner
  - Inspection method: Quarterly sample of downgrades and launches near tier thresholds; compare rationale against customer impact, dependency breadth, legal/support/analytics dependency, rollback complexity, and launch splitting signals.
- **Teams may mark items green with stale, vague, inaccessible, or irrelevant proof.**
  - Control: Green status is invalid without a current evidence link or approved exception.
  - Owner: Launch owner and mechanism owner
  - Inspection method: At one-week validation and go/no-go, readiness record flags green items lacking evidence; quarterly audit samples evidence freshness, relevance, and accessibility.
- **Material decisions may remain in informal channels and avoid auditability.**
  - Control: Slack, email, and meeting decisions are not operative until copied into the readiness record.
  - Owner: Launch owner
  - Inspection method: Go/no-go review checks that tier changes, residual-risk decisions, blocker closures, late-copy waivers, and scope changes have timestamped record entries.
- **Post-signoff copy changes can invalidate prior review without visible retest burden.**
  - Control: Late customer-facing copy changes automatically reopen affected QA and legal readiness.
  - Owner: Marketing owner, QA owner, and Legal owner
  - Inspection method: Late-change log compares copy version, QA signoff timestamp, legal approval timestamp, and launch copy version at one-week and go/no-go checkpoints.
- **Dashboard existence or staging checks may hide production event mismatches.**
  - Control: Production analytics cannot be green based only on staging validation.
  - Owner: Analytics owner
  - Inspection method: Analytics evidence must distinguish staging validation, production event validation, dashboard confidence, rollback confirmation metric, and manual monitoring fallback.
- **Support may appear ready while first-24-hour escalation remains ambiguous.**
  - Control: Support readiness cannot be green on documentation alone.
  - Owner: Support owner
  - Inspection method: Support domain requires enablement doc, ticket tag, known-issues language, first-24-hour escalation path, and engineering triage owner before green.
- **Yellow items may become a default bypass for unresolved work.**
  - Control: Residual-risk acceptance requires approver, functional owner, mitigation, monitoring signal, manual fallback where needed, expiry or review time, and retro outcome.
  - Owner: Launch owner and approver
  - Inspection method: Go/no-go packet rejects yellow acceptance entries missing required fields; retros review whether accepted risks expired, recurred, or caused post-launch impact.
- **Teams may reset blocker age or reclassify blockers to avoid stale-blocker escalation.**
  - Control: Blocker age is preserved from first known discovery, including Slack, email, meetings, bug trackers, or the readiness record.
  - Owner: Launch owner
  - Inspection method: Blocker register audit checks duplicate, renamed, closed/reopened, and converted residual-risk items for original opened_at date.
- **The process may become too heavy for low-risk releases or, conversely, hide higher-risk work in the minor lane.**
  - Control: Minor launch path is field-capped and sample-audited rather than meeting-gated.
  - Owner: Mechanism owner
  - Inspection method: Minor records are sampled quarterly for low-risk rationale, simple rollback note, and absence of hidden support/legal/analytics dependencies.

## Rollout Plan
1. **Setup** (1 week)
   - Actions: Create v1 tier rubric, readiness record template, blocker register, late-change log, residual-risk register, and go/no-go record.; Define valid evidence standards by domain.; Choose hosting locations in existing systems without duplicating canonical artifacts; records should link to source artifacts.
   - Exit criteria: Templates are usable, field-capped by tier, and each role can identify required evidence and decision rights.
2. **Pilot** (Next three standard/major launches or one quarter, whichever comes first)
   - Actions: Run one 30-minute training for launch owners and functional owners.; Pilot on the next three standard or major launches while keeping minor launches on the owner-note path.; Track preparation time, owner coverage, evidence coverage, stale blockers, late blockers, green-without-evidence, and owner feedback.
   - Exit criteria: Pilot records are complete enough to support go/no-go decisions and show whether fields improve readiness visibility.
3. **Calibration** (2 weeks after pilot)
   - Actions: Revise tier thresholds, evidence rules, and field set based on pilot metrics and retro feedback.; Remove or simplify fields that did not affect decisions.; Publish v1.1 templates and rubric with change note.
   - Exit criteria: Mechanism has calibrated thresholds, lower avoidable burden, and explicit audit checklist.
4. **Broad rollout** (Quarter after calibration)
   - Actions: Require intake classification for all customer-visible, support-impacting, legal-reviewable, analytics-impacting, rollback-relevant, and customer-facing documentation launches.; Apply standard and major cadence by tier; sample minor launches quarterly.; Publish quarterly mechanism metrics.
   - Exit criteria: 100% of in-scope launches are classified at intake; standard and major launches have go/no-go records; minor sampling is active.
5. **Operate and improve** (Ongoing quarterly)
   - Actions: Quarterly review of metrics, audits, repeated exceptions, residual-risk outcomes, and adoption burden.; Version rules prospectively and communicate changes to launch owners and functional owners.
   - Exit criteria: Late blockers, evidence-free green status, and rollback/support/analytics ambiguity trend down without expanding unnecessary burden.

## Inspection Plan
Inspection is tier-scaled. Minor launches receive no routine meeting gate; the mechanism owner samples them quarterly for correct tiering and low-risk rationale. Standard launches are inspected at intake, one-week readiness validation, go/no-go within 48 hours of launch, first-24-hour monitoring when support or analytics is relevant, and one-week retro. Major launches are inspected at intake, four-week evidence-plan checkpoint, two-week blocker review, one-week readiness validation, go/no-go within 48 hours, first-2-hour technical health check, first-24-hour support/analytics review, one-week retro, and quarterly mechanism calibration. Every inspection checks owner coverage, evidence coverage, stale blockers, late blockers, green-without-evidence, residual-risk quality, and reset compliance where applicable.

## Revision Plan
The mechanism owner maintains a versioned rubric, templates, audit checklist, and quarterly calibration review. Revisions are proposed from retros and audits, reviewed quarterly, applied prospectively, and paired with a simplification review so new controls do not only add burden. Revisions must name an owner, effective date, affected artifacts, expected behavior change, and metric to inspect after adoption.

## Revision Rules
- **Trigger:** The same evidence-quality failure appears twice in a quarter or any standard/major launch has green-without-evidence at go/no-go.
  - Review owner: Mechanism owner
  - Action: Add or tighten evidence rule for the affected domain; update template examples and owner training.
  - Record to update: Readiness Record and Launch Tier Rubric
- **Trigger:** Any blocker is older than seven days without next action, due date, and escalation path.
  - Review owner: Launch owner and mechanism owner
  - Action: Increase escalation depth for the affected blocker category and require retro review of why discovery or resolution was late.
  - Record to update: Blocker Register
- **Trigger:** A post-QA or post-legal customer-facing copy change does not reopen affected readiness before go/no-go.
  - Review owner: Marketing owner, QA owner, Legal owner, and mechanism owner
  - Action: Require reset rule clarification and add examples of readiness-impacting copy changes.
  - Record to update: Late-Change Log and Launch Tier Rubric
- **Trigger:** Analytics confidence remains yellow at go/no-go for two launches in a quarter or causes manual monitoring without prior plan.
  - Review owner: Analytics owner and mechanism owner
  - Action: Require production validation plan or explicit residual-risk path earlier in the workflow.
  - Record to update: Readiness Record and Analytics Evidence Standard
- **Trigger:** Rollback criteria, owner, customer communication path, or confirmation metric is missing at go/no-go.
  - Review owner: Engineering owner, Support owner, and mechanism owner
  - Action: Require rollback criteria and customer communication owner by the one-week checkpoint for affected tiers.
  - Record to update: Rollback Readiness section and Go/No-Go Decision Record
- **Trigger:** Audit finds a launch was downgraded incorrectly or split to avoid standard/major controls.
  - Review owner: Mechanism owner
  - Action: Review tier thresholds, downgrade approvals, and split-launch grouping rules; update rubric if ambiguity caused misclassification.
  - Record to update: Launch Tier Rubric
- **Trigger:** Owner feedback or audit data shows a field adds recurring work without improving readiness decisions or risk visibility.
  - Review owner: Mechanism owner
  - Action: Retire, merge, or simplify low-value fields that did not affect decisions during the pilot or two consecutive quarterly reviews.
  - Record to update: Templates and Artifact Specs
