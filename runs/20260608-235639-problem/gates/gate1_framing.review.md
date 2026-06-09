# Gate 1: Framing

## What to check

- Does the framing describe the real recurring problem?
- Are scope and stakeholders clear enough to gather evidence?

## Phase outputs

# Intake

## Desired Behavior
Each pull request enters review with a lightweight, behavior-based risk label and enough evidence for reviewers to choose review depth before reading the full diff. Authors remain accountable for all merged code, including generated code, by declaring agent use, what was manually inspected or edited, what behavior changed, which risky path tests cover, and what rollback path exists when risk warrants it. Reviewers can escalate labels without making the issue personal. Leads inspect team-level workflow health on a fixed cadence, not individual productivity or raw generation speed.

## Open Questions
- What exact authority should reviewers, code owners, and tech leads have when an author disagrees with an escalated risk label?
- Which repositories or service areas define critical risk locally, especially for security, compliance, billing, auth, destructive migration, production incident, and launch-blocking changes?
- At what threshold should the team move from manual labels and calibration to bot reminders or merge checks, and which checks should remain non-blocking during rollout?

## Problem Statement
Coding agents have changed the speed and shape of code production, but review depth is still often inferred from weak proxies such as file count, author confidence, or whether tests pass. The recurring mechanism-design problem is to make review depth proportional to risk surface without creating surveillance, leaderboards, or ceremony for low-risk changes. The mechanism must repeatedly cause authors to surface risk before review begins, cause reviewers to request deeper evidence when behavior risk is under-labeled, preserve Slack or side-channel decisions in the PR record, and create a weekly feedback loop from rework, latency, label accuracy, and reviewer burden.

## Scope Boundaries
- In scope: PR risk labeling, author evidence requirements, reviewer escalation workflow, code owner or tech lead involvement, exception logging, post-merge audit sampling, team-level metrics, calibration meetings, and later bot reminders if the manual mechanism proves useful.
- Out of scope: ranking individual engineers by agent usage, review speed, generated code volume, or rework; using the mechanism as performance surveillance; treating all agent-assisted PRs as high risk by default; treating non-agent PRs as inherently low risk.
- Risk labels should be based on affected behavior and rollback difficulty, not only generated/non-generated status or number of files changed.
- Low-risk changes should stay lightweight; added evidence requirements should expand with medium, high, and critical risk.
- The mechanism should use internal evidence as operating input, not public citation material or proof about any real company, repository, or person.

## Stakeholders
- PR authors, who must disclose relevant agent assistance, explain generated changes they submit, choose an initial risk label, and provide risk evidence before requesting review.
- Reviewers, who need concise signals to choose review depth and the right to escalate labels based on behavior risk, test adequacy, rollback uncertainty, or missing rationale.
- Code owners and tech leads, who should review medium-or-higher service-boundary changes, high-risk rollback plans, critical changes, and logged exceptions.
- Platform or developer-experience owners, who maintain the PR template, metrics view, reminder bot, and audit artifacts after the workflow stabilizes.
- Engineering managers or team leads, who inspect team-level adoption, friction, reviewer load, and stop conditions without publishing individual rankings.

## Success Criteria
- Trigger coverage: every PR has an initial risk label before review starts; agent-assisted PRs also include an agent-use note, generated-code inspection note, behavior-change summary, and test evidence appropriate to the risk label.
- Workflow fit: low-risk PRs require only a short summary, test note, reversibility statement, and optional agent-use note; medium/high/critical PRs require progressively stronger rationale, risky-path evidence, owner review, rollback notes, and copied-back escalation decisions.
- Metric definitions are explicit: label presence rate, reviewer escalation rate, review latency by risk label, post-merge follow-up fixes tied to missed risk, reviewer context-request count, Slack-decision copy-back rate, exception count, low-risk latency, and reviewer load concentration are tracked at team level.
- Anti-gaming controls exist: reviewers can escalate labels; sampled post-merge audits compare labels to actual behavior risk; generated tests count only when they cover the risky behavior path; file count and author confidence are not accepted as sufficient risk evidence; individual speed or agent-use leaderboards are prohibited.
- Inspection cadence is recurring: weekly calibration reviews label escalations, one rework case, low-risk burden, reviewer load, exceptions, and whether side-channel decisions were copied back to the PR; monthly revision decides whether labels, templates, or bot reminders need adjustment.
- Adoption burden is bounded: the first rollout uses a manual PR template and calibration before automation; bot reminders are introduced only after the team agrees labels and artifacts are useful, and low-risk PRs are not blocked during the first pilot.
- Trade-offs are visible: more evidence may slow high-risk PRs but should reduce ambiguous review and missed-risk rework; lower ceremony preserves throughput for low-risk work but relies on audit sampling and reviewer escalation to catch under-labeling.
- Stop or revise conditions are pre-defined: pause or redesign if developers report surveillance pressure, low-risk latency rises without quality benefit, risk labels are ignored, reviewers are overloaded, or metrics start being used to rank individuals rather than improve the workflow.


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
