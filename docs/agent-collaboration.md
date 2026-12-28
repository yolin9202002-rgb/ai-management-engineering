# Agent collaboration and coordination

The core problem is allocating responsibility, context, capability and evidence without surrendering human authority or creating avoidable coordination. Use [Agent Delegation](../skills/agent-delegation-model-routing/SKILL.md), [Task Planning](../skills/task-planning/SKILL.md) and [Information Handoff](../skills/information-handoff/SKILL.md).

The aim is collaborative intelligence, not progression toward a universal autonomy level. Valuable human participation includes purpose, domain understanding, consequential design and judgment. Avoidable human intervention includes repeated instructions, correction of deviations and recovery from unnecessary work. Use ordinary bounded dispatch by default; use persistent goals only when their concrete benefit and actual control are established. See [workflow](engineering-workflow.md).

| Configuration | Use when | Boundary |
| --- | --- | --- |
| Direct / single executor | One tool or agent can complete the goal | No extra agent for a deterministic check |
| Sequential | A downstream task needs an actual upstream result | Confirm the artifact/version and usable result first |
| Parallel | Independent work with no conflicting writes | One owner per output or isolated workspaces |
| Independent comparison/review | Meaningful alternative approaches or required independence | Same criteria, independent artifacts and actual evidence |

The main coordinator retains the original goal, applicable authority, integration and necessary acceptance decisions within its role; decisions reserved to people are not delegated. Authorize information access, analysis, decisions and actions as appropriate. Preserve actually usable intervention, stop and necessary takeover mechanisms; instructions are not technical isolation. Delegate bounded tasks only when information gain, isolation, independence or risk reduction warrants cost. Verify actual tools, model capabilities, permissions, workspace and accessible data; escalation of model effort cannot fix a missing permission. The human retains protected decisions and may explicitly require manual confirmation/handoff.

A successful return is not the same as a usable artifact. Reuse native results, inspect the correct version, and stop only dependent work when a branch is blocked. Deterministic operations use deterministic tools where possible. Do not create a queue, graph executor or permanent service merely to represent a workflow. Combine roles only when independence is not required. Evaluate actual quality, adherence and total cost, not agent count. [Worked synthetic walkthrough](../examples/agent-collaboration-demo/README.md).

## Continuity of engineering work

Separate the agent or conversation identity from the repository, branch, working tree and runtime. Reuse the project’s adopted method version and effective work location. A handover identifies the actual candidate, relevant uncommitted work, existing writer, environment and remaining responsibility; concurrent writers require real isolation or coordination. Read-only independent review can often inspect the exact candidate without cloning another runtime. Use a separate environment only for a material isolation, concurrency, experimental or acceptance need; a new conversation is not such a need. See [project-local adoption](skill-design.md#project-local-adoption) and [artifact lifecycle](../skills/development-artifact-lifecycle-management/SKILL.md).

## Bidirectional design information

The planner communicates why the task matters, its relationship to the overall goal, approved design, architectural responsibility, constraints and observable outcomes. Provide actually accessible drawings, source locations or contract excerpts; do not assume the executor remembers another session. The executor reports the actual approach, important structure and responsibility changes, deviations, evidence and unresolved gaps. Routine conversation can suffice. Use actual source, diffs or artifacts at consequential points, preferably through direct authorized access. Early evidence prevents an incorrect shared responsibility from propagating; it is not a new review gate.

## Adaptive resource selection

Prefer precise source-side retrieval, known symbols or sections, bounded tool outputs and valid context reuse. For batch commands, retain individual error semantics (e.g. `rg` exit 0 = match, 1 = no match, 2 = error); do not let a final success mask earlier errors. If output is truncated, recover the relevant gap rather than repeating the whole batch. Evaluate model, effort and tool choices by required quality, uncertainty, dependencies and cost of error; escalate when needed, not as a substitute for correcting a design or permission gap. Compare total cost including rework, context reconstruction, time, verification and human correction. Token counts, cached tokens, subscription limits and monetary cost are different quantities. No fixed model ladder or claimed saving is implied.

## Context preparation and engineering reasoning

Direct precise retrieval is the default when evidence and judgment are tightly coupled. When data is bounded, prepare searches, comparisons or extracts in the same context using appropriate native tools or lighter capabilities. Isolate preparation only when large intermediate outputs or irrelevant history materially burden later judgment. Preserve the question, actual version, precise original sources, relevant normal path, counterevidence, errors/truncation and unknowns. A reviewer can retrieve necessary originals; preparation does not certify the result or transfer authority. Model changes are justified by uncertainty, dependencies and cost of error, not fixed levels. See [Agent Delegation §2](../skills/agent-delegation-model-routing/SKILL.md).

Share valid evidence across implementer, independent reviewer, acceptance owner and product acceptance, while preserving their distinct decisions and required independence. A passed test is neither architecture review nor user acceptance. Re-run only when evidence or formal requirements warrant it. No claim of saved tokens or platform quota is made.
