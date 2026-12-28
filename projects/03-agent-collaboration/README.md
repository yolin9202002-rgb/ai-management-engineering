# Agent Collaboration & Coordination｜AI 協作與任務管理

The research question is how to allocate work and autonomy to achieve useful collaborative intelligence without surrendering human agency. Choose bounded work, appropriate tools and coordination from actual needs, risk, dependencies and effective oversight; higher autonomy is not inherently better.

依真實能力、風險與成果配置自主協作，保留有價值的共同決策及有效介入。

```mermaid
flowchart LR
  G[Goal and authority] --> C[Choose coordination]
  C --> D[Direct work]
  C --> S[Sequential work]
  C --> P[Independent parallel work]
  D --> I[Integrate evidence]
  S --> I
  P --> I
```

## Method and deliverables

The [coordination method](../../docs/agent-collaboration.md) compares direct, sequential, parallel and independent work and sets boundaries for ownership and artifacts. The [synthetic walkthrough](../../examples/agent-collaboration-demo/README.md) illustrates a missing-artifact decision in a written scenario; no agent run is claimed.

Bidirectional design information connects planner intent to executor implementation feedback. Resource selection includes context precision, native tools, model effort, rework and necessary evidence, not merely token count. See [bidirectional design information](../../docs/agent-collaboration.md#bidirectional-design-information).

## Cognitive work allocation

Complete knowledge is preserved, but only the information needed for a decision is retrieved. Distinguish deterministic context preparation from engineering reasoning when that distinction saves total work; directly read necessary originals where judgment depends on them. Reuse applicable evidence across roles without reusing another role’s judgment. See [the adaptive method](../../docs/agent-collaboration.md#context-preparation-and-engineering-reasoning).

## Use

Start with the goal and actual permissions; choose coordination only when useful. Use [Agent Delegation](../../skills/agent-delegation-model-routing/SKILL.md), [Task Planning](../../skills/task-planning/SKILL.md) and [Information Handoff](../../skills/information-handoff/SKILL.md) when relevant. The optional [task brief](../../templates/task-brief.md) and [review report](../../templates/review-report.md) help communicate scope and evidence. See [source references](../../docs/method-sources.md#agent-delegation-model-routing) for the method's influences and limits.

The v0.6.0 release separates conversation identity, model configuration and engineering location. See [continuity of engineering work](../../docs/agent-collaboration.md#continuity-of-engineering-work).
