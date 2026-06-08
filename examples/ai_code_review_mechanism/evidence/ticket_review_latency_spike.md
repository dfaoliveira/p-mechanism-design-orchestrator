# Synthetic Ticket: ENG-2404 Review Latency Spike

Synthetic public teaching data for the AI-assisted code review mechanism example.

## Summary
Review latency increased for PRs that touched multiple service boundaries.

## Notes
- Three of the slowest PRs were agent-assisted.
- Reviewers waited for architecture rationale before reading the diff in detail.
- Authors often pasted test output but did not explain which behavior changed.
- Large generated diffs created uncertainty about whether every file was manually inspected.

## Mechanism implication
Risk labels should include service-boundary changes and required rationale before review starts.
