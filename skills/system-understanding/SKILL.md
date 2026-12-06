---
name: system-understanding
description: Ground an engineering change or review in the relevant requirements, actual behavior, responsibilities, and evidence. Use when understanding an unfamiliar or changing system is needed before a consequential decision.
---

# System Understanding

Establish what the system must do and what it actually does, within the authorized task. Do not infer correctness from implementation or a prior report.

1. Identify the goal, authoritative requirements, boundaries, constraints, and available evidence. Resolve conflicts with the project owner when material; label assumptions and unknowns.
2. Trace relevant inputs, entry points, transformations, state and side effects to observable outputs and errors. Inspect actual callers and code as appropriate; use targeted execution where useful and authorized.
3. Compare observed behavior with the contract. Distinguish facts, inferences, and unverified claims; identify ownership, failure modes, and dependencies relevant to the task.
4. Report the relevant flow, evidence locations, discrepancies, and open questions. Give the next decision enough context without documenting the entire system.

Accept the understanding when it supports the requested decision and material uncertainty is visible. Avoid modifying a system merely to understand it; use safe, authorized investigation. This method does not prove behavior for unexamined paths.

Example: in the Engineering Improvement Lab, compare the manual entry and scheduling condition against the requirements before deciding whether rejection outside the window is a defect. The lab's specific rules are not general rules for other systems.
