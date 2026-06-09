# Problem: AI-Assisted Code Review Mechanism

Coding agents are helping engineers produce changes faster, but the review process has not adjusted. Some pull requests are small and well bounded. Others are large, generated quickly, and hard for reviewers to reason about.

Design a mechanism that helps a team decide how much review depth each change needs without turning the workflow into individual surveillance or a stack-ranking system.

The mechanism should:

- keep humans accountable for merge decisions
- make risk visible before review begins
- reduce review ambiguity
- inspect rework and downstream defects
- avoid rewarding raw code generation speed

