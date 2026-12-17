![Human-AI Engineering — AI Workflows, Agent Skills, Collaborative Intelligence](Human_AI_Engineering_Social_Preview.png)

# Human-AI Engineering

**AI Workflows · Agent Skills · Collaborative Intelligence**

**Amplifying human capability without surrendering human agency.**

> v0.4.0 — Reliable Engineering & Adaptive Resource Optimization

An open research project and reusable Workflow Library for human-AI collaboration, AI-assisted software development, agent coordination and professional knowledge engineering. Explore 16 candidate agent skills, engineering workflows and practical examples. Previously published as AI Management & Engineering; the repository URL and release history are unchanged.

This independent research project explores how AI can extend what people are able to understand, learn, judge, create and accomplish. It is grounded in a professional perspective shaped by scientific inquiry, engineering, quality management and the development of organizational capability: understand the principles, build methods, solve real problems, create value, and accumulate capabilities that can be transferred to new situations.

As access to knowledge and the cost of producing answers change, professional value may shift toward defining the right problems, making sound judgments, working across disciplines and translating technical capability into real outcomes. This is a research hypothesis, not a claim that particular human skills will remain irreplaceable.

Human agency is the purpose; human capability augmentation is the value; meaningful human control is a necessary condition. People retain the ability to form goals, make consequential choices and change direction. AI works autonomously within appropriate authorization, expanding the space of what people can do. The goal is neither maximum automation nor maximum human approval, but better collaborative intelligence. I see AI as a partner in exploration, research and realizing ideas—not a substitute for the responsibility to understand, judge and learn. The aim is to become more capable through the work, not merely to finish more work.

**Human-led · Engineering-driven · Evidence-based**

[繁體中文](README.zh-TW.md) · [Core principles](principles/core-principles.md) · [Skill index](docs/skills-index.md)

## Find a skill for your task

| I want to… | Start with |
| --- | --- |
| Clarify requirements and acceptance scenarios | [design-discovery](skills/design-discovery/SKILL.md) |
| Understand an unfamiliar codebase and change impact | [system-understanding](skills/system-understanding/SKILL.md) |
| Plan and delegate work to an AI coding agent | [task-planning](skills/task-planning/SKILL.md) |
| Coordinate multiple AI agents or choose models | [agent-delegation-model-routing](skills/agent-delegation-model-routing/SKILL.md) |
| Fix a recurring defect or regression | [systematic-debugging](skills/systematic-debugging/SKILL.md) |
| Design software architecture or refactor | [architecture-refactoring](skills/architecture-refactoring/SKILL.md) |
| Design effective tests and behavioral verification | [effective-verification](skills/effective-verification/SKILL.md) |
| Maintain, consolidate or retire tests safely | [test-suite-engineering-maintenance](skills/test-suite-engineering-maintenance/SKILL.md) |
| Isolate, retain or retire development artifacts | [development-artifact-lifecycle-management](skills/development-artifact-lifecycle-management/SKILL.md) |
| Transfer context between agents and sessions | [information-handoff](skills/information-handoff/SKILL.md) |
| Evaluate whether an AI skill or workflow improves work | [skill-evaluation](skills/skill-evaluation/SKILL.md) |

[All 16 skills and their selection criteria](docs/skills-index.md) · [Professional knowledge engineering](docs/knowledge-engineering.md)

## Seven connected research areas

One management system, two supporting capabilities and four fields of professional application. See the [research framework](docs/framework.md) for their relationship.

| Research area | Independent entry | Shared resources |
| --- | --- | --- |
| Workflow Management｜工作流程與品質管理系統 | [Project 01](projects/01-workflow-management/README.md) | [Workflow](docs/engineering-workflow.md), [principles](principles/core-principles.md) |
| Methods & Skills Library｜工作方法與技能圖書館 | [Project 02](projects/02-methods-skills-library/README.md) | [Library method](docs/skill-design.md), [16 skills](docs/skills-index.md) |
| Agent Collaboration & Coordination｜AI 協作與任務管理 | [Project 03](projects/03-agent-collaboration/README.md) | [Coordination](docs/agent-collaboration.md), [synthetic example](examples/agent-collaboration-demo/README.md) |
| Software Engineering Management｜軟體工程與技術管理 | [Project 04](projects/04-software-engineering/README.md) | [Engineering Improvement Lab](examples/engineering-improvement-lab/README.md) |
| Professional Knowledge Engineering｜專業知識工程與經驗建模 | [Project 05](projects/05-knowledge-engineering/README.md) | [Knowledge method](docs/knowledge-engineering.md), [synthetic example](examples/knowledge-engineering-demo/README.md) |
| Test Suite Engineering & Maintenance｜測試套件工程與維護 | [Project 06](projects/06-test-suite-engineering/README.md) | [Test suite method](skills/test-suite-engineering-maintenance/SKILL.md) |
| Development Artifact Lifecycle Management｜開發產物生命週期管理 | [Project 07](projects/07-artifact-lifecycle-management/README.md) | [Artifact method](skills/development-artifact-lifecycle-management/SKILL.md), [evidence validity demo](examples/engineering-improvement-lab/docs/evidence-validity.md) |

## Reliable engineering and adaptive resource optimization

The v0.4.0 release strengthens design comprehension and intent transfer, architectural fidelity and engineering simplicity, adaptive autonomy and collaboration, evidence validity and reuse, resource optimization, and delivery integrity. The four work activities remain unchanged. [Method and harness engineering](docs/framework.md#method-and-harness-engineering) describes the relationship between human authority, methods, execution conditions and native capabilities; it is not a claim of an implemented harness platform or a measured improvement.

## Start here

1. For an authorized task, use the relevant project contract and [core principles](principles/core-principles.md). Open a known applicable method directly; consult the [index](docs/skills-index.md) only when selection is uncertain. The skill instructions are in Traditional Chinese, with English selection metadata.
2. Give your agent the selected file and any referenced methods actually needed. If native skills are supported, use the platform's documented installation method and verify loading; otherwise provide the files explicitly. Do not assume every agent automatically discovers this repository or its links.
3. For full development work, choose the relevant activities: Understand → Plan → Execute → Review. Reuse the [task brief](templates/task-brief.md), [decision record](templates/decision-record.md) or [review report](templates/review-report.md) only when useful.
4. Explore the existing runnable synthetic [Engineering Improvement Lab](examples/engineering-improvement-lab/README.md) and follow its documented test commands. The shared contract distinguishes the original defect from the improved implementation; the lab demonstrates engineering behavior, not a measured causal benefit of AI skills. The coordination and knowledge examples are written walkthroughs, not executed trials.

**Using skills with AI agents:** keep the full repository accessible with its directory structure intact, or explicitly provide the required shared principles and linked methods. The `SKILL.md` files use the Agent Skills metadata format; their instructions are in Traditional Chinese. In the previous v0.3.0 isolated test, Vercel Labs Skills CLI 1.10.1 listed all 14 skills and copied one skill and the full set into a project. A single copied skill had missing links to shared principles, other skills and documentation; copying all 14 still left links to shared principles and documentation unresolved. The 16-skill candidate has not been tested with that installer. Listing or installation does not establish agent loading, selection, authorization or method effectiveness.

## How the pieces fit

```mermaid
flowchart LR
  H[Human intent and authority] --> W[Workflow management]
  W --> S[Reusable skills]
  W --> A[Agent coordination]
  S --> E[Engineering practice]
  A --> E
  S --> K[Knowledge engineering]
  A --> K
  E --> T[Test suite maintenance]
  E --> D[Artifact lifecycle management]
  T --> R[Evidence and review]
  D --> R
  E --> R
  K --> R
  R --> L[Human judgment and learning]
  L --> H
```

## Related Research

[AI-assisted Professional Development (APD)](https://github.com/yolin9202002-rgb/ai-assisted-professional-development) explores how adaptive AI conversations can turn personal experience into structured, reusable professional knowledge. Both projects share the goal of human capability augmentation while preserving human agency, and can be used independently.

## Evidence and publication

The engineering lab and its evaluation record deterministic software behavior. The sixteen methods are public adaptations of the Workflow Library V0.14 R3 Rev2 candidate. Prior private work informed their design, but no public comparison establishes the new revision’s adherence, quality, cost, control or human learning benefits. AI-assisted output is not evidence of retained human capability. Consult the [evaluation protocol](docs/evaluation-protocol.md) to assess such claims separately.

[Framework](docs/framework.md) · [Method sources](docs/method-sources.md) · [References](REFERENCES.md) · [Third-party notices](THIRD_PARTY_NOTICES.md) · [Change history](CHANGELOG.md) · [MIT License](LICENSE) · [v0.4.0 release notes](docs/release-v0.4.0.md)
