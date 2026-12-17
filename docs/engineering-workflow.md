# Development workflow

> Source revision V0.12 — public release v0.5.0

## 1. Purpose and selection
Translate human purposes and shared judgments into design-faithful, verifiable and convergent work. Maintain effective control through timely evidence feedback, not maximum independent agent execution time. Apply [core principles](../principles/core-principles.md) throughout. Enter only the activities needed; reuse valid outputs. Activities may return or continue as results arrive; do not dispatch the entire product plan in advance when upstream decisions affect later work. No mandatory four-stage ceremony or extra gate.

## 2. Roles and authority
The owner decides material design, contract changes and protected operations. The planner/acceptance owner understands intent, actively selects useful methods, forms work at a meaningful outcome boundary, communicates design intent and architectural context, coordinates, checks cumulative design and judges actual outcomes. The implementer chooses technical details within authorization and supplies actual implementation approach, significant structural/responsibility differences and evidence. An independent reviewer supplies technical evidence when required or valuable. Roles can be combined without removing required independence or human control. A role is not bound to a model or tool.

## 3. Four activities
| Activity | When and method | Result |
| --- | --- | --- |
| Understand | Goal or consequential behavior unresolved: [Design Discovery](../skills/design-discovery/SKILL.md) | Sufficient approved design; only material open decisions go to the owner |
| Plan | Goal and design established, work not actionable: [Task Planning](../skills/task-planning/SKILL.md) | Delta-based task with purpose, architectural context and acceptance evidence, or justified decision not to dispatch |
| Execute | Sufficient goal, design and authority: [Implementation](../skills/implementation/SKILL.md) | Actual result, implementation approach, structural differences, necessary verification and explicit gaps |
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
When outcome review and the next plan depend on each other, keep them with the same planning responsibility; use precise source retrieval and adapt reasoning effort as needed. Do not split work simply to switch models.

Use approved requirements directly for repairs; do not reopen settled design merely to translate it into observable behavior. Planning turns important responsibilities, triggers, outcomes and prohibited side effects into acceptance criteria using Design Discovery. Small authorized changes can combine planning, implementation and review. Handoff supplies only missing context and actual deltas; do not assume shared memory. Use direct authorized source access when available; package only when evidence needed for a decision is otherwise inaccessible. Use [Information Handoff](../skills/information-handoff/SKILL.md). Update authoritative documentation only when substantive durable information changes; use [Specification Maintenance](../skills/specification-maintenance/SKILL.md). Engineering skills fill specific understanding, design, diagnosis or evidence gaps; use known paths directly, consult the [index](skills-index.md) when uncertain, and supplement or stop using methods as evidence changes.

Use [Agent Delegation](../skills/agent-delegation-model-routing/SKILL.md) only when coordination, model configuration or independence brings material value. Ordinary bounded task dispatch is the default. Choose a result that can be delivered, verified and judged independently; split only when an upstream result or decision materially changes later architecture, scope, authority or evidence, or when separate acceptance is useful. Long duration alone does not justify a persistent goal. Use native persistent goals only when they reduce avoidable handoffs, design and endpoints are clear, actual support and permissions are verified, and control and evidence are sufficient. Keep the goal, context, scope, evidence and completion conditions accessible. Otherwise complete available work and hand off actual state; do not assume background execution. Preserve consequential decisions and evidence locations when context may be lost. Reconfirm authorization and actual state on resumption. Local blockers stop only dependent work. Judge meaningful results and changes to design, cumulative architecture or authority through existing review and planning; avoid endless extension after local approvals. Distinguish complete, partial, paused, resource-exhausted and blocked. A completed goal is not product acceptance. If only future external evidence is missing, stop unproductive execution; use native status or a bounded report when progress cannot be judged. Resume only within valid scope and evidence; do not rework valid results. Do not bypass acceptance or independent review. No custom orchestrator is required.

Maintain durable tests when needed with [Test Suite Engineering](../skills/test-suite-engineering-maintenance/SKILL.md); manage workspace and delivery assets with [Artifact Lifecycle Management](../skills/development-artifact-lifecycle-management/SKILL.md). Neither is an extra workflow stage. At consequential shared responsibilities, obtain the earliest useful actual artifact or behavior evidence before downstream work depends on an incorrect structure. Reuse evidence that still applies to the final candidate, verify affected gaps and retain required independent approval.

Use [Skill Evaluation](../skills/skill-evaluation/SKILL.md) only for a material method problem or adoption decision, not as another acceptance stage.

### Base workflow composition (4 + 4 + 8)

Four core responsibilities are the four activities in §3. Four frequent support capabilities are [System Understanding](../skills/system-understanding/SKILL.md) for actual design and change impact, [Effective Verification](../skills/effective-verification/SKILL.md) for evidence, [Information Handoff](../skills/information-handoff/SKILL.md) for missing context, and [Agent Delegation](../skills/agent-delegation-model-routing/SKILL.md) for resource and coordination decisions. Eight further capabilities are selected for specific needs: domain modeling, architecture, debugging, performance, test suite engineering, artifact lifecycle, specification maintenance and skill evaluation. See the [index](skills-index.md). This is a software-development starting configuration, not sixteen compulsory reads or extra stages. Adapt the existing project configuration to its purpose, authoritative design, tools, permissions, human controls and evidence requirements; maintain common methods at their source. Do not duplicate project authority.

## 5. Correction and closure
Return to the activity responsible for a material gap: unresolved design to the owner, invalid scope or evidence plan to planning, implementation defects to implementation, missing evidence to the work that can establish it. Reuse unaffected results. PASS means the actual authorized outcome (including positive intended use) and required evidence suffice; close the overall goal only if it too is achieved, otherwise continue the next necessary authorized outcome; ADJUST identifies the smallest necessary change; STOP identifies blocked, low-value or repeatedly ineffective work and remaining gaps. Close when sufficient. Acceptance is not deployment or expanded authorization. Handle temporary resources under the project contract.

The [task brief](../templates/task-brief.md) and [review report](../templates/review-report.md) are optional aids. See [method sources](method-sources.md#development-workflow) and the [engineering lab](../examples/engineering-improvement-lab/README.md).

## Reproduce the lab walkthrough

Use the [software engineering project](../projects/04-software-engineering/README.md) to trace the lab contract, compare the behavior correction and structural change, and run the shared tests. The lab is synthetic; its contract results do not measure skill or AI-method effectiveness.
