# Research framework | 研究架構

> v0.6.0 Release — Reliable & Sustainable AI Engineering

## Research purpose

**Amplifying human capability without surrendering human agency.** 增強人類能力，而不讓渡人類主導權。

AI is valuable not simply because it produces more outputs, but because it can help people understand more complex problems, explore possibilities, form better judgments and realize ideas that were previously difficult to accomplish. The research connects human agency with professional value: as the cost of knowledge and production changes, problem definition, judgment, collaboration and actual value realization may become different bottlenecks. This is a contextual hypothesis; AI can also change the cost of judgment and coordination. It does not imply that any skill is immune to automation.

The professional development perspective is adaptive expertise: understand why a method works and under what conditions, transfer it to a new problem, and develop a new method when necessary. Technical capability matters when it meets real needs and creates value for individuals and organizations. Human-led, engineering-driven and evidence-based remain the three methodological principles.

## Three foundational concepts

| Concept | Working definition |
| --- | --- |
| Human agency (人類主導權) | Form purposes, understand context, choose actions, reflect and change direction; not merely formal approval authority. |
| Human capability augmentation (人類能力增強) | Extend understanding, judgment, creativity, action, learning and collaboration. Distinguish AI-assisted performance from capabilities a person can retain and transfer. |
| Meaningful human control (實質人類控制) | Align understanding, permissions, responsibility, evidence and ability to intervene. People need not outperform AI at every technical task, but must be able to fulfill their responsibilities. |

Agency is the purpose, augmentation is the value, and control is a necessary condition. Collaborative intelligence describes their realization through useful human judgment and AI capability; it is not a validated intelligence metric or a separate research area.

## Four design conditions

| Condition | Practical implication |
| --- | --- |
| Bounded autonomy | AI can choose execution methods within authorization, not expand goals, permissions or acceptable risk. Distinguish capability from authority and execution from decision. |
| Monitorability | Obtain proportionate evidence of actions, scope, impacts, exceptions and outcomes; separately verify actual intervention, stop and recovery capabilities where relevant. |
| Capability–control balance | Choose minimum sufficient control based on impact, uncertainty, reversibility and effective oversight. Instructions alone are not technical isolation. |
| Continuous human learning | Preserve key principles, decision rationales, applicability conditions and counterexamples when they help the person understand, judge or transfer knowledge. Not mandatory teaching at every step. |

```mermaid
flowchart TD
    H[Human direction: goals, values, authorization] --> A[AI work within authorization]
    A --> E[Evidence and feedback]
    E --> J[Human judgment and learning]
    J --> H
```

This is a conceptual work-level feedback loop, not a proven control standard. Low-risk routine work may proceed independently within scope. High-impact or irreversible work needs proportionate enforceable permissions, isolation and recovery. Do not maximize autonomous execution time or the number of approvals; preserve valuable joint deliberation while reducing avoidable corrections.

## Seven connected research areas (1 + 2 + 4)

| Role | Area and research question | Resources |
| --- | --- | --- |
| Management system | Workflow Management: how can actual outcomes and timely feedback support effective human control? | [Workflow](engineering-workflow.md), [principles](../principles/core-principles.md) |
| Supporting capability | Methods & Skills Library: how can reusable methods reliably improve human–AI work and be adapted or retired? | [Library design](skill-design.md), [index](skills-index.md) |
| Supporting capability | Agent Collaboration & Coordination: how should work, context, authority and evidence be allocated with minimum unnecessary management? | [Coordination](agent-collaboration.md) |
| Professional application | Software Engineering Management: how can AI help people realize complex designs while preserving understanding and verifiable normal use? | [Engineering lab](../examples/engineering-improvement-lab/README.md) |
| Professional application | Professional Knowledge Engineering: how can experience and principles become usable knowledge and transferable human judgment? | [Knowledge engineering](knowledge-engineering.md) |
| Professional application | Test Suite Engineering & Maintenance: how can durable tests retain fault detection and avoid redundant verification? | [Project 06](../projects/06-test-suite-engineering/README.md) |
| Professional application | Development Artifact Lifecycle Management: how can artifacts be isolated, retained, verified and retired without compromising delivery integrity? | [Project 07](../projects/07-artifact-lifecycle-management/README.md) |

The seven areas are connected, not a fixed sequence. Project owners retain authority over goals, formal requirements, permissions and consequential decisions. The methods do not replace domain governance, safety obligations or applicable standards.

## Method and harness engineering

| Layer | Responsibility |
| --- | --- |
| Human agency and governance | Goals, approved design, permission, consequential decisions and meaningful control. |
| Method engineering | Reusable principles, skills and workflows that support understanding, judgment, design, execution and verification. |
| Harness engineering | Accessible context, enforceable permissions and isolation, tools, workspace, feedback and evidence delivery. |
| Models and native capabilities | Actual reasoning, tool use, context and delegation capabilities; verify available versions and limits. |

```mermaid
flowchart TD
  H[Human agency and governance] --> M[Method engineering]
  H --> X[Harness engineering]
  M <-->|context and evidence| X
  X <-->|execution and feedback| N[Models and native capabilities]
  X --> E[Actual outcome and evidence]
  E --> H
```

Distinguish enforceable safety and authorization from approved design contracts, reusable methods and preferences. Instructions are not isolation. Improve method content, selection, execution environment or capability configuration according to the actual failure, not by accumulating rules. This is a conceptual relationship, not a new workflow stage, a deployed orchestration platform or a validated general theory. A stronger model does not automatically change authority. See [library design](skill-design.md) and [coordination](agent-collaboration.md).

## Adaptive engineering capability

The research extends method engineering into project configuration, context engineering and adaptive reasoning while keeping human authority and the existing four activities. A reusable method is an actual technique, not just a restriction or a prompt. The configuration is selected for each project rather than requiring every skill on every task.

```mermaid
flowchart TD
  L[Reusable principles and methods] --> B[Base workflow composition]
  B --> P[Project-specific configuration]
  H[Human goals and authority] --> P
  P --> A[Authorized work and evidence]
  A --> H
  A -->|material feedback| L
```

Complete knowledge need not be loaded into each reasoning session. Use direct precise retrieval by default; separate deterministic preparation from consequential reasoning when beneficial, retaining original evidence, counterexamples and access for further reading. Prefer native tools before new dependencies; select tests by changed behavior and reuse applicable evidence without weakening formal independence or acceptance. Evaluate total cost including rework, verification, human correction and maintenance. See [workflow composition](engineering-workflow.md), [coordination](agent-collaboration.md#context-preparation-and-engineering-reasoning) and [incremental validation](../projects/06-test-suite-engineering/README.md#incremental-validation-and-technology-selection). This is a candidate design, not a deployed orchestration platform or a measured efficiency gain.

## Knowledge organization and engineering reliability

The two structures serve different purposes. The knowledge structure organizes principles, a project workflow, on-demand methods and supporting references. The reliability structure instead starts from the actual product architecture and usable interfaces, then uses existing tools, static checks and behavioral verification to prevent or reveal important defects. Natural-language guidance supports decisions that cannot reasonably be encoded; consequential human judgment remains necessary. This is a synthesis inspired in part by Lauren Tan’s engineering trust discussion, not a reproduction of her pyramid or a new theory of verification.

Prefer fixing a root cause or simplifying a shared mechanism to adding prose, a gate or a service. Preserve requirements and necessary authorization. For example, a common validation boundary can remove repeated caller checks; an existing focused test can protect the contract without a new test runner. Do not force automated checks for every judgment, or use deterministic mechanisms as a substitute for human agency. See [method sources](method-sources.md#v060-selected-adaptations).

## Research and evidence

Select relevant evidence for performance, quality, efficiency, control, agency and capability; see the [evaluation protocol](evaluation-protocol.md). An improved artifact is not automatically evidence of a better method, meaningful control or retained learning. Future work should investigate whether people can explain key choices, identify errors, change direction and transfer knowledge, and whether the system reduces rework without sacrificing intended quality. No fixed autonomy ladder, aggregate score or additional approval gate is proposed.

This is the author’s synthesis of professional experience and research, developed from the author’s human agency and working-method research, with identified external influences. It is not an external institution’s official framework or a validated general theory. See [references](../REFERENCES.md#human-agency-and-professional-value) and [method sources](method-sources.md).
