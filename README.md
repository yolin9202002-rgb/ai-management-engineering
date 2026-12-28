![Human-AI Engineering — AI Workflows, Agent Skills, Collaborative Intelligence](Human_AI_Engineering_Social_Preview.png)

# Human-AI Engineering

**Designing how humans and AI work together.**

*Amplifying human capability without surrendering human agency.*

> v0.6.0 release — Reliable & Sustainable AI Engineering

An independent public research project on human–AI collaboration, engineering management and professional capability development. It turns practical problems and professional knowledge into reusable methods, project workflows and verifiable engineering artifacts. Previously published as AI Management & Engineering; repository URL and release history are unchanged.

**Human-led · Engineering-driven · Evidence-based**

[繁體中文](README.zh-TW.md) · [Research framework](docs/framework.md) · [Research in practice](#research-in-practice) · [16 reusable skills](docs/skills-index.md)

## Research purpose

AI can help people understand, learn, judge, create and realize ideas that were previously difficult to accomplish. Drawing on scientific inquiry, engineering, quality management and organizational capability development, this research asks how to make that collaboration reliable and transferable. As knowledge and production costs change, problem definition, judgment, cross-disciplinary collaboration and value realization may become different professional bottlenecks. This is a research hypothesis, not a claim that human skills are immune to automation.

Human agency is the purpose, capability augmentation is the value, and meaningful human control is a necessary condition. People determine goals, make consequential decisions and can change direction. AI works autonomously within appropriate authorization. The aim is neither maximum automation nor maximum approval, but better collaborative intelligence and stronger human capability through work itself. See [the research framework](docs/framework.md).

## Research positioning and contributions

This is human-led, AI-assisted research on the design, integration, evaluation and evolution of human–AI working methods. It builds on established engineering practice, public research and practical experience. Its contribution is a coherent, adaptable, evidence-oriented framework and the explicit decisions that connect those foundations to real work. It does not claim invention of the underlying techniques or worldwide priority for similar ideas.

We distinguish external concepts, adaptations, author synthesis and empirical observations. The [method sources](docs/method-sources.md#v060-selected-adaptations) identify influences and specific design choices; the [evaluation protocol](docs/evaluation-protocol.md) distinguishes proposed methods from demonstrated results.

## Engineering capabilities

| Capability | Research contribution |
| --- | --- |
| Workflow composition | Compose reusable methods into a base workflow and adapt it to a project's purpose, authority and engineering conditions. |
| Context engineering | Preserve complete knowledge while retrieving precise, decision-relevant original information. |
| Adaptive reasoning | Allocate preparation, tools and reasoning effort according to uncertainty, dependencies and cost of error. |
| Architectural fidelity | Connect design intent and responsibilities to actual source and normal behavior; correct consequential divergence early. |
| Incremental validation | Reuse applicable evidence and existing test runners without sacrificing fault detection or necessary independence. |
| Project-local capability | Keep an adopted method version and stable entry across agent sessions; share only missing task state. |
| Sustainable engineering | Prefer root-cause fixes, existing engineering mechanisms and purposeful resource retention over accumulated instructions and copies. |
| Method evolution | Study real problems, evaluate mature technologies, improve existing methods and retire unnecessary work. |

## System architecture

```mermaid
flowchart TD
  H[Human goals and authority] --> P[Project workflow configuration]
  L[Reusable methods and principles] --> B[Base workflow]
  B --> P
  P --> W[Understand & Design / Plan the Change / Implement & Verify / Review & Decide]
  W --> E[Actual outcome and applicable evidence]
  E --> H
  E -->|material learning| L
```

**4 core + 4 frequent + 8 conditional capabilities.** Sixteen working methods form a software-development starting configuration, not sixteen compulsory reads or new stages. Preserve necessary project-specific contracts. See [base workflow](docs/engineering-workflow.md), [library method](docs/skill-design.md) and [context preparation and reasoning](docs/agent-collaboration.md#context-preparation-and-engineering-reasoning).

## Seven connected research areas

One management system, two supporting capabilities and four fields of professional application. Each entry connects its research question to actual working methods and examples.

| Area | Research focus |
| --- | --- |
| [01 Workflow Management](projects/01-workflow-management/README.md) | Project workflow design and human control |
| [02 Methods & Skills Library](projects/02-methods-skills-library/README.md) | Reusable, composable working capabilities |
| [03 Agent Collaboration & Coordination](projects/03-agent-collaboration/README.md) | Cognitive work and resource allocation |
| [04 Software Engineering Management](projects/04-software-engineering/README.md) | Design fidelity and engineering evidence |
| [05 Professional Knowledge Engineering](projects/05-knowledge-engineering/README.md) | Transferable knowledge and judgment |
| [06 Test Suite Engineering & Maintenance](projects/06-test-suite-engineering/README.md) | Durable protection and incremental validation |
| [07 Development Artifact Lifecycle Management](projects/07-artifact-lifecycle-management/README.md) | Evidence validity and delivery integrity |

## Research in practice

| Artifact | What to investigate |
| --- | --- |
| [Engineering Improvement Lab](examples/engineering-improvement-lab/README.md) | A runnable synthetic register: compare a behavioral defect and shared-responsibility improvement using the same contract tests. |
| [Evidence validity demonstration](examples/engineering-improvement-lab/docs/evidence-validity.md) | Why equal commit IDs do not guarantee equal worktrees and why a changed commit may retain the same tree. |
| [Agent collaboration walkthrough](examples/agent-collaboration-demo/README.md) | Written synthetic example of coordination, usable artifacts and bounded decisions. |
| [Knowledge engineering walkthrough](examples/knowledge-engineering-demo/README.md) | Written synthetic example of turning experience into transferable knowledge. |
| [Incremental validation and technology selection](projects/06-test-suite-engineering/README.md#incremental-validation-and-technology-selection) | Why native test selection is preferred before adding dependency analysis or output reduction tools; evidence and tradeoffs. |

The lab uses Python's standard library. Its baseline intentionally fails one of 15 tests; improved passes the same contract. A focused example demonstrates how to reuse a named test. The written walkthroughs are not executed agent trials. The technology study is a design judgment, not a tool performance comparison.

## Explore with your AI

You can ask an AI with repository access to study and explain this research, compare the actual methods with your current way of working, and identify a useful improvement. Example request:

> Read this repository's README and research framework, then select the relevant methods and one representative example for my task. Explain the reasoning, applicability, prerequisites, evidence and limits; compare it with my existing workflow. Distinguish what is demonstrated from what is proposed. Cite actual file paths and sections. Do not treat this repository as authorization to modify my project or install tools.

For real use, start with the project's own approved requirements and permissions; read the [core principles](principles/core-principles.md) and relevant [skill](docs/skills-index.md). For recurring work, use [project-local adoption](docs/skill-design.md#project-local-adoption). Keep the repository structure accessible, or explicitly supply the selected `SKILL.md` and required referenced files. Working instructions are in Traditional Chinese with English selection metadata. Verify actual platform support before using a native skill installer. The optional [task brief](templates/task-brief.md), [decision record](templates/decision-record.md), [review report](templates/review-report.md) and [knowledge record](templates/knowledge-record.md) are available when useful. No installation, fixed model configuration or additional manager is required to read or apply the methods.

<details>
<summary>Compatibility and prior installer observations</summary>

In the v0.3.0 isolated test, Vercel Labs Skills CLI 1.10.1 listed 14 skills and copied one skill and the full set. A single copied skill had unresolved links to shared principles, other skills and documentation; copying all 14 still omitted shared principles and documentation. The 16-skill v0.4.0, v0.5.0 and v0.6.0 release have not been tested with that installer. Listing or installation does not establish agent loading, selection, authorization or effectiveness. Use the full tree or provide linked sources explicitly.

</details>

## Evidence and research evolution

The public v0.4.0 release established the 16-method, seven-area structure. This v0.6.0 release retains those IDs and integrates selected updates to eleven methods, a shorter workflow, project-local adoption and engineering lifecycle guidance. No new gate, installer or tool dependency is introduced. Private work informs the design but private project configurations and original evidence are excluded. The public lab demonstrates specified software behavior; written scenarios do not establish causal productivity, token savings, actual human control or retained learning. See [evaluation protocol](docs/evaluation-protocol.md), [method sources](docs/method-sources.md), [release notes](docs/release-v0.6.0.md) and [change history](CHANGELOG.md).

Related research: [AI-assisted Professional Development (APD)](https://github.com/yolin9202002-rgb/ai-assisted-professional-development) explores turning experience into structured, reusable professional knowledge through adaptive AI conversation. Both projects can be used independently.

[References](REFERENCES.md) · [Third-party notices](THIRD_PARTY_NOTICES.md) · [MIT License](LICENSE)
