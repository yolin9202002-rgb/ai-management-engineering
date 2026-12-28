# Development workflow

> Selected adaptation of source revision V0.15 — public v0.6.0 release

## 1. Purpose and selection
Translate human purposes and shared judgments into design-faithful, verifiable and convergent work. Maintain effective control through timely evidence feedback, not maximum independent agent execution time. Apply [core principles](../principles/core-principles.md) throughout. Enter only the activities needed; reuse valid outputs. Activities may return or continue as results arrive; do not dispatch the entire product plan in advance when upstream decisions affect later work. No mandatory four-stage ceremony or extra gate.

## 2. Roles and authority
The owner decides material design, contract changes and protected operations. The planner/acceptance owner understands intent, actively selects useful methods, forms work at a meaningful outcome boundary, communicates design intent and architectural context, coordinates, checks cumulative design and judges actual outcomes. The implementer chooses technical details within authorization and supplies actual implementation approach, significant structural/responsibility differences and evidence. An independent reviewer supplies technical evidence when required or valuable. Roles can be combined without removing required independence or human control. A role is not bound to a model or tool.

## 3. Four activities
| Activity | When and method | Result |
| --- | --- | --- |
| Understand & Design | Goal or consequential behavior unresolved: [Design Discovery](../skills/design-discovery/SKILL.md) | Sufficient approved design; only material open decisions go to the owner |
| Plan the Change | Goal and design established, work not actionable: [Task Planning](../skills/task-planning/SKILL.md) | Delta-based task with purpose, architectural context and acceptance evidence, or justified decision not to dispatch |
| Implement & Verify | Sufficient goal, design and authority: [Implementation](../skills/implementation/SKILL.md) | Actual result, implementation approach, structural differences, necessary verification and explicit gaps |
| Review & Decide | A deliverable needs a decision: [Review](../skills/review/SKILL.md) | Accept, targeted correction or stop |

```mermaid
flowchart LR
    U[Understand & Design] --> P[Plan the Change] --> E[Implement & Verify] --> R[Review & Decide]
    R -->|specific evidence gap| E
    R -->|plan gap| P
    R -->|material design gap| U
    R -->|sufficient| C[Close]
```

## 4. Selection, handoff and sustained work

Enter the responsibility that has a real gap. Reuse approved design, existing artifacts and applicable evidence. A small authorized change can combine planning, implementation and review. Resolve ordinary technical issues within authorization; return material design or authority conflicts to the owner. Obtain early actual artifact or behavior evidence at consequential shared responsibilities.

Use the [skill index](skills-index.md) only when selection is uncertain. [Task Planning](../skills/task-planning/SKILL.md) owns work boundaries and acceptance criteria; [Agent Delegation](../skills/agent-delegation-model-routing/SKILL.md) owns resource allocation, ongoing work and bounded native goals; [Information Handoff](../skills/information-handoff/SKILL.md) supplies missing state. Maintain authoritative sources through [Specification Maintenance](../skills/specification-maintenance/SKILL.md), tests through [Test Suite Engineering](../skills/test-suite-engineering-maintenance/SKILL.md), and workspace resources through [Artifact Lifecycle](../skills/development-artifact-lifecycle-management/SKILL.md) as needed. [Skill Evaluation](../skills/skill-evaluation/SKILL.md) is for material method problems, not another acceptance step.

### Base workflow composition (4 + 4 + 8)

The four core responsibilities in §3, four frequent and eight conditional capabilities form a software-development starting configuration, not sixteen compulsory reads or extra stages. See the [index](skills-index.md) for selection and the [library design](skill-design.md#project-local-adoption) for project-local adoption. Preserve project purpose, authoritative design, permissions, human controls and evidence requirements; maintain common methods at their source.

## 5. Correction and closure
Return to the activity responsible for a material gap: unresolved design to the owner, invalid scope or evidence plan to planning, implementation defects to implementation, missing evidence to the work that can establish it. Reuse unaffected results. PASS means the actual authorized outcome (including positive intended use) and required evidence suffice; close the overall goal only if it too is achieved, otherwise continue the next necessary authorized outcome; ADJUST identifies the smallest necessary change; STOP identifies blocked, low-value or repeatedly ineffective work and remaining gaps. Close when sufficient. Acceptance is not deployment or expanded authorization. Integrate durable results, retain useful knowledge and retire temporary resources under the project contract; these are completion responsibilities, not a fifth stage.

The [task brief](../templates/task-brief.md) and [review report](../templates/review-report.md) are optional aids. See [method sources](method-sources.md#development-workflow) and the [engineering lab](../examples/engineering-improvement-lab/README.md).

## Reproduce the lab walkthrough

Use the [software engineering project](../projects/04-software-engineering/README.md) to trace the lab contract, compare the behavior correction and structural change, and run the shared tests. The lab is synthetic; its contract results do not measure skill or AI-method effectiveness.
