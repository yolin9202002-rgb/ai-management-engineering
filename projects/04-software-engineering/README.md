# Software Engineering Management｜軟體工程與技術管理

The research question is how AI can extend a person’s ability to realize complex engineering ideas while preserving system understanding, professional judgment and design fidelity. Assess actual intended use, architecture, root causes and evidence; distinguish behavior correction from structural improvement and measured performance.

透過 AI 實現構想，仍能理解關鍵設計、辨識錯誤並依證據管理工程成果。

```mermaid
flowchart LR
  C[Contract] --> U[Understand] --> D[Design] --> V[Verify]
  V -->|gap| U
```

## Method and deliverables

The [Engineering Improvement Lab](../../examples/engineering-improvement-lab/README.md) contains a synthetic in-memory register, baseline and improved implementations, shared fixture, contract and tests. The [requirements](../../examples/engineering-improvement-lab/docs/requirements-and-decisions.md) describe the expected behavior; the [evaluation](../../examples/engineering-improvement-lab/docs/evaluation.md) records its tested snapshot and limitations. The manual schedule restriction is a behavior correction; shared update processing is a separate structural change. It is not a real maintenance deployment or a measured AI-method comparison.

Architectural fidelity requires comparing approved diagrams and plans with actual source, responsibilities and normal entry paths. Obtain early useful evidence at shared boundaries before errors propagate; prefer reuse, direct repair and subtraction over speculative layers. Do not equate a local test pass with architecture acceptance.

## Design fidelity and precise source evidence

Connect approved design responsibilities, stable sections or diagram nodes and the current plan to actual entry points, owners, consumers and relevant dependencies. Inspect the real candidate, including relevant uncommitted or untracked work, not just its commit identifier. Expand review before a consequential shared responsibility propagates; avoid a routine full-repository audit. See [System Understanding](../../skills/system-understanding/SKILL.md) and [Review](../../skills/review/SKILL.md).

## Use

Read the contract, trace the two implementations and run the shared tests using the lab README. Baseline has one expected error; Improved should pass all 15 tests. Apply [System Understanding](../../skills/system-understanding/SKILL.md), [Architecture & Refactoring](../../skills/architecture-refactoring/SKILL.md) and [Effective Verification](../../skills/effective-verification/SKILL.md) as needed. Use the [workflow](../../docs/engineering-workflow.md) and optional [decision record](../../templates/decision-record.md) to connect decisions and evidence; select other engineering methods from the [index](../../docs/skills-index.md).

The v0.6.0 release prioritizes existing interfaces, enforceable checks and usable normal behavior rather than accumulating prose. See [knowledge organization and engineering reliability](../../docs/framework.md#knowledge-organization-and-engineering-reliability).
