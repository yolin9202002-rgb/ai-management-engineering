# Professional knowledge engineering

Professional experience is not automatically reusable knowledge. Work records often preserve outputs without the cues, rationale, conditions and trade-offs behind them. Human domain judgment and AI-assisted elicitation, evidence organization, modeling and presentation can make these aspects explicit. This toolkit describes a method; it is not evidence of an organizational deployment or verified knowledge transfer.

## From knowledge to professional capability

The research goal extends beyond recording experience: can a person understand the principles and conditions behind a method, exercise sound judgment and transfer that understanding to a new problem? This is adaptive expertise, not just routine proficiency. AI can help elicit, challenge and organize knowledge and explore alternatives; the person retains the ability to assess claims, choose methods and direct learning. Retain explanatory reasoning, counterexamples and limits where useful, not compulsory teaching or exhaustive documentation. See [framework](framework.md).

## Six complementary activities

| Activity | Inputs and method | Output and review |
| --- | --- | --- |
| Experience elicitation | Interview and event records; open recall, cues, choices, failure and reflection | Initial account and questions; avoid leading the expert |
| Context reconstruction | Accounts and historical records; purpose, time, constraints, roles, alternatives and approvals | Event and responsibility model; separate what was known then from hindsight |
| Evidence grounding | Documents, measurements and interviews; split claims, locate sources, versions and conflicting definitions | Evidence links, status and limitations; separate templates, implementation, outcomes and estimates |
| Knowledge modeling | Confirmed context and facts; concepts, actions, principles, conditions and trade-offs | Knowledge units and relationships; label inferences and retrospective theory |
| Information design | Knowledge model and audience purpose; classification, navigation, summary, comparison and meaningful diagrams | Detailed master plus selected views; do not delete provenance to shorten a view |
| Human-led validation | Expert verifies facts, responsibility, technical reasonableness and intended use | Revisions, confirmation status and remaining questions; return to the relevant activity |

```mermaid
flowchart LR
    E[Elicit] --> C[Reconstruct] --> G[Ground evidence] --> M[Model] --> V[Design views]
    H[Human validation] --- E
    H --- C
    H --- G
    H --- M
    H --- V
```

These activities are iterative, not six mandatory approval gates. The expert confirms factual meaning, responsibility, decisions and final acceptance; AI can propose questions, find discrepancies, organize models and generate representations within authorized data access.

## Interview design
Start with free recall of a concrete event, then ask: What was noticed? What cues changed the interpretation? Which alternatives were considered and why rejected? Who proposed, performed and approved the action? What source supports the claim? What changes in another context? What remains transferable? Do not start by proposing a cause. Compare recall with records, and retain unresolved contradictions.

## Knowledge types
Know-what (facts/concepts); know-how (actions, sequence and tools); know-why (principles and rationale); know-when (conditions and limitations); judgment (cues and trade-offs); experience (collaboration, failures, reflection and transfer). These are overlapping research categories, not a standard taxonomy.

## Evidence architecture
Maintain stable identifiers and separate SOURCE (origin, version and access), CLAIM (atomic verifiable statement), LINK (supports, contradicts or limits), MODEL (knowledge and relationships), VIEW (audience-specific representation) and REVISION (reason, change and confirmation). Many sources may support one claim and vice versa. Updating a view must not silently change its claim. This is a conceptual model usable with simple files; no automated graph or PROV conformance is implied.

```mermaid
flowchart LR
    S[SOURCE] --- L[LINK] --- C[CLAIM] --> M[MODEL] --> V[VIEW]
    R[REVISION] -.-> C
    R -.-> M
    R -.-> V
```

## Quality and governance
Assess accuracy, completeness, traceability, consistency, attribution, usability, maintainability and confidentiality. Verify original facts and roles; check evidence scope and gaps; review content and intended information hierarchy; check actual usability where relevant; preserve an independent usable deliverable, source index and open issues. Maintain the authoritative source and update only affected claims, models, views and indexes. Record conflicting accounts rather than inventing a reconciliation. Respect privacy, access rights and disclosure authority. Separate source-supported statements, human recollection and analytical inference; mark original-source availability and limitations.

Knowledge transfer requires separate evaluation: recorded → accessible → understandable → applicable → transferable. Documentation alone proves none of the later outcomes. AI-assisted performance is not evidence of retained human ability. Where meaningful, ask a person to explain the rationale, identify a plausible error, or apply principles in a different context with reduced or changed assistance; evaluate against independent criteria. Distinguish assisted and unassisted conditions, prior expertise and task difficulty. These are research proposals, not demonstrated transfer. Evaluate claim accuracy, reader retrieval/comprehension, application under independent criteria and comparable collaboration costs where evidence exists.

Keep durable professional knowledge (reasoning, conditions, counterexamples and source locators) separate from the operational artifacts that originally supported it. Preserve original evidence only in its authorized environment when its value or obligations warrant retention. Do not treat a knowledge record as a backup of the working tree, runtime or every temporary result. Public examples must be deliberately selected or synthetic, and private observations that cannot be inspected publicly cannot substantiate public causal claims.

## Theoretical grounding
The method draws on tacit knowledge, knowledge creation, cognitive task analysis, CommonKADS, knowledge management, information architecture, human-AI interaction, transfer and provenance. It uses these as analytical lenses, not claims of formal method compliance or historical use. See [research references](method-sources.md#knowledge-engineering). Use the [interview and evidence record](../templates/knowledge-record.md) and [synthetic walkthrough](../examples/knowledge-engineering-demo/README.md).

## From engineering experience to reusable methods

Separate actual observations, context and evidence from proposed general lessons. Identify whether a failure concerns method design, selection/loading, execution, environment or project authority before changing the library. Preserve transferable technique and counterexamples without exposing private source records. Use existing authorized knowledge storage; do not duplicate operational state or treat a lesson as an approved instruction. See [library design](skill-design.md) and [Skill Evaluation](../skills/skill-evaluation/SKILL.md).
