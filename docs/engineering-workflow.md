# Engineering workflow

A task-sized workflow for understanding, changing, and verifying software. The project owner controls objectives, requirements, scope, authorization, and acceptance. Skills assist judgment; they do not override those decisions. Start where the task needs, revisit earlier activities when evidence changes, and skip work that adds no value.

```mermaid
flowchart LR
    G[Goal and boundaries] --> U[Understand]
    U --> D[Design or refactor]
    D --> I[Implement within scope]
    I --> V[Verify outcomes]
    V -->|Gap or failure| U
    V -->|Evidence sufficient| A[Report and acceptance]
```

## Choose and combine skills

| Task | Skill | Input and useful output |
| --- | --- | --- |
| Understand an unfamiliar behavior or requirement | [System Understanding](../skills/system-understanding/SKILL.md) | Requirements and relevant code → observed flow, evidence, discrepancies and unknowns |
| Decide or make a structural change | [Architecture & Refactoring](../skills/architecture-refactoring/SKILL.md) | Grounded behavior and constraints → responsibility decision, behavior boundary and trade-offs |
| Decide whether outcomes are supported | [Effective Verification](../skills/effective-verification/SKILL.md) | Contract, change and risks → checks, actual results and limitations |

Use one skill when it suffices. For an unfamiliar change, understanding informs design; verification informs both design and implementation. For a review, understanding plus verification may suffice without changing code. A narrow known fix may need only the applicable parts. The human or authorized agent decides when the evidence warrants acceptance.

## Apply the workflow

1. Establish the requested outcome, authoritative requirements, scope and permissions. Identify what evidence would support acceptance.
2. Trace only relevant behavior and its dependencies. Label assumptions and gaps; resolve material ambiguity before dependent work.
3. When design is needed, compare a minimal change with alternatives. State which behavior changes and which must remain stable. Implement within scope.
4. Check important contract outcomes and plausible failures with proportionate evidence. Investigate failures and repeat affected checks. Report the snapshot, commands, outcomes and limits needed for the decision.
5. Accept when the outcome and evidence suffice; adjust a specific gap; or stop when blocked, unauthorized, or unnecessary. Do not treat a single example as evidence of general AI-method effectiveness.

## Reproduce the lab walkthrough

The [Engineering Improvement Lab](../examples/engineering-improvement-lab/README.md) contains a synthetic register, two implementations, a shared fixture and contract suite. It is a worked example of applying the skills, not a recorded evaluation of the skills themselves.

1. **Understand:** read the [contract](../examples/engineering-improvement-lab/docs/requirements-and-decisions.md), then inspect `baseline/register.py`. Trace the manual entry with `in_window=False`; compare its early error to the contract. Trace valid updates, duplicates, conflicts and input ownership. Expected finding: manual catch-up is wrongly blocked outside the window.
2. **Design:** compare `baseline/register.py` and `improved/register.py`. Identify the behavior correction (manual entry no longer rejects outside the window) separately from the structural change (both entry points share update processing). Compare the observable contract for the rest of the flow; do not infer measured maintainability or speed gains.
3. **Verify:** follow the lab's PowerShell or POSIX commands. The same 15 tests run for each implementation: baseline should report one T02 error and improved should pass all 15. Read the [evaluation](../examples/engineering-improvement-lab/docs/evaluation.md) for recorded snapshot, environment and limitations. Compare the actual run; investigate discrepancies rather than copying the recorded outcome.
4. **Conclude:** explain which requirements the evidence covers and what it does not, including persistence, concurrency and real maintenance operations. No step requires changing the example.

The [evaluation protocol](evaluation-protocol.md) describes a separate future comparison of AI-assisted methods. Optional [task brief](../templates/task-brief.md) and [review report](../templates/review-report.md) templates can be adapted when useful.
