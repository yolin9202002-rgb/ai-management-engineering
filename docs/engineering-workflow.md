# Development workflow

## 1. Purpose and selection
Translate needs into design-faithful, verifiable and convergent work. Apply [core principles](../principles/core-principles.md) throughout. Enter only the activities needed; reuse valid outputs. No mandatory four-stage ceremony or extra gate.

## 2. Roles and authority
The owner decides material design, contract changes and protected operations. The planner/acceptance owner understands intent, forms actionable work, coordinates and judges outcomes. The implementer chooses technical details within authorization and supplies actual evidence. An independent reviewer supplies technical evidence when required or valuable. Roles can be combined without removing required independence or human control. A role is not bound to a model or tool.

## 3. Four activities
| Activity | When and method | Result |
| --- | --- | --- |
| Understand | Goal or consequential behavior unresolved: [Design Discovery](../skills/design-discovery/SKILL.md) | Sufficient approved design; only material open decisions go to the owner |
| Plan | Goal and design established, work not actionable: [Task Planning](../skills/task-planning/SKILL.md) | Delta-based task and acceptance evidence, or justified decision not to dispatch |
| Execute | Sufficient goal, design and authority: [Implementation](../skills/implementation/SKILL.md) | Actual result, necessary verification and explicit gaps |
| Review | A deliverable needs a decision: [Review](../skills/review/SKILL.md) | Accept, targeted correction or stop |

```mermaid
flowchart LR
    U[Understand] --> P[Plan] --> E[Execute] --> R[Review]
    R -->|specific evidence gap| E
    R -->|plan gap| P
    R -->|material design gap| U
    R -->|sufficient| C[Close]
```

## 4. Selection, handoff and sustained work
Use approved requirements directly for repairs; do not reopen settled design merely to translate it into observable behavior. Planning turns important responsibilities, triggers, outcomes and prohibited side effects into acceptance criteria using Design Discovery. Small authorized changes can combine planning, implementation and review. Handoff supplies only missing context and actual deltas; use [Information Handoff](../skills/information-handoff/SKILL.md). Update authoritative documentation only when substantive durable information changes; use [Specification Maintenance](../skills/specification-maintenance/SKILL.md). Engineering skills fill specific understanding, design, diagnosis or evidence gaps; select from the [index](skills-index.md).

Use [Agent Delegation](../skills/agent-delegation-model-routing/SKILL.md) only when coordination, model configuration or independence brings material value. For sustained work, keep the goal, relevant context, scope, expected evidence and completion conditions accessible. Use native persistent goals only when the actual environment supports them and permissions are confirmed. Otherwise complete available work and hand off actual state; do not assume background execution. Preserve consequential decisions and evidence locations when context may be lost. Reconfirm authorization and actual state on resumption. Local blockers stop only dependent work. Do not bypass acceptance or independent review. No custom orchestrator is required.

Use [Skill Evaluation](../skills/skill-evaluation/SKILL.md) only for a material method problem or adoption decision, not as another acceptance stage.

## 5. Correction and closure
Return to the activity responsible for a material gap: unresolved design to the owner, invalid scope or evidence plan to planning, implementation defects to implementation, missing evidence to the work that can establish it. Reuse unaffected results. PASS means the authorized outcome and required evidence suffice; ADJUST identifies the smallest necessary change; STOP identifies blocked, low-value or repeatedly ineffective work and remaining gaps. Close when sufficient. Acceptance is not deployment or expanded authorization. Handle temporary resources under the project contract.

The [task brief](../templates/task-brief.md) and [review report](../templates/review-report.md) are optional aids. See [method sources](method-sources.md#development-workflow) and the [engineering lab](../examples/engineering-improvement-lab/README.md).

## Reproduce the lab walkthrough

Use the [software engineering project](../projects/04-software-engineering/README.md) to trace the lab contract, compare the behavior correction and structural change, and run the shared tests. The lab is synthetic; its contract results do not measure skill or AI-method effectiveness.
