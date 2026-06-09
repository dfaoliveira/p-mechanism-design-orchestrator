# Gate 1: Framing

## What to check

- Does the framing describe the real recurring problem?
- Are scope and stakeholders clear enough to gather evidence?

## Phase outputs

# Intake

## Desired Behavior
A recurring product feedback triage mechanism should convert scattered support, sales, customer success, interview, and win/loss signals into durable product decisions without letting raw volume, revenue pressure, or the loudest account dominate. Every material feedback item is captured in a lightweight intake record, grouped into themes by independent-account evidence, scored on evidence quality and strategic fit, reviewed on a fixed cadence, assigned a disposition, and returned to submitters with rationale and revisit triggers. The mechanism should preserve PM judgment by making judgment inspectable rather than replacing it with a score.

## Open Questions
- What counts as a material feedback item requiring formal intake versus a lightweight note?
- Which customer segments and product strategy filters should receive extra weight in the evidence score?
- Who has final decision rights when evidence quality conflicts with renewal or strategic revenue pressure?
- What privacy, consent, and visibility rules govern verbatim feedback, account names, and submitter-facing summaries?
- What system of record will host the intake form, theme register, decision log, and follow-up messages?
- How much weekly review capacity can product, support, sales, customer success, design, and research realistically sustain?

## Problem Statement
The product team has a recurring coordination problem: feedback arrives through multiple channels, is interpreted informally, and often loses its evidence trail after discussion. This causes repeated relitigation, weak visibility into why themes were accepted, deferred, rejected, or moved to discovery, and a risk that clustered requests or high-pressure anecdotes crowd out broader validated user problems. The mechanism to design is not a one-time prioritization exercise; it is an operating rhythm that repeatedly turns incoming feedback into structured evidence, explicit decisions, submitter-visible rationale, and revision triggers.

## Scope Boundaries
- In scope: feedback intake, evidence scoring, theme clustering, decision logging, submitter follow-up, revisit triggers, metric inspection, anti-gaming controls, rollout, and revision rules.
- In scope: separating urgency, revenue pressure, evidence breadth, source quality, job clarity, segment fit, and strategy fit before roadmap decisions are made.
- In scope: operational artifacts including an intake form, evidence score rubric, theme register, triage agenda, decision log, follow-up template, and metric dashboard.
- Out of scope: dictating the roadmap outcome solely from a score; the score informs judgment but does not replace accountable product decision-making.
- Out of scope: inventing private customer, company, revenue, or proprietary product details beyond the provided synthetic evidence.
- Trade-off boundary: the mechanism should improve consistency and memory without creating so much intake burden that frontline teams stop submitting feedback.

## Stakeholders
- Product manager or product lead accountable for theme disposition and roadmap connection
- Support team members who capture tickets, clusters, workflow pain, and support burden
- Sales team members who capture prospect and renewal pressure while distinguishing buyer claims from user evidence
- Customer success team members who capture account health, adoption friction, and recurring review workflows
- Design and research partners who validate jobs to be done and identify workflow conflicts
- Engineering lead who advises on solution complexity, discovery spikes, and implementation constraints
- Leadership or roadmap review group that inspects exceptions and capacity trade-offs
- Feedback submitters who need visible rationale, status, and revisit conditions

## Success Criteria
- Trigger coverage: every feedback item tied to a customer workflow, renewal risk, support burden, interview insight, win/loss note, or repeated account signal enters intake within two business days or is explicitly marked below threshold.
- Workflow fidelity: each weekly triage reviews new intake, deduplicates repeated notes from the same account, groups items into themes, assigns evidence scores, separates urgency from evidence quality, selects a disposition, names an owner, and records a revisit trigger.
- Artifact completeness: each intake record includes source channel, customer segment, job to be done, verbatim evidence or summary, business impact, frequency signal, confidence level, consent or visibility note, and link to source material where permitted.
- Decision durability: each material theme has a decision-log entry with disposition, rationale, owner, evidence summary, independent-account count, known trade-offs, follow-up message, and specific condition that would reopen the decision.
- Metric definitions are inspectable: track intake completeness rate, items with clear job to be done, items with customer segment, items with source link, independent accounts per theme, clustered-account ratio, themes lacking rationale, decisions revisited after new evidence, and submitter follow-up latency.
- Anti-gaming controls are active: raw ticket count is not treated as breadth; repeated notes from one account are collapsed; sales pressure is recorded separately from user evidence; strategic exceptions require explicit rationale; unsupported revenue claims cannot override validated workflow evidence without leadership-visible exception logging.
- Adoption burden is bounded: frontline contributors use a short required form, weak evidence is accepted but labeled, product owns scoring and synthesis, and submitters receive status without needing to attend every triage meeting.
- Inspection cadence is explicit: triage runs weekly, decision-log hygiene is checked monthly, metric trends are reviewed quarterly, and strategic exceptions are audited before roadmap planning cycles.
- Rollout is incremental: pilot with support, sales, customer success, and product for one feedback cycle; compare baseline completeness and relitigation rates; then expand fields, automation, and dashboards only after adoption friction is visible.
- Revision rules are defined: update scoring thresholds, required fields, and decision lanes when inspection shows recurring missing evidence, gaming attempts, excessive intake burden, poor submitter follow-up, or decisions being reopened without new evidence.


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
