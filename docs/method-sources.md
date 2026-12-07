# Method sources and attribution

The library combines independently authored methods, conceptual references and adaptations. No third-party research text or source code is directly quoted or bundled in the methods. Some architecture, system understanding and performance guidance reflects MIT-licensed method sources; their copyright and permission notices are retained in [third-party notices](../THIRD_PARTY_NOTICES.md). Other materials, including Apache-licensed skill-creator and research publications, are cited as conceptual references rather than incorporated text. The project license does not relicense external works.

Source links below identify the affected methods and original influences. Referenced pages are mutable and were not pinned in the source notes; incomplete retrieval is noted where known. Available linked repository source files were checked on 2026-12-07; an English exact-text comparison found no matching source lines of 70 or more characters, which does not detect translation or establish originality. Method effectiveness and runtime compatibility are not established.

## v0.3.0 source baseline

Public working instructions are adapted from the author’s Workflow Library V0.13 snapshot (2026-12-07), with public paths and existing naming retained. The core principles reflect V0.4, library design V0.6, workflow V0.8, and each skill revision is listed in the [index](skills-index.md). The private source contains project-specific evidence and historical records that are not bundled here. A prior private V0.10 engineering trial informed subsequent revisions; this is not a trial of V0.13. No public causal comparison or claim of improved adherence, cost or human learning is made. The new philosophy is the author’s synthesis of Human Agency & Professional Evolution and professional-value research. See [research references](../REFERENCES.md#human-agency-and-professional-value). Existing historical source checks below relate to v0.2.0; no new full-text or license review was conducted for this candidate.

## Core principles

Purpose, design fidelity, root cause, sufficiency, total cost and convergence. Original research drew on practical work and these public methods:
- <https://github.com/cursor/plugins/blob/main/pstack/skills/principle-fix-root-causes/SKILL.md>
- <https://github.com/cursor/plugins/blob/main/pstack/skills/principle-prove-it-works/SKILL.md>
- <https://github.com/cursor/plugins/blob/main/pstack/skills/principle-guard-the-context-window/SKILL.md>
- <https://github.com/mattpocock/skills/blob/main/skills/productivity/grilling/SKILL.md>
- <https://github.com/Fission-AI/OpenSpec/blob/main/docs/concepts.md>

## Library management

Author-developed collection, lifecycle, single-source maintenance and evidence-led improvement. No external asset imported.

## Development workflow

Author integration of four activities and native capability selection; retained conceptual guidance about sustained goals, without requiring any specific tool/version.
- <https://developers.openai.com/cookbook/examples/codex/using_goals_in_codex>

## design-discovery

[Method](../skills/design-discovery/SKILL.md). Conceptual references:
- <https://github.com/mattpocock/skills/blob/main/skills/productivity/grilling/SKILL.md>
- <https://github.com/Fission-AI/OpenSpec/blob/main/docs/explore.md>
- <https://github.com/Fission-AI/OpenSpec/blob/main/docs/writing-specs.md>
- <https://github.com/Fission-AI/OpenSpec/blob/main/docs/concepts.md>
- <https://github.com/Fission-AI/OpenSpec/blob/main/docs/reviewing-changes.md>



## task-planning

[Method](../skills/task-planning/SKILL.md). Author-developed working method based on practical experience and the core principles; no separate external asset imported.



## implementation

[Method](../skills/implementation/SKILL.md). Author-developed working method based on practical experience and the core principles; no separate external asset imported.



## review

[Method](../skills/review/SKILL.md). Author-developed working method based on practical experience and the core principles; no separate external asset imported.



## information-handoff

[Method](../skills/information-handoff/SKILL.md). Author-developed working method based on practical experience and the core principles; no separate external asset imported.



## specification-maintenance

[Method](../skills/specification-maintenance/SKILL.md). Author-developed working method based on practical experience and the core principles; no separate external asset imported.



## system-understanding

[Method](../skills/system-understanding/SKILL.md). Conceptual references:
- <https://github.com/cursor/plugins/blob/main/pstack/skills/how/SKILL.md>
- <https://github.com/cursor/plugins/blob/main/pstack/skills/why/SKILL.md>
- <https://github.com/cursor/plugins/blob/main/pstack/skills/blast-radius/SKILL.md>
- <https://aider.chat/docs/repomap.html>
- <https://github.com/oraios/serena>

How, why and impact are consolidated; repository map and precise navigation are conceptual references only.

## domain-modeling

[Method](../skills/domain-modeling/SKILL.md). Conceptual references:
- <https://github.com/mattpocock/skills/blob/main/skills/engineering/domain-modeling/SKILL.md>
- <https://github.com/mattpocock/skills/blob/main/docs/engineering/domain-modeling.md>
- <https://github.com/mattpocock/skills/blob/main/skills/engineering/grill-with-docs/SKILL.md>



## architecture-refactoring

[Method](../skills/architecture-refactoring/SKILL.md). Conceptual references:
- <https://github.com/mattpocock/skills/blob/main/skills/engineering/codebase-design/SKILL.md>
- <https://github.com/mattpocock/skills/blob/main/docs/engineering/codebase-design.md>
- <https://github.com/cursor/plugins/blob/main/pstack/skills/architect/SKILL.md>
- <https://github.com/mattpocock/skills/blob/main/skills/engineering/improve-codebase-architecture/SKILL.md>
- <https://github.com/cursor/plugins/blob/main/pstack/skills/principle-subtract-before-you-add/SKILL.md>

Some architect supporting files, the refactoring playbook and caller migration source were not obtained in full. No fixed multi-agent or scaffold procedure is adopted.

## systematic-debugging

[Method](../skills/systematic-debugging/SKILL.md). Conceptual references:
- <https://github.com/mattpocock/skills/blob/main/skills/engineering/diagnosing-bugs/SKILL.md>
- <https://github.com/mattpocock/skills/blob/main/docs/engineering/diagnosing-bugs.md>
- <https://github.com/cursor/plugins/blob/main/pstack/skills/principle-fix-root-causes/SKILL.md>



## effective-verification

[Method](../skills/effective-verification/SKILL.md). Conceptual references:
- <https://github.com/mattpocock/skills/blob/main/skills/engineering/tdd/SKILL.md>
- <https://github.com/mattpocock/skills/blob/main/docs/engineering/tdd.md>
- <https://github.com/cursor/plugins/blob/main/pstack/skills/principle-prove-it-works/SKILL.md>
- <https://github.com/Fission-AI/OpenSpec/blob/main/src/core/templates/workflows/verify-change.ts>

The separate test-behavior-not-implementation source was not retrieved in full. No mandatory TDD or blanket test requirement.

## performance-analysis-optimization

[Method](../skills/performance-analysis-optimization/SKILL.md). Conceptual references:
- <https://raw.githubusercontent.com/cursor/plugins/main/pstack/skills/poteto-mode/playbooks/perf-issue.md>
- <https://raw.githubusercontent.com/cursor/plugins/main/pstack/skills/poteto-mode/playbooks/runtime-forensics.md>

Benchmark checklist was not retrieved in full. Comparable workload and completion checks are author design choices.

## agent-delegation-model-routing

[Method](../skills/agent-delegation-model-routing/SKILL.md). Conceptual references:
- <https://learn.chatgpt.com/docs/agent-configuration/subagents>
- <https://openai.github.io/openai-agents-python/multi_agent/>
- <https://github.com/cursor/plugins/blob/main/pstack/skills/arena/SKILL.md>
- <https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/orchestrate.md>

The orchestration playbook was available only as a search summary in the original study and returned HTTP 404 when checked on 2026-12-07; it is not a direct extraction source. No actual subagent or SDK trial.

## skill-evaluation

[Method](../skills/skill-evaluation/SKILL.md). Conceptual references:
- <https://developers.openai.com/blog/eval-skills>
- <https://developers.openai.com/api/docs/guides/evaluation-best-practices>
- <https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md>
- <https://committee.iso.org/standard/17025>

ISO/IEC 17025 overview is inspiration only, not certification or interpretation of the full standard. No independent A/B trial.

## Knowledge engineering

[Method](knowledge-engineering.md), [template](../templates/knowledge-record.md) and [synthetic walkthrough](../examples/knowledge-engineering-demo/README.md). The references were checked through publisher pages, abstracts or summaries, not a full systematic literature review. The six activities, evidence architecture and quality dimensions are author synthesis; no external publication is reproduced.

- [Polanyi — The Tacit Dimension (1966)](https://press.uchicago.edu/ucp/books/book/chicago/T/bo6035368)
- [Nonaka — A Dynamic Theory of Organizational Knowledge Creation (1994)](https://pubsonline.informs.org/doi/10.1287/orsc.5.1.14)
- [Militello & Hutton — Applied Cognitive Task Analysis (1998)](https://pubmed.ncbi.nlm.nih.gov/9819578/)
- [Schreiber et al. — CommonKADS (1999)](https://mitpress.mit.edu/9780262193009/knowledge-engineering-and-management/)
- [Alavi & Leidner — Knowledge Management and Knowledge Management Systems (2001)](https://doi.org/10.2307/3250961)
- [Rosenfeld & Morville — Information Architecture for the World Wide Web, 2nd ed. (2002)](https://www.oreilly.com/library/view/information-architecture-for/0596000359/ch01s06.html)
- [Amershi et al. — Guidelines for Human-AI Interaction (2019)](https://www.microsoft.com/en-us/research/project/guidelines-for-human-ai-interaction/overview/)
- [Argote & Ingram — Knowledge Transfer (2000)](https://www.sciencedirect.com/science/article/pii/S0749597800928930)
- [W3C — PROV Data Model (2013)](https://www.w3.org/TR/prov-dm/)
- [Klein, Calderwood & MacGregor — Critical Decision Method (1989)](https://doi.org/10.1109/21.31053)
- [Vaccaro, Almaatouq & Malone — human-AI collaboration meta-analysis (2024)](https://www.nature.com/articles/s41562-024-02024-1)
