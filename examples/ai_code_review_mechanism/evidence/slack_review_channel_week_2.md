# Synthetic Slack Excerpt: #review-help

Synthetic public teaching data for the AI-assisted code review mechanism example.

2026-04-07 10:14 Alex: PR-1062 is generated from the migration helper. I think it is medium risk because tests pass.

2026-04-07 10:18 Priya: The migration changes retry semantics. Please call that out in the PR. I would review this as high risk until rollback is clear.

2026-04-07 10:21 Alex: Good catch. I did not include rollback notes because the agent did not generate them.

2026-04-07 10:25 Sam: This is exactly the context we keep losing. Can we require risk notes before review starts?

2026-04-07 10:31 Priya: Yes. If the label changes in Slack, the PR needs to show the final label and why.
