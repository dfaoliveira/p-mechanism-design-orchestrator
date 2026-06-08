# Synthetic Architecture Review Notes

Synthetic public teaching data for the AI-assisted code review mechanism example.

## Topic
Should AI-assisted PRs that touch service boundaries require tech-lead review?

## Discussion
- File count was a poor proxy for architectural risk.
- A small generated change changed API retry behavior across two services.
- Reviewers wanted a rule based on risk surface, not generated/non-generated status alone.

## Decision
Service-boundary behavior changes should default to medium risk. High risk applies when rollback is unclear, data migration is involved, or failure would be customer visible.
