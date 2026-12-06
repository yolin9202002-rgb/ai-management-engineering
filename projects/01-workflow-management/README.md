# Workflow Management｜工作流程與品質管理系統

Translate a goal into a completed outcome with enough planning, execution and evidence for the work. The problem is maintaining design fidelity and quality without imposing a fixed process on every task.

```mermaid
flowchart LR
  U[Understand] --> P[Plan] --> E[Execute] --> R[Review]
  R -->|gap| U
  R -->|sufficient| C[Close]
```

## Method and deliverables

The [development workflow](../../docs/engineering-workflow.md) describes four activities, authority, handoff and correction. The [core principles](../../principles/core-principles.md) provide shared decision criteria. Activities can be combined or revisited; they are not mandatory gates. The [framework](../../docs/framework.md) places the workflow in the wider research.

## Use

Start with the current goal, requirements and authorization; select only needed activities. Apply [Design Discovery](../../skills/design-discovery/SKILL.md), [Task Planning](../../skills/task-planning/SKILL.md), [Implementation](../../skills/implementation/SKILL.md) or [Review](../../skills/review/SKILL.md) as appropriate. Use the optional [task brief](../../templates/task-brief.md), [decision record](../../templates/decision-record.md) and [review report](../../templates/review-report.md). The [Engineering Improvement Lab](../../examples/engineering-improvement-lab/README.md) supplies a synthetic contract and test example. Neither the workflow nor the example establishes general method effectiveness.
