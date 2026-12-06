# Framework

## Purpose

Manage AI-assisted work by its intended outcome rather than by the number of prompts, agents, rules, or tests. The project owner remains responsible for requirements, authorization, consequential decisions, and acceptance.

## Capability architecture

```mermaid
flowchart TD
    P[Project intent and authority] --> W[Workflow management]
    W --> M[Reusable methods and skills]
    W --> A[Task and resource allocation]
    M --> E[Engineering practice]
    A --> E
    M --> K[Knowledge engineering]
    A --> K
    E --> R[Evidence and review]
    K --> R
    R --> W
    R --> P
```

These relationships are not a mandatory sequence. Domain discovery can precede planning and can recur during implementation. A skill may support multiple activities. Independent review is selected when its value justifies the overhead.

## Responsibilities

| Layer | Responsibility |
| --- | --- |
| Project authority | Intended outcomes, formal requirements, permissions, decisions and acceptance |
| Management | Select appropriate planning, risk and quality practices |
| Methods | Reusable domain-independent working methods; no authority to override project requirements |
| Coordination | Choose people, models, context, tools and delegation based on task needs |
| Practice | Apply methods to engineering and knowledge work; capture sufficient evidence |
| Review | Compare actual outcomes with intended use and requirements; feed findings back |

## Application boundaries

This is a draft framework, not a certification, a mandatory process standard, an autonomous agent runtime, or a guarantee of model performance. Adapt it to applicable domain rules and risk. Preserve the distinction between a successful task and evidence that a reusable method is generally effective.
