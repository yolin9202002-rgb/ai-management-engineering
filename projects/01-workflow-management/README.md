# Workflow Management｜工作流程與品質管理系統

The research question is how to turn human purposes and shared judgments into real, verifiable outcomes while preserving effective control. Timely feedback at meaningful outcome boundaries should support human decisions, not maximize independent agent execution or create extra approvals. Correct rejection and local test success are not substitutes for positive intended use.

人類定義目的與品質，AI 在授權內執行；依實際成果回饋共同判斷，減少無效管理。

```mermaid
flowchart LR
  U[Understand & Design] --> P[Plan the Change] --> E[Implement & Verify] --> R[Review & Decide]
  R -->|gap| U
  R -->|sufficient| C[Close]
```

## Method and deliverables

The [development workflow](../../docs/engineering-workflow.md) describes four activities, authority, handoff and correction. The [core principles](../../principles/core-principles.md) provide shared decision criteria. Activities can be combined or revisited; they are not mandatory gates. The [framework](../../docs/framework.md) places the workflow in the wider research.

Minimum sufficient management: communicate intent and actual structure, intervene when consequential design or evidence warrants it, and accept only the actual result supported by applicable evidence. Retain the four activities and required authority; do not add routine approval or reporting steps.

## Project workflow composition

Shared methods → base workflow → project-specific configuration. Retain the owner’s goals, formal contracts and effective human controls. Select the appropriate context sources, tools, reasoning resources and evidence; adapt the configuration from actual outcomes. See [workflow composition](../../docs/engineering-workflow.md) and [framework](../../docs/framework.md#adaptive-engineering-capability). No new stage or management system is required.

## Use

Start with the current goal, requirements and authorization; select only needed activities. Apply [Design Discovery](../../skills/design-discovery/SKILL.md), [Task Planning](../../skills/task-planning/SKILL.md), [Implementation](../../skills/implementation/SKILL.md) or [Review](../../skills/review/SKILL.md) as appropriate. Use the optional [task brief](../../templates/task-brief.md), [decision record](../../templates/decision-record.md) and [review report](../../templates/review-report.md). The [Engineering Improvement Lab](../../examples/engineering-improvement-lab/README.md) supplies a synthetic contract and test example. Neither the workflow nor the example establishes general method effectiveness.

The v0.6.0 release focuses on four responsibilities and a stable project-local method configuration, not a fixed dispatch sequence. See [project-local adoption](../../docs/skill-design.md#project-local-adoption).
