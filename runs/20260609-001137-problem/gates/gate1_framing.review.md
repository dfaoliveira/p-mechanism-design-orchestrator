# Gate 1: Framing

## What to check

- Does the framing describe the real recurring problem?
- Are scope and stakeholders clear enough to gather evidence?

## Phase outputs

# Intake

## Desired Behavior
A recurring launch-readiness mechanism should make cross-functional risk visible before launch week without forcing every release through the same heavyweight gate. Customer-visible launches are tiered by impact, rollback complexity, and dependency breadth; standard and major launches create an evidence-backed readiness record at defined checkpoints; unresolved yellow/red items must have owners, due dates, escalation paths, and explicit residual-risk decisions. The mechanism should shift behavior from late Slack-based discovery to inspectable artifacts, while preserving a lightweight exception path for minor, low-risk changes.

## Open Questions
- What exact thresholds distinguish minor, standard, and major launch tiers: customer impact, data impact, rollback complexity, support/legal dependency, marketing reach, or executive visibility?
- Who has final decision rights for accepting residual launch risk when readiness remains yellow: launch owner, executive sponsor, functional owner, or a required quorum?
- Which systems will host the readiness record, blocker register, evidence links, go/no-go record, and post-launch revision log so the workflow is easy to adopt and auditable?
- What minimum evidence is acceptable for each domain to mark green, and which signals require independent verification rather than owner self-attestation?
- How much delay is acceptable when the mechanism detects readiness gaps, especially analytics mismatches, late copy changes, missing rollback criteria, or ambiguous support escalation?
- What inspection cadence should apply after launch: first 2 hours, first 24 hours, one-week retro, and recurring quarterly mechanism review?

## Problem Statement
Launch readiness is currently discovered too late for recurring cross-functional releases. Evidence shows repeated gaps across analytics validation, support escalation, legal review timing, marketing copy stability, QA retest needs, rollback criteria, owner assignment, and evidence quality. The design problem is to create a repeatable mechanism that exposes readiness earlier, assigns accountable owners, distinguishes blockers from accepted residual risks, and prevents the checklist from becoming performative paperwork or an unnecessary burden on minor releases.

## Scope Boundaries
- In scope: recurring mechanism design for customer-visible product launches, including tiering, readiness checkpoints, owner/accountability model, blocker register, evidence requirements, go/no-go decision record, residual-risk handling, rollback readiness, post-launch monitoring, retrospectives, and revision rules.
- In scope: operational controls for known evidence gaps observed in the provided material, including green items without evidence links, blocker age escalation, late marketing copy changes after QA, production analytics event mismatches, ambiguous support escalation paths, implicit rollback criteria, and legal review blocked by moving copy.
- In scope: adoption burden trade-off. The mechanism must have a minor path for low-risk documentation-only or internal changes, a standard path for customer-visible launches, and a major path for cross-functional launches with legal, support, analytics, rollback, and executive-sponsor dependencies.
- In scope: gaming vectors and anti-gaming controls. Likely gaming includes marking items green without evidence, downgrading tier to avoid review, moving risk discussion into chat, accepting residual risk without mitigation, splitting launches to evade thresholds, or changing copy after QA without resetting readiness. Controls should include required evidence links for green status, tier justification, owner signoff, blocker aging, immutable go/no-go notes, late-change reset rules, and periodic audit sampling.
- In scope: inspection cadence. Candidate cadence is launch intake at planning, four-week owner/evidence checkpoint for major launches, two-week blocker review, one-week readiness validation, go/no-go within 48 hours of launch, first-2-hour technical health check, first-24-hour support/analytics monitoring, one-week retro, and quarterly mechanism calibration.
- Out of scope: one-off advice for a single launch, proprietary company-specific examples, invented internal policies, public citation claims from the evidence folder, and detailed implementation inside a specific project-management or analytics vendor unless the user supplies that system context.

## Stakeholders
- Launch owner accountable for the readiness record, checkpoint cadence, risk synthesis, and go/no-go preparation.
- Product owner accountable for customer impact, launch tier proposal, expected behavior, release notes, and residual-risk framing.
- Engineering owner accountable for rollout plan, monitoring, rollback execution, technical health checks, and engineering escalation during the first 24 hours.
- QA owner accountable for regression summary, open defects, retest triggers, and validation that product behavior matches approved customer-facing copy.
- Support owner accountable for enablement docs, first-24-hour escalation path, ticket tagging, known-issues language, and manual monitoring when dashboards are incomplete.
- Legal owner accountable for approval of customer-facing language, review timing, and confirmation that late copy changes are readiness-impacting.
- Marketing owner accountable for final copy, launch calendar, copy freeze discipline, and notification when customer-facing language changes after QA or legal review.
- Analytics owner accountable for dashboard validation, staging-to-production event consistency, success metrics, rollback confirmation metrics, and manual verification plans for dashboard gaps.
- Executive sponsor or delegated approver accountable for accepting residual risk on major launches when any required domain remains yellow at go/no-go.

## Success Criteria
- Trigger clarity: every launch is classified at intake as minor, standard, or major using explicit criteria for customer visibility, support/legal dependency, analytics need, rollback complexity, and functional dependency breadth; minor launches can use a lightweight owner note only when low-risk criteria are documented.
- Workflow specificity: standard and major launches follow defined steps: create readiness record, assign domain owners and backups, define required evidence, log blockers with owner/status/age/next action, freeze reviewable customer-facing copy before the one-week checkpoint, reset relevant QA/legal readiness on late copy changes, run rollback readiness review, hold go/no-go, monitor post-launch, and complete retro revision review.
- Role accountability: each readiness domain has a named owner and backup before the first checkpoint; no customer-facing risk can remain unowned; blockers older than seven days escalate to the launch owner and relevant functional lead; accepted residual risks require an approver, mitigation, monitoring owner, and expiry/review time.
- Artifact quality: the readiness record includes launch tier, launch date, domain statuses, evidence links, owners, backups, blocker register, late-change log, rollback criteria, support escalation path, analytics validation notes, go/no-go decision, residual risks, and post-launch monitoring plan. Green status is invalid without an evidence link or approved exception.
- Metric definitions: readiness coverage equals readiness items with named owner divided by total readiness items; evidence coverage equals readiness items with valid evidence link divided by total readiness items; stale blocker count equals blockers older than seven days; late blocker count equals blockers first discovered after the one-week checkpoint; green-without-evidence count must trend to zero; readiness-at-one-week equals items green or explicitly accepted by the one-week checkpoint divided by total required items.
- Outcome metrics: reduce late blockers, reduce green items without evidence, increase owner coverage, increase evidence coverage, reduce readiness items first discovered in final week, reduce post-QA copy-change retests, and make rollback criteria and support escalation path present before go/no-go for every standard or major launch.
- Anti-gaming controls: tier downgrades require written rationale; green status requires linked evidence; late customer-facing copy changes automatically reopen QA/legal readiness; residual-risk acceptance requires mitigation and monitoring; Slack or chat decisions must be copied into the readiness record; quarterly audits sample launches for tier accuracy and evidence validity.
- Inspection cadence: readiness is inspected at intake, four weeks before launch for major launches, two weeks before launch, one week before launch, go/no-go, two hours after launch, 24 hours after launch, one-week retro, and quarterly mechanism review. Minor launches are sampled rather than fully gated.
- Adoption burden target: the mechanism should add lightweight structure proportional to launch risk: minor path should take only a brief owner note; standard path should use a compact readiness record; major path should require full cross-functional evidence. Teams should experience the mechanism as earlier risk discovery, not duplicated status reporting.
- Revision rules: post-launch retro produces proposed rule changes when gaps recur, such as analytics confidence staying yellow too long, evidence-free green status, late copy changes, or rollback ambiguity. Rule changes are reviewed on a fixed cadence, versioned, and applied prospectively with an owner for maintaining the mechanism.


## Approval

Edit the block below. Set `status` to `approved`, `rejected`, or `revise`; fill required scores from 1 to 5; add comments.

<!-- mechanism-approval-start -->
```yaml
status: approved
scores:
  problem_fit: 5
  scope_clarity: 5
overall_comments: "Approved for sample run verification"
requested_changes: []
```
<!-- mechanism-approval-end -->
