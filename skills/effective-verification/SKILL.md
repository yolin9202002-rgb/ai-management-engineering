---
name: effective-verification
description: Plan or perform proportionate engineering verification against explicit requirements, including review of evidence and meaningful failure cases. Use when deciding whether a change or system satisfies an intended outcome.
---

# Effective Verification

Start with the decision to support, the authoritative requirements, the change and its risks. Choose checks that can distinguish correct behavior from plausible mistakes; do not equate a passing suite with proof of the whole system.

1. Map important observable outcomes, boundaries, error handling, side effects, and invariants to existing evidence. Identify what is missing and prioritize by impact and uncertainty.
2. Inspect whether checks assert the required outcome rather than only implementation details. Add or run targeted checks only as appropriate to the task and permissions. Where relevant, test both success and failure, unchanged state after failure, and input ownership.
3. Record snapshot, environment, commands, inputs, expected and actual outcomes, failures, and untested conditions at the level needed to reproduce the result. Preserve real failures; distinguish observed results from assumptions and historical reports.
4. Report whether evidence supports the decision, actionable gaps, and limitations. Do not claim performance, general maintainability, or AI-method benefits from functional checks alone.

Acceptance means sufficient evidence for the stated decision, not exhaustive correctness. When a check cannot run, say so and explain the effect on the conclusion.

Example: run the lab's same contract against both implementations, expect the baseline's manual catch-up failure, and check the improved result against the contract and recorded snapshot.
