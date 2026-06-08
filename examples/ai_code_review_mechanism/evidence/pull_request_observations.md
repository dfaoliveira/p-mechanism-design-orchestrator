# Synthetic Pull Request Observations

Synthetic public teaching data for the AI-assisted code review mechanism example.

Over four weeks, reviewers noticed that agent-assisted changes arrived in uneven batches. Low-risk edits usually moved quickly, but larger changes included broad refactors, generated test updates, and unclear rationale.

Observed patterns:

- reviewers asked for context before reviewing large changes
- authors often included test output but not risk notes
- review latency increased when the change touched multiple service boundaries
- teams wanted a lightweight way to mark high-risk changes before review started
- reviewers escalated concerns when generated tests asserted implementation details instead of risky behavior
- several PRs had important design discussion in Slack that never made it back into the PR record
