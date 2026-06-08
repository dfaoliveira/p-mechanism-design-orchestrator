# Synthetic Platform Bot Proposal

Synthetic public teaching data for the AI-assisted code review mechanism example.

## Proposal
Add a lightweight PR comment bot after the pilot if the manual mechanism works.

## Bot behavior
- Warn when agent-assisted PRs lack a risk label.
- Ask for risky-path evidence on high-risk labels.
- Remind reviewers to copy Slack escalation decisions into the PR.
- Do not block low-risk PRs during the first pilot.

## Concern
Automation should enforce the mechanism only after humans agree the labels and artifacts are useful.
