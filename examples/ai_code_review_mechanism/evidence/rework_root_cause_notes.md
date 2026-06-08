# Synthetic Rework Root Cause Notes

Synthetic public teaching data for the AI-assisted code review mechanism example.

## Sampled follow-ups
- PR-1065 required ranking behavior correction.
- PR-1088 required checkout retry follow-up.
- PR-1093 had generated refactor split after review started.

## Root causes
- Risk label was based on author confidence rather than affected behavior.
- Reviewers lacked a consistent way to ask for deeper evidence.
- Slack decisions were not consistently copied back to the PR.
- Generated tests sometimes verified structure instead of behavior.
