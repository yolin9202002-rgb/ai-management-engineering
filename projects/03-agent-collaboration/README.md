# Agent Collaboration & Coordination｜AI 協作與任務管理

Allocate work, context and evidence to suitable people, agents and tools while retaining human authority. The problem is achieving useful coordination without assuming extra agents, model capability or successful integration.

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

## Use

Start with the goal and actual permissions; choose coordination only when useful. Use [Agent Delegation](../../skills/agent-delegation-model-routing/SKILL.md), [Task Planning](../../skills/task-planning/SKILL.md) and [Information Handoff](../../skills/information-handoff/SKILL.md) when relevant. The optional [task brief](../../templates/task-brief.md) and [review report](../../templates/review-report.md) help communicate scope and evidence. See [source references](../../docs/method-sources.md#agent-delegation-model-routing) for the method's influences and limits.
