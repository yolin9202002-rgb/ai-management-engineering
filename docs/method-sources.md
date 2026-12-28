# Method sources and attribution

The library combines independently authored methods, conceptual references and adaptations. No third-party research text or source code is directly quoted or bundled in the methods. Some architecture, system understanding and performance guidance reflects MIT-licensed method sources; their copyright and permission notices are retained in [third-party notices](../THIRD_PARTY_NOTICES.md). Other materials, including Apache-licensed skill-creator and research publications, are cited as conceptual references rather than incorporated text. The project license does not relicense external works.

Source links below identify the affected methods and original influences. Referenced pages are mutable and were not pinned in the source notes; incomplete retrieval is noted where known. Available linked repository source files were checked on 2026-12-07; an English exact-text comparison found no matching source lines of 70 or more characters, which does not detect translation or establish originality. Method effectiveness and runtime compatibility are not established.

## v0.6.0 selected adaptations

The author’s contribution is the selected integration and its design choices, not ownership of prior concepts. The following are design proposals informed by public sources and experience. No claim of priority or measured improvement is made. Existing source attribution and notices remain in force. The new references were consulted on 2026-12-28 through the linked article, specification, talk listing/summary and documentation; no complete reproduction of the talk or external repository audit is claimed.

| External foundation (credit) | Contribution in this project | Affected methods |
| --- | --- | --- |
| Lauren Tan, [All Code Is Slop (Except Mine)](https://www.youtube.com/watch?v=O_zcc6Xl12g), [talk summary](https://poteto.fyi/en/interviews/all-code-is-slop-except-mine-lauren-tan-spacexsi/): engineering trust through stronger code and verifiable constraints | Distinguish knowledge organization from reliability; choose existing engineering mechanisms before more natural-language rules, preserving human decisions | Architecture, System Understanding, Implementation, Review |
| Addy Osmani, [Agent Skills](https://addyosmani.com/blog/agent-skills/) (2026-05-03): explicit engineering practices, resistance to shortcuts and scope discipline | Apply the reasoning in both directions: preserve necessary work and avoid unnecessary work; use it within existing methods rather than adding gates | Task Planning, Implementation, Review, Effective Verification, Skill Evaluation |
| [Agent Skills specification](https://agentskills.io/specification): on-demand skill format and progressive access; prior context-engineering references below | One upstream maintenance source, project-local adopted version, stable native entry when available, separate chat-only delivery and dynamic handoff | Library design, Workflow, Information Handoff, Agent Delegation |
| [Git worktree documentation](https://git-scm.com/docs/git-worktree): multiple working trees and their lifecycle | Separate conversation and model changes from workspace changes, reuse authorized locations, isolate when necessary and retire when value and obligations end | Agent Delegation, Artifact Lifecycle |
| Established software testing, architecture and knowledge-engineering references in the sections below | Preserve independent expected behavior, check quality degradation, maintain durable behavioral coverage and distinguish knowledge from operational artifacts | Effective Verification, Test Suite Engineering, Review, Artifact Lifecycle |

These entries are conceptual references and independently written adaptations. No new external code, skill text, hook, image or dataset is copied into this release; no license grant is asserted over those sources. Existing adaptations retain their prior notices. The revised public method texts are selected changes, not identical upstream copies. The eleven affected source revisions are listed in [release notes](release-v0.6.0.md); the other five public method texts remain unchanged. Private evidence is not published, and no new controlled method comparison or agent loading trial is claimed.

## v0.5.0 candidate source baseline

Public working methods adapt the author’s Workflow Library V0.14 R3 Rev4 candidate. Five methods changed: System Understanding V0.4, Agent Delegation V0.8, Information Handoff V0.8, Specification Maintenance V0.2, Effective Verification V0.7; workflow V0.12. Other eleven skills retain their existing public working text and historical provenance. Public IDs and source attribution are retained. This is not a new independent effectiveness trial.

Additional conceptual and practical references from the author’s 2026-12-17–18 research notes (not a new retrieval or license audit during this public packaging):

- [Anthropic, Effective Context Engineering](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents), [Advanced Tool Use](https://www.anthropic.com/research/advanced-tool-use), [Recursive Language Models](https://arxiv.org/abs/2512.24601): context retrieval and preparation concepts, not a transplanted framework.
- pytest official [usage](https://docs.pytest.org/en/stable/how-to/usage.html), [output](https://docs.pytest.org/en/stable/how-to/output.html), [cache](https://docs.pytest.org/en/stable/how-to/cache.html): existing runner techniques; the failure-cache options can select all or zero tests depending on state. Confirm actual execution.
- [Google Engineering Practices](https://google.github.io/eng-practices/): meaningful, reviewable change scope and review responsibilities.
- [pytest-testmon](https://github.com/tarpas/pytest-testmon), [PyAEDT contributor guide](https://aedt.docs.pyansys.com/version/stable/Getting_started/Contributing.html): dependency-based selection and baseline trust. Detailed Testmon dependency documentation was not fully retrieved in the source study; no tool experiment is claimed.
- [RTK](https://github.com/rtk-ai/rtk) and [issue #3032](https://github.com/rtk-ai/rtk/issues/3032): output reduction and a historical error-summary report, not a reproduced current defect. Output-size estimates are not platform quota measurements; latest fix status was not verified in that study.

No external code, tool binary, private records or operational evidence is included. Existing licenses and historical notices remain. New links are carried forward from the research notes; mutable documentation and tool behavior must be checked for the actual version in use. The design selects native capability first; no Testmon or RTK dependency or new gate is introduced.

## v0.4.0 candidate source baseline

Public working instructions adapt the author’s Workflow Library V0.14 R3 Rev2 candidate, preserving stable public IDs and full working techniques while excluding private records, settings, source histories and operational evidence. Ten existing methods are updated and two added; four retain their previous working instructions. Core principles reflect V0.5, library design V0.6, workflow V0.11. See the [skill index](skills-index.md). The earlier v0.3.0 source and installer checks below are historical, not repeated checks of this candidate. The additional public references in this file are retained from the author’s source notes; they are conceptual references, not copied source code or a new full-text/license audit. Some research was based on abstracts or overviews. No public causal improvement, cost saving or general effectiveness is established.

## v0.3.0 source baseline

Public working instructions are adapted from the author’s Workflow Library V0.13 snapshot (2026-12-07), with public paths and existing naming retained. The core principles reflect V0.4, library design V0.6, workflow V0.8, and each skill revision is listed in the [index](skills-index.md). The private source contains project-specific evidence and historical records that are not bundled here. A prior private V0.10 engineering trial informed subsequent revisions; this is not a trial of V0.13. No public causal comparison or claim of improved adherence, cost or human learning is made. The new philosophy is the author’s synthesis of Human Agency & Professional Evolution and professional-value research. See [research references](../REFERENCES.md#human-agency-and-professional-value). Existing historical source checks below relate to v0.2.0; no new full-text or license review was conducted for this candidate.

## Core principles

Purpose, design fidelity, root cause, sufficiency, total cost and convergence. Original research drew on practical work and these public methods:
- <https://github.com/cursor/plugins/blob/main/pstack/skills/principle-fix-root-causes/SKILL.md>
- <https://github.com/cursor/plugins/blob/main/pstack/skills/principle-prove-it-works/SKILL.md>
- <https://github.com/cursor/plugins/blob/main/pstack/skills/principle-guard-the-context-window/SKILL.md>
- <https://github.com/mattpocock/skills/blob/main/skills/productivity/grilling/SKILL.md>
- <https://github.com/Fission-AI/OpenSpec/blob/main/docs/concepts.md>

Additional v0.4.0 conceptual references (carried forward from source notes):
- [Design Council Framework for Innovation](https://www.designcouncil.org.uk/resources/framework-for-innovation)
- [Google SRE Eliminating Toil](https://sre.google/workbook/eliminating-toil/)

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

Additional v0.4.0 conceptual references (carried forward from source notes):
- [Design Council Framework for Innovation](https://www.designcouncil.org.uk/resources/framework-for-innovation)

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

Additional v0.4.0 conceptual references (carried forward from source notes):
- [Parnas, modular decomposition](https://doi.org/10.1145/361598.361623)
- [Building Evolutionary Architectures overview](https://evolutionaryarchitecture.com/precis.html)
- [Alpern and Schneider, Defining Liveness](https://doi.org/10.1016/0020-0190(85)90056-0)
- [AWS, Making retries safe with idempotent APIs](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/)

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

Additional v0.4.0 conceptual references (carried forward from source notes):
- [ISTQB CTFL overview](https://www.istqb.org/certifications/certified-tester-foundation-level)
- [Google Testing Blog, Test Behavior Not Implementation](https://testing.googleblog.com/2013/08/testing-on-toilet-test-behavior-not.html)

## performance-analysis-optimization

[Method](../skills/performance-analysis-optimization/SKILL.md). Conceptual references:
- <https://raw.githubusercontent.com/cursor/plugins/main/pstack/skills/poteto-mode/playbooks/perf-issue.md>
- <https://raw.githubusercontent.com/cursor/plugins/main/pstack/skills/poteto-mode/playbooks/runtime-forensics.md>

Benchmark checklist was not retrieved in full. Comparable workload and completion checks are author design choices.

Additional v0.4.0 conceptual references (carried forward from source notes):
- [Google SRE Eliminating Toil](https://sre.google/workbook/eliminating-toil/)

## agent-delegation-model-routing

[Method](../skills/agent-delegation-model-routing/SKILL.md). Conceptual references:
- <https://learn.chatgpt.com/docs/agent-configuration/subagents>
- <https://openai.github.io/openai-agents-python/multi_agent/>
- <https://github.com/cursor/plugins/blob/main/pstack/skills/arena/SKILL.md>
- <https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/orchestrate.md>

The orchestration playbook was available only as a search summary in the original study and returned HTTP 404 when checked on 2026-12-07; it is not a direct extraction source. No actual subagent or SDK trial.

Additional v0.4.0 conceptual references (carried forward from source notes):
- [OpenAI model selection](https://developers.openai.com/api/docs/guides/model-selection)
- [Reasoning models](https://developers.openai.com/api/docs/guides/reasoning)
- [Prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching)
- [API deployment checklist](https://developers.openai.com/api/docs/guides/deployment-checklist)
- [FrugalGPT](https://arxiv.org/abs/2305.05176)
- [RouteLLM](https://arxiv.org/abs/2406.18665)

## skill-evaluation

[Method](../skills/skill-evaluation/SKILL.md). Conceptual references:
- <https://developers.openai.com/blog/eval-skills>
- <https://developers.openai.com/api/docs/guides/evaluation-best-practices>
- <https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md>
- <https://committee.iso.org/standard/17025>

ISO/IEC 17025 overview is inspiration only, not certification or interpretation of the full standard. No independent A/B trial.

## test-suite-engineering-maintenance

[Method](../skills/test-suite-engineering-maintenance/SKILL.md). Organization, parametrization, fixtures and test isolation; distinction between regression selection, suite reduction and fault-detection loss. Papers were consulted through public abstracts, not reproduced experiments. Gerard Meszaros, xUnit Test Patterns, was consulted via public chapters and a book description, not the full book.

- <https://pytest.org/en/stable/explanation/goodpractices.html>
- <https://docs.pytest.org/en/stable/how-to/parametrize.html>
- <https://docs.pytest.org/en/stable/how-to/fixtures.html>
- <https://testing.googleblog.com/2021/06/how-much-testing-is-enough.html>
- <https://doi.org/10.1002/stvr.430>
- <https://doi.org/10.1145/2786805.2786878>

## development-artifact-lifecycle-management

[Method](../skills/development-artifact-lifecycle-management/SKILL.md). Output isolation, temporary directory scope, Git worktree and retention responsibility. No fixed retention period, cleanup procedure or deletion authority is imported.

- <https://cmake.org/cmake/help/book/mastering-cmake/chapter/Getting%20Started.html>
- <https://docs.pytest.org/en/stable/how-to/tmp_path.html>
- <https://git-scm.com/docs/git-worktree>
- <https://git-scm.com/docs/git-clean>
- <https://git-scm.com/docs/gitignore>
- <https://docs.github.com/en/actions/how-tos/manage-workflow-runs/remove-workflow-artifacts>

## Evidence validity and delivery

The candidate refinements connect actual deliverables, applicable contracts, scope, conditions and required approvals. The [Git documentation](https://git-scm.com/docs/git) and the [local synthetic demonstration](../examples/engineering-improvement-lab/docs/evidence-validity.md) illustrate commit and worktree identity; [GitHub protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches) is a conceptual reference for formal approval applicability. No branch protection or merge queue is required by this method; no repository configuration or private release evidence is published.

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
