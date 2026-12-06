# AI Management & Engineering

*A human-led framework for AI-assisted professional work*

[繁體中文](README.zh-TW.md)

This public candidate brings together three reusable engineering skills, an adaptable workflow and a synthetic, executable example. People retain authority over requirements, permissions and acceptance. Use the amount of process the task needs.

> **Status:** v0.1.0. The lab has recorded software contract results; the skills have not undergone independent behavioral evaluation and no general AI-method benefit is claimed. The project is available under the [MIT License](LICENSE).

## Start here

1. Read the [engineering workflow](docs/engineering-workflow.md) to choose and combine the skills.
2. Read a skill's `SKILL.md` and ask your agent to apply it to an authorized task: [System Understanding](skills/system-understanding/SKILL.md), [Architecture & Refactoring](skills/architecture-refactoring/SKILL.md), or [Effective Verification](skills/effective-verification/SKILL.md). For example: “Use the system-understanding skill in `skills/system-understanding/SKILL.md` to trace the manual entry against the lab requirements; report evidence and unknowns.” Provide the relevant project files and boundaries.
3. Follow the [lab walkthrough](docs/engineering-workflow.md#reproduce-the-lab-walkthrough), then run the [shared contract](examples/engineering-improvement-lab/README.md#run-the-shared-contract). Expect one baseline error and all improved tests to pass; inspect your actual results.

The skills use `SKILL.md` frontmatter in the documented Codex shape. The portable use above supplies the instructions explicitly; automatic discovery, installation, and invocation vary by environment and have not been verified here. Do not expose untrusted skill instructions to an agent without reviewing them.

## How the pieces fit

```mermaid
flowchart LR
    R[Requirements and scope] --> U[System Understanding]
    U --> A[Architecture & Refactoring]
    A --> V[Effective Verification]
    V --> O[Evidence and decision]
    V -->|New questions| U
    L[Engineering Improvement Lab] -. worked example .-> U
    L -. shared contract .-> V
```

Skills can be used separately or in another order. See the [framework](docs/framework.md), [principles](principles/core-principles.md), [skill design](docs/skill-design.md), and [evaluation protocol](docs/evaluation-protocol.md). Optional [templates](templates/) support task briefs, decisions and reviews.

## Evidence and publication

The lab is an in-memory teaching example, not a maintenance product. Its [evaluation](examples/engineering-improvement-lab/docs/evaluation.md) identifies the tested files, results and limits. It does not measure AI-assisted work methods. The skills are original project instructions, informed by the linked [references](REFERENCES.md); see [third-party notices](THIRD_PARTY_NOTICES.md) and [changelog](CHANGELOG.md). Review the actual distribution, sources and rights before publication.
