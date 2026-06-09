# Open Risks

## Blueprint Risks
- Adoption burden may be too high if standard launches inherit the full major-launch artifact surface.
- Tier thresholds remain partly judgment-based and can be disputed until calibrated with real launch volume.
- Evidence link hygiene can become costly if source systems are fragmented or access permissions are inconsistent.
- Residual-risk acceptance may normalize yellow launches unless expiry, monitoring, and retro outcomes are enforced.
- Audit sampling can miss misclassified minor launches or weak standard-launch evidence.
- Executives may become default approvers if decision rights for standard launch yellow items are not protected.
- The mechanism may improve visibility without reducing total launch effort unless pilot metrics show fewer late blockers and clearer go/no-go decisions.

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

## Bureaucracy Risks
- The recommended option has a large artifact surface area; if every standard launch must fill tier rationale, owner matrix, blocker register, late-change log, copy version, QA summary, legal approval, support runbook, analytics validation, rollback criteria, go/no-go record, residual risks, monitoring notes, retro notes, and revision log, teams may optimize for form completion instead of earlier risk removal.
- Inspection cadence can become meeting-heavy: intake, two-week, one-week, go/no-go, two-hour, 24-hour, retro, and quarterly review are defensible for major launches, but excessive if copied unchanged onto routine standard launches.
- The minor path is stated but not protected strongly enough; without strict field limits and audit-only inspection, low-risk launches may get pulled into the full readiness lane by nervous reviewers.
- Evidence requirements may create duplicative reporting if teams must paste the same QA, support, analytics, and legal artifacts into a new record instead of linking canonical source artifacts.
- Quarterly mechanism review can become governance theater if it reviews template compliance but not whether late blockers, green-without-evidence, rollback ambiguity, support escalation misses, and post-QA resets actually declined.
- Decision rights may creep upward: executive sponsor acceptance is appropriate for major-launch yellow risk, but teams may start escalating ordinary standard-launch yellows to executives to avoid accountability.
- Revision rules may accrete fields after every incident, increasing burden without retiring low-value controls.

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
