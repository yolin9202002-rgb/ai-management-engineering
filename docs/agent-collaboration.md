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
