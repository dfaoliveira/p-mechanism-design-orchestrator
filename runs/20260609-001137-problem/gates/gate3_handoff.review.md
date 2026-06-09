# Gate 3: Blueprint and Handoff

## What to check

- Is the blueprint actionable?
- Are inspection and revision paths clear?
- Are claim sources and risks visible?

## Phase outputs

# Blueprint

## Anti Gaming Controls
- **Item**: {"control": "Tier downgrades require written rationale, product-owner confirmation, and mechanism-steward or neutral release/program review.", "inspection_method": "Quarterly sample of downgrades and launches near tier thresholds; compare rationale against customer impact, dependency breadth, legal/support/analytics dependency, rollback complexity, and launch splitting signals.", "owner": "Mechanism owner", "risk": "Teams may downgrade or split launches to avoid evidence checkpoints."}
- **Item**: {"control": "Green status is invalid without a current evidence link or approved exception.", "inspection_method": "At one-week validation and go/no-go, readiness record flags green items lacking evidence; quarterly audit samples evidence freshness, relevance, and accessibility.", "owner": "Launch owner and mechanism owner", "risk": "Teams may mark items green with stale, vague, inaccessible, or irrelevant proof."}
- **Item**: {"control": "Slack, email, and meeting decisions are not operative until copied into the readiness record.", "inspection_method": "Go/no-go review checks that tier changes, residual-risk decisions, blocker closures, late-copy waivers, and scope changes have timestamped record entries.", "owner": "Launch owner", "risk": "Material decisions may remain in informal channels and avoid auditability."}
- **Item**: {"control": "Late customer-facing copy changes automatically reopen affected QA and legal readiness.", "inspection_method": "Late-change log compares copy version, QA signoff timestamp, legal approval timestamp, and launch copy version at one-week and go/no-go checkpoints.", "owner": "Marketing owner, QA owner, and Legal owner", "risk": "Post-signoff copy changes can invalidate prior review without visible retest burden."}
- **Item**: {"control": "Production analytics cannot be green based only on staging validation.", "inspection_method": "Analytics evidence must distinguish staging validation, production event validation, dashboard confidence, rollback confirmation metric, and manual monitoring fallback.", "owner": "Analytics owner", "risk": "Dashboard existence or staging checks may hide production event mismatches."}
- **Item**: {"control": "Support readiness cannot be green on documentation alone.", "inspection_method": "Support domain requires enablement doc, ticket tag, known-issues language, first-24-hour escalation path, and engineering triage owner before green.", "owner": "Support owner", "risk": "Support may appear ready while first-24-hour escalation remains ambiguous."}
- **Item**: {"control": "Residual-risk acceptance requires approver, functional owner, mitigation, monitoring signal, manual fallback where needed, expiry or review time, and retro outcome.", "inspection_method": "Go/no-go packet rejects yellow acceptance entries missing required fields; retros review whether accepted risks expired, recurred, or caused post-launch impact.", "owner": "Launch owner and approver", "risk": "Yellow items may become a default bypass for unresolved work."}
- **Item**: {"control": "Blocker age is preserved from first known discovery, including Slack, email, meetings, bug trackers, or the readiness record.", "inspection_method": "Blocker register audit checks duplicate, renamed, closed/reopened, and converted residual-risk items for original opened_at date.", "owner": "Launch owner", "risk": "Teams may reset blocker age or reclassify blockers to avoid stale-blocker escalation."}
- **Item**: {"control": "Minor launch path is field-capped and sample-audited rather than meeting-gated.", "inspection_method": "Minor records are sampled quarterly for low-risk rationale, simple rollback note, and absence of hidden support/legal/analytics dependencies.", "owner": "Mechanism owner", "risk": "The process may become too heavy for low-risk releases or, conversely, hide higher-risk work in the minor lane."}

## Artifact Specs
- **Item**: {"artifact": "Launch Tier Rubric", "owner": "Mechanism owner", "purpose": "Classify every launch as minor, standard, or major using explicit criteria before launch planning closes.", "required_fields": ["customer visibility", "customer or data impact", "rollback complexity", "support dependency", "legal dependency", "analytics dependency", "marketing/customer-communication reach", "functional dependency breadth", "executive visibility", "tier decision", "tier rationale", "reviewer for downgrade"], "update_cadence": "Reviewed quarterly and versioned prospectively."}
- **Item**: {"artifact": "Minor Launch Owner Note", "owner": "Launch owner", "purpose": "Preserve a lightweight path for low-risk launches without forcing full cross-functional readiness workflow.", "required_fields": ["launch owner", "change summary", "launch date", "low-risk rationale", "customer/data impact statement", "rollback note", "confirmation of no new legal/support/analytics dependency"], "update_cadence": "Created once at intake; sampled quarterly."}
- **Item**: {"artifact": "Readiness Record", "owner": "Launch owner", "purpose": "Single inspectable source of truth for standard and major launch readiness.", "required_fields": ["launch tier", "tier rationale", "launch date", "owner matrix", "domain statuses", "required evidence by domain", "evidence links", "approved exceptions", "blocker register link", "late-change log link", "copy version", "QA summary", "legal approval", "support runbook", "analytics validation", "rollback criteria", "go/no-go decision", "residual risks", "post-launch observations", "retro notes", "revision log"], "update_cadence": "Created at intake; updated at every checkpoint and within one business day of material decisions."}
- **Item**: {"artifact": "Owner Matrix", "owner": "Launch owner", "purpose": "Ensure every readiness domain and customer-facing risk has an accountable owner and backup.", "required_fields": ["domain", "owner", "backup", "expected evidence", "due date", "escalation path"], "update_cadence": "Set at intake; rechecked at each checkpoint."}
- **Item**: {"artifact": "Blocker Register", "owner": "Launch owner", "purpose": "Track unresolved readiness gaps with aging, ownership, next action, and escalation.", "required_fields": ["blocker id", "domain", "severity", "owner", "backup", "opened_at", "age_days", "first_known_source", "status", "next_action", "due_date", "escalation_path", "dependency", "evidence_link", "resolution note"], "update_cadence": "Reviewed at two-week, one-week, and go/no-go checkpoints; stale blockers escalated after seven calendar days."}
- **Item**: {"artifact": "Late-Change Log", "owner": "Marketing owner with QA and Legal owners", "purpose": "Make post-signoff customer-facing copy or instrumentation changes visible and trigger readiness resets.", "required_fields": ["change id", "changed artifact", "previous version", "new version", "changed_by", "timestamp", "affected domains", "QA reset required", "legal reset required", "analytics reset required", "decision"], "update_cadence": "Updated whenever customer-facing copy, claims, workflow description, settings behavior, known-issues language, or analytics instrumentation changes after signoff."}
- **Item**: {"artifact": "Residual-Risk Register", "owner": "Launch owner", "purpose": "Separate accepted launch risk from unresolved blockers and make acceptance auditable.", "required_fields": ["risk", "affected customer/workflow", "reason green is not possible", "functional owner", "approver", "mitigation", "monitoring signal", "manual fallback", "expiry or review time", "decision timestamp", "retro outcome"], "update_cadence": "Created or updated at go/no-go; reviewed during 24-hour check and one-week retro."}
- **Item**: {"artifact": "Go/No-Go Decision Record", "owner": "Launch owner", "purpose": "Capture immutable launch, delay, scope-reduce, or no-launch decision with evidence and residual-risk handling.", "required_fields": ["decision", "decision timestamp", "attendees or reviewers", "domain statuses", "open blockers", "accepted residual risks", "approver", "scope changes", "launch conditions", "post-launch monitoring plan"], "update_cadence": "Completed within 48 hours before launch and locked after decision, with append-only corrections."}
- **Item**: {"artifact": "Post-Launch Monitoring Notes", "owner": "Engineering owner, Support owner, and Analytics owner", "purpose": "Confirm first-2-hour technical health and first-24-hour support/analytics readiness outcomes.", "required_fields": ["technical health result", "event stream confirmation", "dashboard confidence", "support ticket volume", "ticket tags used", "severity-one escalations", "manual monitoring results", "rollback criteria status", "follow-up owners"], "update_cadence": "Engineering updates within two hours; support and analytics update within 24 hours."}
- **Item**: {"artifact": "Retro And Mechanism Revision Log", "owner": "Mechanism owner with launch owner", "purpose": "Convert repeated readiness failures into versioned mechanism changes without uncontrolled process growth.", "required_fields": ["retro date", "misses", "what worked", "recurring gap category", "proposed rule change", "field deletion or simplification review", "decision", "owner", "effective date", "version"], "update_cadence": "One week after each standard or major launch; mechanism owner reviews quarterly."}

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

## Chosen Mechanism
Tiered Evidence-Backed Launch Readiness Operating Mechanism: every relevant launch enters intake, is classified as minor, standard, or major, and receives evidence and inspection proportional to risk. Minor launches use a capped owner note and audit sampling. Standard launches use a compact readiness record with one-week validation, go/no-go, and relevant 24-hour monitoring. Major launches use full cross-functional checkpoints, evidence-backed readiness, explicit residual-risk acceptance, and post-launch revision.

## Claims
- **C001**: {"claim": "A tiered path is needed because major customer-visible launches can span UI, documentation, support workflows, marketing copy, analytics, rollback communications, legal review, and customer communications.", "claim_id": "C001", "source_ids": ["S010", "S012"]}
- **C002**: {"claim": "A lightweight minor path is necessary so low-risk documentation-only or internal changes do not inherit full launch governance burden.", "claim_id": "C002", "source_ids": ["S008", "S010", "S015"]}
- **C003**: {"claim": "Readiness risks have appeared in meetings, Slack, and partial records, so the mechanism needs one inspectable readiness record with owners, blocker age, and evidence links.", "claim_id": "C003", "source_ids": ["S014", "S015", "S019", "S020", "S021"]}
- **C004**: {"claim": "Named domain owners and backups reduce unowned customer-facing risk and clarify accountability across engineering, QA, support, legal, marketing, and analytics.", "claim_id": "C004", "source_ids": ["S011", "S016", "S020"]}
- **C005**: {"claim": "Blockers need age, next action, owner, status, and escalation controls because unresolved items persisted across checkpoints.", "claim_id": "C005", "source_ids": ["S002", "S003", "S014", "S017"]}
- **C006**: {"claim": "Green readiness status is unreliable without evidence links or accepted exceptions.", "claim_id": "C006", "source_ids": ["S002", "S011", "S017"]}
- **C007**: {"claim": "Analytics readiness needs production validation or explicit residual-risk handling, not staging validation alone.", "claim_id": "C007", "source_ids": ["S001", "S003", "S009", "S013", "S017", "S019"]}
- **C008**: {"claim": "Late customer-facing copy changes can invalidate QA and legal review, so they should reset affected readiness domains.", "claim_id": "C008", "source_ids": ["S005", "S006", "S011", "S013", "S014"]}
- **C009**: {"claim": "Support readiness requires enablement, known-issues language, ticket tagging, first-24-hour escalation path, and an engineering triage owner.", "claim_id": "C009", "source_ids": ["S002", "S004", "S007", "S014", "S021"]}
- **C010**: {"claim": "Rollback readiness requires invocation criteria, execution owner, customer communication path, drill or walkthrough evidence, and metric or manual confirmation.", "claim_id": "C010", "source_ids": ["S001", "S002", "S014", "S018", "S020"]}
- **C011**: {"claim": "Residual launch risk can be accepted only if the decision records approver, mitigation, monitoring owner, and review window.", "claim_id": "C011", "source_ids": ["S001", "S009", "S019", "S021"]}
- **C012**: {"claim": "Post-launch retrospectives should revise the mechanism when recurring gaps appear, especially analytics confidence, missing evidence, blocker aging, late copy changes, and rollback ambiguity.", "claim_id": "C012", "source_ids": ["S011", "S013", "S015", "S018"]}

## Inspection Plan
Inspection is tier-scaled. Minor launches receive no routine meeting gate; the mechanism owner samples them quarterly for correct tiering and low-risk rationale. Standard launches are inspected at intake, one-week readiness validation, go/no-go within 48 hours of launch, first-24-hour monitoring when support or analytics is relevant, and one-week retro. Major launches are inspected at intake, four-week evidence-plan checkpoint, two-week blocker review, one-week readiness validation, go/no-go within 48 hours, first-2-hour technical health check, first-24-hour support/analytics review, one-week retro, and quarterly mechanism calibration. Every inspection checks owner coverage, evidence coverage, stale blockers, late blockers, green-without-evidence, residual-risk quality, and reset compliance where applicable.

## Metric Definitions
- **Item**: {"definition": "Count readiness items with a named owner divided by total required readiness items for the launch tier.", "gaming_risk": "Teams may create fewer readiness items or assign nominal owners without authority.", "inspection_cadence": "At intake, two-week checkpoint for major launches, one-week validation, and go/no-go.", "metric": "Owner coverage", "target_signal": "100% for standard and major launches before one-week validation."}
- **Item**: {"definition": "Count readiness items with a valid current evidence link or approved exception divided by total required readiness items.", "gaming_risk": "Any link may be attached even if stale, draft, inaccessible, or irrelevant.", "inspection_cadence": "One-week validation, go/no-go, and quarterly evidence-validity audit.", "metric": "Evidence coverage", "target_signal": "Rises before launch week; 100% or documented exceptions before go/no-go."}
- **Item**: {"definition": "Count green items lacking a valid evidence link or approved exception.", "gaming_risk": "Owners may mark green from self-attestation or old documents.", "inspection_cadence": "One-week validation, go/no-go, and quarterly audit.", "metric": "Green-without-evidence count", "target_signal": "Zero for standard and major launches."}
- **Item**: {"definition": "Count open blockers older than seven calendar days from first known discovery, regardless of source or later renaming.", "gaming_risk": "Teams may close/reopen blockers, rename them, or convert them to residual risks to reset age.", "inspection_cadence": "Two-week checkpoint, one-week validation, go/no-go, and retro.", "metric": "Stale blocker count", "target_signal": "Declines before go/no-go; every stale blocker has escalation and next action."}
- **Item**: {"definition": "Count blockers first discovered after the one-week checkpoint.", "gaming_risk": "Teams may delay creating readiness records or under-scope required items until late.", "inspection_cadence": "Go/no-go and one-week retro.", "metric": "Late blocker count", "target_signal": "Declines over successive launches."}
- **Item**: {"definition": "Count required items green or explicitly accepted with mitigation by the one-week checkpoint divided by total required items.", "gaming_risk": "Yellow items may be prematurely accepted to improve the ratio.", "inspection_cadence": "One-week validation and quarterly mechanism review.", "metric": "Readiness-at-one-week", "target_signal": "Improves without increase in poor-quality residual-risk acceptance."}
- **Item**: {"definition": "Count required production analytics events validated in production divided by total required production events.", "gaming_risk": "Teams may count staging validation or dashboard existence as production confidence.", "inspection_cadence": "One-week validation, go/no-go, two-hour technical health check, and 24-hour analytics review.", "metric": "Production analytics confidence", "target_signal": "100% before green analytics status, or yellow residual risk with manual monitoring plan."}
- **Item**: {"definition": "Count customer-facing copy changes after QA or legal signoff that reopen QA, legal, or analytics readiness.", "gaming_risk": "Changes may be labeled minor to avoid reset rules.", "inspection_cadence": "One-week validation, go/no-go, and retro.", "metric": "Post-QA copy reset count", "target_signal": "Visible resets when changes occur; trend down over time through better copy freeze discipline."}
- **Item**: {"definition": "Binary readiness score requiring written invocation criteria, execution owner, customer communication owner, drill or walkthrough evidence, and confirmation metric or manual fallback.", "gaming_risk": "Teams may cite technical rollback capability without operational criteria or customer communication plan.", "inspection_cadence": "One-week validation and go/no-go; retro if rollback ambiguity appears.", "metric": "Rollback readiness", "target_signal": "Present before go/no-go for every standard or major launch."}
- **Item**: {"definition": "Audited valid evidence links divided by audited evidence links.", "gaming_risk": "High evidence coverage may mask low evidence quality.", "inspection_cadence": "Quarterly audit with higher sampling for major launches and launches with residual-risk acceptance.", "metric": "Evidence validity rate", "target_signal": "High and stable; failed audits trigger template or training revision."}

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

## Purpose
Make cross-functional launch readiness visible before launch week through a recurring, evidence-backed, tiered operating mechanism that clarifies decision rights, exposes blockers early, preserves a lightweight path for low-risk launches, and prevents readiness from becoming performative paperwork.

## Revision Plan
The mechanism owner maintains a versioned rubric, templates, audit checklist, and quarterly calibration review. Revisions are proposed from retros and audits, reviewed quarterly, applied prospectively, and paired with a simplification review so new controls do not only add burden. Revisions must name an owner, effective date, affected artifacts, expected behavior change, and metric to inspect after adoption.

## Revision Rules
- **Item**: {"action": "Add or tighten evidence rule for the affected domain; update template examples and owner training.", "record_to_update": "Readiness Record and Launch Tier Rubric", "review_owner": "Mechanism owner", "trigger": "The same evidence-quality failure appears twice in a quarter or any standard/major launch has green-without-evidence at go/no-go."}
- **Item**: {"action": "Increase escalation depth for the affected blocker category and require retro review of why discovery or resolution was late.", "record_to_update": "Blocker Register", "review_owner": "Launch owner and mechanism owner", "trigger": "Any blocker is older than seven days without next action, due date, and escalation path."}
- **Item**: {"action": "Require reset rule clarification and add examples of readiness-impacting copy changes.", "record_to_update": "Late-Change Log and Launch Tier Rubric", "review_owner": "Marketing owner, QA owner, Legal owner, and mechanism owner", "trigger": "A post-QA or post-legal customer-facing copy change does not reopen affected readiness before go/no-go."}
- **Item**: {"action": "Require production validation plan or explicit residual-risk path earlier in the workflow.", "record_to_update": "Readiness Record and Analytics Evidence Standard", "review_owner": "Analytics owner and mechanism owner", "trigger": "Analytics confidence remains yellow at go/no-go for two launches in a quarter or causes manual monitoring without prior plan."}
- **Item**: {"action": "Require rollback criteria and customer communication owner by the one-week checkpoint for affected tiers.", "record_to_update": "Rollback Readiness section and Go/No-Go Decision Record", "review_owner": "Engineering owner, Support owner, and mechanism owner", "trigger": "Rollback criteria, owner, customer communication path, or confirmation metric is missing at go/no-go."}
- **Item**: {"action": "Review tier thresholds, downgrade approvals, and split-launch grouping rules; update rubric if ambiguity caused misclassification.", "record_to_update": "Launch Tier Rubric", "review_owner": "Mechanism owner", "trigger": "Audit finds a launch was downgraded incorrectly or split to avoid standard/major controls."}
- **Item**: {"action": "Retire, merge, or simplify low-value fields that did not affect decisions during the pilot or two consecutive quarterly reviews.", "record_to_update": "Templates and Artifact Specs", "review_owner": "Mechanism owner", "trigger": "Owner feedback or audit data shows a field adds recurring work without improving readiness decisions or risk visibility."}

## Risks
- Adoption burden may be too high if standard launches inherit the full major-launch artifact surface.
- Tier thresholds remain partly judgment-based and can be disputed until calibrated with real launch volume.
- Evidence link hygiene can become costly if source systems are fragmented or access permissions are inconsistent.
- Residual-risk acceptance may normalize yellow launches unless expiry, monitoring, and retro outcomes are enforced.
- Audit sampling can miss misclassified minor launches or weak standard-launch evidence.
- Executives may become default approvers if decision rights for standard launch yellow items are not protected.
- The mechanism may improve visibility without reducing total launch effort unless pilot metrics show fewer late blockers and clearer go/no-go decisions.

## Roles
- **Item**: {"decision_rights": ["Propose launch tier at intake.", "Approve minor path when all low-risk criteria are documented.", "Accept standard-launch yellow residual risk only with affected functional-owner signoff, mitigation, monitoring owner, and review time.", "Prepare go/no-go packet; cannot override a red item unless scope is reduced and recorded."], "responsibilities": ["Create and maintain readiness record.", "Schedule required checkpoints by tier.", "Ensure owner matrix, blocker register, evidence links, late-change log, and residual-risk register are current.", "Copy material Slack, email, and meeting decisions into the record within one business day.", "Escalate stale blockers after seven calendar days."], "role": "Launch owner"}
- **Item**: {"decision_rights": ["Confirm tier rationale from customer-impact perspective.", "Recommend launch, delay, or scope reduction.", "Cannot unilaterally accept unresolved cross-functional risk for standard or major launches."], "responsibilities": ["Define customer impact, expected behavior, release-note scope, settings-change clarity, and residual-risk framing.", "Confirm customer-facing promises match approved copy and support readiness."], "role": "Product owner"}
- **Item**: {"decision_rights": ["Declare engineering rollout, monitoring, rollback, and first-2-hour technical health green/yellow/red.", "Block green rollback status if invocation criteria, execution owner, drill/walkthrough evidence, or confirmation signal is missing."], "responsibilities": ["Own rollout plan, monitoring plan, rollback execution, engineering escalation, technical health check, and rollback confirmation metric or manual fallback.", "role_failover_note"], "role": "Engineering owner"}
- **Item**: {"decision_rights": ["Reopen QA readiness when product behavior, customer-facing copy, or analytics instrumentation changes after QA signoff.", "Declare QA green only with regression/open-defect evidence tied to final version."], "responsibilities": ["Own regression summary, open defects, retest triggers, and validation that product screens match approved customer-facing copy.", "role_failover_note"], "role": "QA owner"}
- **Item**: {"decision_rights": ["Declare support green only when enablement, ticket tag, known-issues language, escalation path, and engineering triage owner are complete.", "Require manual monitoring plan when analytics remains yellow."], "responsibilities": ["Own support enablement, known-issues language, ticket tagging, first-24-hour escalation path, manual monitoring, and support observations after launch.", "role_failover_note"], "role": "Support owner"}
- **Item**: {"decision_rights": ["Approve legal readiness only for the recorded copy version.", "Reopen legal readiness when approved customer-facing language changes."], "responsibilities": ["Review customer-facing claims, data or settings language, and final copy version; record approval timestamp and scope.", "role_failover_note"], "role": "Legal owner"}
- **Item**: {"decision_rights": ["Freeze reviewable customer-facing copy before one-week checkpoint.", "Trigger reset review for post-signoff customer-facing copy changes."], "responsibilities": ["Own final launch copy, launch calendar, copy versioning, late-change notifications, and customer-communication consistency.", "role_failover_note"], "role": "Marketing owner"}
- **Item**: {"decision_rights": ["Declare analytics green only with required production validation or approved exception.", "Keep analytics yellow when production event mismatch, dashboard confidence, or rollback confirmation lag lacks mitigation."], "responsibilities": ["Own staging and production event validation, dashboard confidence, success metrics, rollback confirmation metric, and manual verification plan.", "role_failover_note"], "role": "Analytics owner"}
- **Item**: {"decision_rights": ["Accept major-launch yellow residual risk at go/no-go when mitigation, monitoring owner, functional-owner signoff, and review time are documented.", "Cannot approve launch over red status unless scope is reduced to remove the red risk and the decision is recorded."], "responsibilities": ["Review major-launch residual risk and ensure business urgency, customer impact, mitigation, and monitoring are explicit.", "role_failover_note"], "role": "Executive sponsor or delegated approver"}
- **Item**: {"decision_rights": ["Review tier downgrades and audit findings.", "Revise rubric, templates, evidence standards, and sampling rules prospectively.", "Does not become default launch approver."], "responsibilities": ["Maintain mechanism artifacts, run quarterly calibration, sample audits, track adoption burden, publish versioned changes, and remove low-value controls.", "role_failover_note"], "role": "Mechanism owner"}

## Rollout Plan
- **Item**: {"actions": ["Create v1 tier rubric, readiness record template, blocker register, late-change log, residual-risk register, and go/no-go record.", "Define valid evidence standards by domain.", "Choose hosting locations in existing systems without duplicating canonical artifacts; records should link to source artifacts."], "duration": "1 week", "exit_criteria": "Templates are usable, field-capped by tier, and each role can identify required evidence and decision rights.", "phase": "Setup"}
- **Item**: {"actions": ["Run one 30-minute training for launch owners and functional owners.", "Pilot on the next three standard or major launches while keeping minor launches on the owner-note path.", "Track preparation time, owner coverage, evidence coverage, stale blockers, late blockers, green-without-evidence, and owner feedback."], "duration": "Next three standard/major launches or one quarter, whichever comes first", "exit_criteria": "Pilot records are complete enough to support go/no-go decisions and show whether fields improve readiness visibility.", "phase": "Pilot"}
- **Item**: {"actions": ["Revise tier thresholds, evidence rules, and field set based on pilot metrics and retro feedback.", "Remove or simplify fields that did not affect decisions.", "Publish v1.1 templates and rubric with change note."], "duration": "2 weeks after pilot", "exit_criteria": "Mechanism has calibrated thresholds, lower avoidable burden, and explicit audit checklist.", "phase": "Calibration"}
- **Item**: {"actions": ["Require intake classification for all customer-visible, support-impacting, legal-reviewable, analytics-impacting, rollback-relevant, and customer-facing documentation launches.", "Apply standard and major cadence by tier; sample minor launches quarterly.", "Publish quarterly mechanism metrics."], "duration": "Quarter after calibration", "exit_criteria": "100% of in-scope launches are classified at intake; standard and major launches have go/no-go records; minor sampling is active.", "phase": "Broad rollout"}
- **Item**: {"actions": ["Quarterly review of metrics, audits, repeated exceptions, residual-risk outcomes, and adoption burden.", "Version rules prospectively and communicate changes to launch owners and functional owners."], "duration": "Ongoing quarterly", "exit_criteria": "Late blockers, evidence-free green status, and rollback/support/analytics ambiguity trend down without expanding unnecessary burden.", "phase": "Operate and improve"}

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

## Title
Tiered Evidence-Backed Launch Readiness Mechanism

## Trigger Conditions
- Any customer-visible product release before launch planning closes.
- Any documentation update that creates or changes customer-facing claims.
- Any change expected to affect support workflows, ticket handling, known-issues language, or first-24-hour escalation.
- Any release requiring legal review of customer-facing language, data handling, settings behavior, or claims.
- Any analytics-impacting release where success metrics, production events, dashboards, or rollback confirmation metrics are needed.
- Any rollback-relevant feature where technical rollback, customer communication, or metric confirmation must be defined.
- Any marketing or customer-communication launch with copy that must remain aligned to product behavior and QA/legal review.
- Any proposed tier downgrade or split release that may reduce readiness obligations.

## Workflow Steps
- **Launch Intake And Tiering**: {"action": "Launch owner creates or updates launch intake, proposes minor/standard/major tier, documents customer impact, dependency breadth, rollback complexity, legal/support/analytics needs, and launch date.", "evidence_used": ["S008", "S010", "S012", "S015"], "exit_criteria": "Tier is recorded with rationale; minor path is allowed only when low-risk criteria are documented; standard/major launches proceed to readiness record creation.", "name": "Launch Intake And Tiering", "output": "Tiered launch intake record", "owner": "Launch owner", "step_id": "W01", "trigger": "Before launch planning closes for every in-scope launch."}
- **Readiness Record Setup**: {"action": "For standard and major launches, create readiness record, assign domain owners and backups, define required evidence by domain, and record escalation paths.", "evidence_used": ["S011", "S016", "S020"], "exit_criteria": "Every required readiness item has owner, backup, due date, evidence expectation, and escalation path.", "name": "Readiness Record Setup", "output": "Readiness record and owner matrix", "owner": "Launch owner", "step_id": "W02", "trigger": "Immediately after standard or major tier classification."}
- **Major Four-Week Evidence Plan**: {"action": "Major-launch owners confirm evidence plan, copy-review timeline, analytics validation plan, rollback criteria draft, support enablement plan, and unresolved dependencies.", "evidence_used": ["S012", "S014", "S016", "S020"], "exit_criteria": "All major-launch domains have evidence plan; missing evidence or owner gaps become blockers with due dates.", "name": "Major Four-Week Evidence Plan", "output": "Updated readiness record and initial blocker register", "owner": "Launch owner", "step_id": "W03", "trigger": "Four weeks before launch for major launches."}
- **Two-Week Blocker Review**: {"action": "Review blocker register for owner, age, status, next action, due date, dependency, and escalation; escalate blockers older than seven days.", "evidence_used": ["S002", "S003", "S014", "S017"], "exit_criteria": "No open blocker lacks owner, next action, due date, or escalation path; stale blockers are escalated.", "name": "Two-Week Blocker Review", "output": "Aged blocker register", "owner": "Launch owner", "step_id": "W04", "trigger": "Two weeks before launch for major launches and for standard launches with open blockers."}
- **One-Week Readiness Validation**: {"action": "Freeze reviewable customer-facing copy, validate QA/legal against recorded copy version, confirm support escalation path, distinguish staging from production analytics validation, and confirm rollback criteria are written.", "evidence_used": ["S001", "S005", "S006", "S007", "S013", "S014", "S018"], "exit_criteria": "Copy version is recorded; late changes route through reset rules; support, analytics, rollback, QA, and legal statuses are green or yellow with explicit mitigation plan.", "name": "One-Week Readiness Validation", "output": "Validated readiness record and late-change log", "owner": "Launch owner with functional owners", "step_id": "W05", "trigger": "One week before launch for standard and major launches."}
- **Late-Change Reset**: {"action": "If customer-facing copy, claims, workflow descriptions, settings behavior, known-issues language, or analytics instrumentation changes after signoff, reopen affected QA, legal, and analytics readiness and log the reset.", "evidence_used": ["S005", "S006", "S011", "S013"], "exit_criteria": "Affected readiness domains are retested, reapproved, or recorded as yellow residual risk with mitigation before go/no-go.", "name": "Late-Change Reset", "output": "Late-change log and reopened readiness items", "owner": "Marketing owner with QA, Legal, and Analytics owners", "step_id": "W06", "trigger": "Any readiness-impacting change after QA, legal, or analytics signoff."}
- **Go/No-Go Decision**: {"action": "Prepare immutable decision record showing launch, delay, scope reduction, or no-launch; all yellow items require residual-risk acceptance; red items block launch unless scope reduction removes the risk.", "evidence_used": ["S001", "S009", "S018", "S019", "S021"], "exit_criteria": "Decision record is complete; major-launch yellow risks have sponsor/delegated approval; standard-launch yellow risks have launch owner and affected functional-owner acceptance; red risks are resolved, removed from scope, or cause delay/no-launch.", "name": "Go/No-Go Decision", "output": "Go/no-go decision record and residual-risk register", "owner": "Launch owner", "step_id": "W07", "trigger": "Within 48 hours before launch for standard and major launches."}
- **First-2-Hour Technical Health Check**: {"action": "Engineering verifies rollout health, event stream, alerting, rollback readiness, and technical anomalies; unresolved analytics confidence uses the documented manual monitoring plan.", "evidence_used": ["S001", "S009", "S018", "S019"], "exit_criteria": "Technical health is recorded; severe issues trigger rollback, mitigation, or escalation using written criteria.", "name": "First-2-Hour Technical Health Check", "output": "Post-launch technical health note", "owner": "Engineering owner", "step_id": "W08", "trigger": "First two hours after launch for major launches and standard launches with technical or analytics risk."}
- **First-24-Hour Support And Analytics Monitoring**: {"action": "Support and analytics review ticket tags, known-issues language use, severity-one escalations, manual monitoring, dashboard confidence, and customer-impact signals.", "evidence_used": ["S007", "S009", "S021"], "exit_criteria": "First-24-hour support/analytics outcomes are recorded; unresolved residual risks have next action and review time.", "name": "First-24-Hour Support And Analytics Monitoring", "output": "Post-launch monitoring notes", "owner": "Support owner and Analytics owner", "step_id": "W09", "trigger": "First 24 hours after standard or major launch where support or analytics readiness applies."}
- **One-Week Retro And Revision Proposal**: {"action": "Review late blockers, stale blockers, evidence gaps, accepted residual risks, copy resets, support escalations, analytics gaps, rollback ambiguity, and adoption burden; propose versioned mechanism revisions when triggers are met.", "evidence_used": ["S011", "S013", "S015", "S018"], "exit_criteria": "Retro notes are complete; mechanism changes are proposed with owner, metric, effective date, and simplification review.", "name": "One-Week Retro And Revision Proposal", "output": "Retro notes and revision log entry", "owner": "Launch owner and mechanism owner", "step_id": "W10", "trigger": "One week after every standard or major launch."}
- **Quarterly Mechanism Calibration**: {"action": "Audit tier accuracy, downgrade decisions, split-launch patterns, evidence validity, repeated exceptions, residual-risk outcomes, metric trends, and template burden.", "evidence_used": ["S002", "S011", "S017"], "exit_criteria": "Rubric/template revisions are versioned; low-value controls are retired or simplified; repeated failures receive targeted controls.", "name": "Quarterly Mechanism Calibration", "output": "Quarterly mechanism review and versioned change note", "owner": "Mechanism owner", "step_id": "W11", "trigger": "Quarterly."}


# Red Team

## Bureaucracy Risks
- The recommended option has a large artifact surface area; if every standard launch must fill tier rationale, owner matrix, blocker register, late-change log, copy version, QA summary, legal approval, support runbook, analytics validation, rollback criteria, go/no-go record, residual risks, monitoring notes, retro notes, and revision log, teams may optimize for form completion instead of earlier risk removal.
- Inspection cadence can become meeting-heavy: intake, two-week, one-week, go/no-go, two-hour, 24-hour, retro, and quarterly review are defensible for major launches, but excessive if copied unchanged onto routine standard launches.
- The minor path is stated but not protected strongly enough; without strict field limits and audit-only inspection, low-risk launches may get pulled into the full readiness lane by nervous reviewers.
- Evidence requirements may create duplicative reporting if teams must paste the same QA, support, analytics, and legal artifacts into a new record instead of linking canonical source artifacts.
- Quarterly mechanism review can become governance theater if it reviews template compliance but not whether late blockers, green-without-evidence, rollback ambiguity, support escalation misses, and post-QA resets actually declined.
- Decision rights may creep upward: executive sponsor acceptance is appropriate for major-launch yellow risk, but teams may start escalating ordinary standard-launch yellows to executives to avoid accountability.
- Revision rules may accrete fields after every incident, increasing burden without retiring low-value controls.

## Gaming Risks
- Teams can downgrade launch tier by framing customer-visible impact, rollback complexity, or dependency breadth narrowly, especially where exact thresholds remain undefined.
- Teams can split one launch into multiple minor or standard releases while preserving the same customer promise, rollout window, analytics dependency, or support burden.
- Owners can mark items green using stale evidence links, screenshots, draft docs, or staging-only proof that does not validate production readiness.
- Evidence coverage can be gamed by attaching any link, even if it is not current, not approved, or not relevant to the readiness item.
- Late blockers can be hidden by delaying creation of readiness items until launch week, reclassifying blockers as residual risks, or closing and reopening blockers to reset age.
- Residual-risk acceptance can become the default path for unresolved yellow items if approvers are rewarded for launch speed and not held to expiry, mitigation, and review outcomes.
- Slack or email decisions can remain operational while the readiness record is updated after the fact, weakening the intended audit trail.
- Analytics readiness can be gamed by reporting dashboard existence or staging validation while production event names, success metrics, and rollback confirmation remain yellow.
- Support readiness can be gamed by linking an enablement doc while ticket tagging, known-issues language, first-24-hour escalation, and engineering triage ownership remain incomplete.
- Marketing can avoid reset rules by labeling post-QA changes as minor wording changes even when they alter customer expectations or tested workflows.
- Metrics can be managed locally: owner coverage and evidence coverage may improve while actual readiness quality, first-24-hour support load, and rollback clarity do not.

## Mitigations
- Set hard tier thresholds before rollout: define minor, standard, and major using customer visibility, customer/data impact, rollback complexity, support/legal dependency, analytics dependency, marketing reach, dependency breadth, and executive visibility. Require tier rationale at intake and secondary review for downgrades.
- Make launch splitting auditable: treat releases as one launch when they share customer promise, dependency set, rollout window, support workflow, legal claim, analytics surface, or rollback/customer-communication plan.
- Protect the minor path operationally: minor launch artifact is capped at launch owner, change summary, low-risk rationale, rollback note, and date. No meetings unless sampled or unless a risk trigger appears.
- Scale cadence by tier: minor launches use owner note plus quarterly sampling; standard launches use intake, one-week validation, go/no-go, and 24-hour check when relevant; major launches use the full four-week, two-week, one-week, go/no-go, two-hour, 24-hour, retro, and quarterly review cadence.
- Define valid evidence by domain: QA requires regression/open-defect summary tied to final copy/version; legal requires approval of recorded copy version; support requires enablement doc, ticket tag, known-issues language, escalation path, and triage owner; analytics requires production event validation or explicit manual monitoring plan; rollback requires invocation criteria, owner, drill or walkthrough evidence, and confirmation metric or manual fallback.
- Add evidence freshness rules: every green item needs a canonical link, artifact owner, approval timestamp, and version/date. Stale, draft, inaccessible, or unrelated evidence does not count toward evidence coverage.
- Separate evidence coverage from evidence validity: evidence coverage = items with links or approved exceptions divided by required items; evidence validity rate = audited valid evidence links divided by audited evidence links.
- Require independent verification for high-risk domains: analytics production validation, rollback readiness, support escalation readiness, and green-without-evidence exceptions should be sampled by a mechanism steward or neutral release/program owner.
- Prevent blocker age resets: blocker age starts from first known discovery in Slack, meeting, email, bug tracker, or readiness record. Renaming, closing/reopening, or converting to residual risk must preserve original opened_at.
- Make residual-risk acceptance expensive enough to prevent normalization: require approver, affected workflow, reason green is not possible, mitigation, monitoring signal, manual fallback, owner, expiry/review time, and retro outcome. Repeated same-category residual risks trigger mechanism revision.
- Make chat decisions non-operative until recorded: go/no-go, residual-risk acceptance, tier downgrade, copy reset waiver, and launch scope changes must be copied into the readiness record within one business day and before launch approval.
- Add late-change reset rules with examples: any post-QA or post-legal customer-facing copy change that alters claims, workflow description, settings behavior, data handling, known issues, or support expectations reopens affected QA/legal readiness.
- Use outcome metrics alongside checklist metrics: track late blocker count, stale blocker count, green-without-evidence count, evidence validity rate, post-QA copy reset count, unresolved yellow age, first-24-hour support escalation misses, rollback criteria present at go/no-go, and post-launch incidents tied to readiness misses.
- Set inspection thresholds: green-without-evidence must be zero for standard/major launches; blockers older than seven days escalate; blockers first discovered after the one-week checkpoint are reviewed in retro; any red item at go/no-go blocks launch unless scope is reduced and recorded.
- Roll out with a hard pilot boundary: pilot option_1 on the next three standard/major launches, measure preparation time, number of required fields used, late blockers, stale blockers, evidence validity, and owner feedback, then remove fields that did not improve readiness decisions.
- Create a mechanism owner role with limited authority: owns rubric, templates, audit sampling, quarterly calibration, and retirement of low-value fields, but does not become the default launch approver.
- Add revision discipline: rule changes are versioned, applied prospectively, require a named owner, and must include a deletion or simplification review so the mechanism does not only grow.

## Residual Risks
- Even with controls, teams under launch-date pressure may still prefer informal coordination unless leaders consistently honor delay, scope-reduction, and residual-risk rules.
- Exact thresholds and delay tolerance remain unresolved; without them, adoption will vary by team and tiering disputes will persist.
- The mechanism depends on artifact quality and link hygiene; if source systems are fragmented, evidence validation may remain costly.
- Audit sampling will miss some misclassified or poorly evidenced launches, especially among minor and standard launches.
- Major launches may still require judgment calls where analytics, support, legal, or rollback readiness is yellow but business urgency is high.
- The mechanism may reduce late surprises without reducing total launch effort; teams may perceive the burden as added process unless pilot metrics show fewer final-week escalations and clearer go/no-go decisions.
- Residual-risk acceptance can remain culturally hard to challenge if approvers are senior and post-launch retros do not inspect whether accepted risks expired, recurred, or caused customer impact.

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
