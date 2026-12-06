# AI Management & Engineering

A human-led framework for AI-assisted engineering, reusable skills, and evidence-based verification.

The purpose is to turn human judgment and engineering experience into reusable methods without replacing project authority, adding unnecessary process, or treating agent confidence as evidence. Select the smallest set of methods that achieves the intended outcome.

[繁體中文](README.zh-TW.md) · [Core principles](principles/core-principles.md) · [Skill index](docs/skills-index.md)

## Five connected areas

| Research area | Independent entry | Shared resources |
| --- | --- | --- |
| Workflow Management｜工作流程與品質管理系統 | [Project 01](projects/01-workflow-management/README.md) | [Workflow](docs/engineering-workflow.md), [principles](principles/core-principles.md) |
| Methods & Skills Library｜工作方法與技能圖書館 | [Project 02](projects/02-methods-skills-library/README.md) | [Library method](docs/skill-design.md), [14 skills](docs/skills-index.md) |
| Agent Collaboration & Coordination｜AI 協作與任務管理 | [Project 03](projects/03-agent-collaboration/README.md) | [Coordination](docs/agent-collaboration.md), [synthetic example](examples/agent-collaboration-demo/README.md) |
| Software Engineering Management｜軟體工程與技術管理 | [Project 04](projects/04-software-engineering/README.md) | [Engineering Improvement Lab](examples/engineering-improvement-lab/README.md) |
| Professional Knowledge Engineering｜專業知識工程與經驗建模 | [Project 05](projects/05-knowledge-engineering/README.md) | [Knowledge method](docs/knowledge-engineering.md), [synthetic example](examples/knowledge-engineering-demo/README.md) |

## Start here

1. For a small authorized task, read the relevant project contract and [core principles](principles/core-principles.md). Select the applicable skill by its description from the [index](docs/skills-index.md). The skill instructions are in Traditional Chinese, with English selection metadata.
2. Give your agent the selected file and any referenced methods actually needed. If native skills are supported, use the platform's documented installation method and verify loading; otherwise provide the files explicitly. Do not assume every agent automatically discovers this repository or its links.
3. For full development work, choose the relevant activities: Understand → Plan → Execute → Review. Reuse the [task brief](templates/task-brief.md), [decision record](templates/decision-record.md) or [review report](templates/review-report.md) only when useful.
4. Explore the existing runnable synthetic [Engineering Improvement Lab](examples/engineering-improvement-lab/README.md) and follow its documented test commands. The shared contract distinguishes the original defect from the improved implementation; the lab demonstrates engineering behavior, not a measured causal benefit of AI skills. The coordination and knowledge examples are written walkthroughs, not executed trials.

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
  E --> R[Evidence and review]
  K --> R
  R --> H
```

## Evidence and publication

The engineering lab and its evaluation record deterministic software behavior. The fourteen methods are candidates; automatic selection, adherence and effects on quality or cost have not been established. Consult the [evaluation protocol](docs/evaluation-protocol.md) to assess such claims separately.

[Framework](docs/framework.md) · [Method sources](docs/method-sources.md) · [References](REFERENCES.md) · [Third-party notices](THIRD_PARTY_NOTICES.md) · [Change history](CHANGELOG.md) · [MIT License](LICENSE) · [v0.2.0 release notes](docs/release-v0.2.0.md)
