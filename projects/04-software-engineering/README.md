# Software Engineering Management｜軟體工程與技術管理

Understand actual behavior, design appropriate responsibilities and verify outcomes against requirements. The problem is improving software without confusing an intended behavior correction, a structural change and evidence of performance or maintainability.

```mermaid
flowchart LR
  C[Contract] --> U[Understand] --> D[Design] --> V[Verify]
  V -->|gap| U
```

## Method and deliverables

The [Engineering Improvement Lab](../../examples/engineering-improvement-lab/README.md) contains a synthetic in-memory register, baseline and improved implementations, shared fixture, contract and tests. The [requirements](../../examples/engineering-improvement-lab/docs/requirements-and-decisions.md) describe the expected behavior; the [evaluation](../../examples/engineering-improvement-lab/docs/evaluation.md) records its tested snapshot and limitations. The manual schedule restriction is a behavior correction; shared update processing is a separate structural change. It is not a real maintenance deployment or a measured AI-method comparison.

## Use

Read the contract, trace the two implementations and run the shared tests using the lab README. Baseline has one expected error; Improved should pass all 15 tests. Apply [System Understanding](../../skills/system-understanding/SKILL.md), [Architecture & Refactoring](../../skills/architecture-refactoring/SKILL.md) and [Effective Verification](../../skills/effective-verification/SKILL.md) as needed. Use the [workflow](../../docs/engineering-workflow.md) and optional [decision record](../../templates/decision-record.md) to connect decisions and evidence; select other engineering methods from the [index](../../docs/skills-index.md).
