# Synthetic Draft: PR Risk Labels

Synthetic public teaching data for the AI-assisted code review mechanism example.

## Low
Small, localized, reversible, and easy to explain. Examples: copy edits, small validation updates, non-behavioral refactors.

## Medium
Customer-visible behavior, service integration, generated code larger than the reviewer can inspect quickly, or unclear test coverage.

## High
Data migration, billing, auth, rollback complexity, multi-service behavior, or generated code the author cannot fully explain.

## Critical
Security, compliance, destructive migration, production incident mitigation, or launch-blocking change.
