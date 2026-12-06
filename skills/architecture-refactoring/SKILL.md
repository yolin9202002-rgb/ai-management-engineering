---
name: architecture-refactoring
description: Design or refactor software responsibilities and interfaces for a scoped engineering change. Use when existing structure obstructs a concrete requirement or a proposed design needs evaluation.
---

# Architecture & Refactoring

Use the task's requirements and observed system behavior to identify the responsibility or dependency causing the problem. If that understanding is missing, investigate it first. Respect existing interfaces and authorization boundaries.

1. State the concrete problem, desired behavior, constraints, and affected callers. Separate an intended behavior correction from internal changes that must preserve behavior.
2. Compare the smallest viable designs, including keeping the current structure. Place shared rules where their ownership is clear; avoid speculative layers, duplicated validation, and control mechanisms without a demonstrated need.
3. Choose a proportionate change, state trade-offs and observable invariants, and identify failure and compatibility risks. Implement only when the task authorizes implementation; otherwise present the decision.
4. Verify the intended behavior change and preservation of other relevant behavior using suitable evidence. If evidence fails, fix the cause or report the limitation.

A refactoring changes internal structure while preserving observable behavior within the stated boundary. A bug fix may accompany it, but is a separate claim. Output the decision, affected responsibilities, behavior changes, evidence, and remaining risks. Simplicity or maintainability gains are judgments, not measured results without comparative evidence.

Example: the lab removes the manual schedule restriction as a behavior correction and consolidates duplicated update logic as a separate structural change.
