# Evaluation protocol (candidate)

Define the question and necessary criteria before measuring. Separate deterministic software acceptance, method effectiveness and human capability/control research; do not treat one as evidence of another.

## Software acceptance

Use explicit behavioral contracts and comparable inputs where testing baseline and improved implementations. Report failed as well as passed scenarios and preserve expected versus actual outcomes. Identify intended behavior corrections separately from behavior-preserving refactoring. Verify positive results through the actual intended entry and path, as well as necessary negative scenarios. A correct rejection or a passing local test does not establish usable normal behavior. Preserve applicable project requirements, permissions, independence and safety.

## Method comparison

Reuse actual artifacts, events, acceptance and human corrections when they answer the question. If a causal benefit requires comparison, hold starting snapshot, task, acceptance criteria, model/configuration, context, tools, permissions and resources constant where practical; isolate alternatives. Record confounders, uncertainty and actual costs. Do not require fixed trial counts, double runs, a recurring audit or a new evaluation service; repeat only where variation materially affects the conclusion. Different models and methods changing together establish at most a configuration comparison.

Diagnose configuration/version, actual accessibility and loading, selection, adherence, method content, goal/context, tool/model limitations and project-contract problems separately. A static link check demonstrates accessibility structure, not agent discovery or adherence; a successful product test does not attribute the result to a method. Necessary correctness, design fidelity, authority and safety cannot be offset by cost savings. Distinguish valuable joint decisions and required human acceptance from corrections caused by omissions, deviations or repeated work.

## Candidate value dimensions

Select only dimensions relevant to the research question. These are not a fixed scorecard or certified measurement standard.

| Dimension | Question | Possible evidence |
| --- | --- | --- |
| Performance | Is the intended work completed, including more complex goals? | Actual deliverable and goal attainment |
| Quality | Is the result correct, reliable and design-faithful in normal use? | Contract, actual use, focused tests and necessary review |
| Efficiency | Is total cost lower for the same necessary quality? | Time, token usage, rework, avoidable intervention, maintenance |
| Control | Can people supervise, intervene, stop or recover when necessary? | Actual actions and isolated authorized tests of controls, not instructions alone |
| Agency | Can people form goals, understand material choices, reject and redirect? | Observed decisions and their consequences, not approval count |
| Capability | Can people retain and transfer understanding and judgment? | Explanation, error recognition and application in a new context with assistance conditions recorded |

## Evidence record

Record evaluated snapshot, task, method/model, environment, actual inputs and actions, expected and observed outputs, reviewer, limitations and relevant costs with units. Source size and file counts are descriptive. Timing requires comparable conditions. Missing measurements remain missing. Distinguish static review, simulation, reported observation, direct execution and controlled comparison. Do not treat a single successful task as causal evidence or generalize it to unrelated contexts.

The existing engineering lab records software behavior; the collaboration and knowledge examples are written synthetic walkthroughs. The v0.6.0 selected adaptations are design candidates; no public AI-method comparison or human capability study is reported. See [Skill Evaluation](../skills/skill-evaluation/SKILL.md) and [framework](framework.md).

## Evidence validity at delivery

Distinguish subject (actual artifact/version/worktree), contract, behavior scope and material conditions (environment, data, dependencies). At acceptance or delivery, check that evidence and required approvals still apply. Changed commit identity alone does not invalidate all behavioral evidence; unchanged commit identity does not establish a clean worktree or unchanged conditions. Revalidate affected, invalid or newly material behavior and formal requirements; do not automatically carry approval forward. Distinguish test selection in one task from permanent test retirement. See [Review](../skills/review/SKILL.md), [Effective Verification](../skills/effective-verification/SKILL.md) and the [synthetic Git demonstration](../examples/engineering-improvement-lab/docs/evidence-validity.md).
