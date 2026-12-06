# Core working principles

Human-led, engineering-driven and evidence-based. These principles support decisions, not a mandatory checklist or new approval gate. Project requirements and authorization remain authoritative.

## 1. Purpose and context
Understand the intended outcome and normal use before choosing procedures. Locate only missing methods, requirements or evidence; reuse verified material. Separate facts, approved requirements and unresolved decisions. Resolve accessible facts directly and ask the owner only for decisions requiring their authority. Apply rules to their actual object and stage, not the entire workflow. Distinguish constraints on execution from rules governing input eligibility; a restriction in one stage does not automatically apply to another. Judge whether normal intended use is actually possible.

## 2. Design fidelity and implementation autonomy
Approved design defines intended behavior; actual artifacts and environment evidence establish current behavior. Locate applicable contracts and execution paths. The owner decides consequential unresolved design and retains required confirmation, intervention and stop controls. Implementers may choose technical details within authorization, but may not change agreed responsibilities, semantics or permissions. If design is materially defective, present concrete evidence and the smallest viable alternative; continue unrelated authorized work. Do not achieve success by changing the specification, adding bypasses or weakening eligibility.

## 3. Root cause and simplicity
Use existing evidence, focused reproduction or diagnosis to locate the problem. Compare direct repair, reuse, consolidation and removal. Choose the smallest coherent change that achieves the complete objective, not the fewest changed lines. Include necessary dependencies. New abstractions, states, exceptions, restrictions and background work require real value. Ask what necessary behavior would be lost if a mechanism were removed, and whether a guard handles a legitimate condition or hides a defect.

## 4. Evidence and sufficiency
Define the behavior to prove, normal path and material risks before selecting evidence. Reuse valid tests and legally available resources. Controlled time and isolated tests may establish temporal behavior but not unobserved external integration. Evaluate actual artifacts and behavior, not compilation, test count or agent self-report alone. Add verification only for new evidence, material risk or a formal requirement. State what is and is not established; distinguish production eligibility from development testability.

## 5. Total cost
Compare methods against the same outcome and necessary quality. Include time, model usage, rework, unnecessary human intervention, execution and maintenance costs. Required human decisions, approvals and risk controls are not failures; distinguish them from additional intervention caused by noncompliance. Expand reading and work only as needed; do not assume broad scans, exhaustive tests or multiple agents. Select sufficient resources without discarding high-value evidence merely to reduce cost.

## 6. Completion and convergence
Compare the original goal, valid contracts and actual results. Stop when the outcome and required verification are sufficient. Safely retire temporary resources once their purpose is fulfilled under project rules. Separate blockers, deferrable issues and optional improvements; local blockers affect only dependent operations. If progress stalls, use new evidence to reconsider the problem and options rather than repeating instructions, accumulating patches or merely increasing model effort. State specific gaps rather than reporting a false pass.

[Sources and evidence boundaries](../docs/method-sources.md#core-principles).
