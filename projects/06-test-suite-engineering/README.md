# Test Suite Engineering & Maintenance｜測試套件工程與維護

The research question is how to retain durable behavioral protection while reducing redundant testing and maintenance work. Select sufficient evidence for the current change separately from maintaining or retiring the long-term test suite.

以實際行為、失敗機制與正式契約設計測試；重用有效證據，避免為減少數量而失去保護。

## Method and deliverables

[Effective Verification](../../skills/effective-verification/SKILL.md) chooses behavior and evidence, including optional RED–GREEN feedback. [Test Suite Engineering](../../skills/test-suite-engineering-maintenance/SKILL.md) locates existing protection, organizes tests by stable responsibility, evolves cases and fixtures, and retires redundancy only with evidence. The [evaluation protocol](../../docs/evaluation-protocol.md#evidence-validity-at-delivery) distinguishes subject, contract, scope and conditions. Neither method adds a mandatory gate.

## Incremental validation and technology selection

The research question is the total cost of an accepted engineering outcome, not the number of tests. Distinguish test assets from executions, model input from actual usage, and evidence reuse from reduced protection. Locate an existing behavioral test and its verified runner before inventing a new check; select by changed behavior and expand for material dependencies. Keep meaningful failure detail and distinguish zero execution, collection errors, skips and actual passes. A successful process exit alone is not evidence of execution.

| Technology studied | Candidate decision and condition |
| --- | --- |
| pytest native selection, cache and output | Reuse where already supported; verify actual execution and scope. |
| Coverage-based test selection (pytest-testmon) | Defer adoption until a real selection bottleneck and trustworthy dependency baseline justify it; non-code dependencies require care. |
| CLI output reduction (RTK) | Defer adoption until a measured output problem warrants it; require accurate errors, raw evidence retrieval and compatible permissions. |
| New test manager or mandatory tool | Not needed for the identified method gap. |

See [research references](../../docs/method-sources.md#v050-candidate-source-baseline). Tools are not bundled; no public cost comparison or adoption experiment is claimed. The existing [synthetic lab](../../examples/engineering-improvement-lab/README.md) gives a runnable example of targeted behavior evidence and its limits. No private audit data is published.

## Use

Start from the approved behavior and changed dependencies. Reuse existing tests; extend or parameterize meaningful cases with independent expectations and clear failure location. Preserve distinct failure mechanisms, normal-use and integration evidence, and necessary independence. Select regressions by impact; not running a test now is not proof it can be removed. Verify collection and fault detection when changing the durable suite. See the [existing synthetic lab](../../examples/engineering-improvement-lab/README.md) and [source boundaries](../../docs/method-sources.md#test-suite-engineering-maintenance). The v0.5.0 release has not established test-suite reduction or cost savings in a public controlled trial.

The v0.6.0 release protects independent expected behavior and evolves existing durable tests without lowering acceptance criteria. See [Effective Verification](../../skills/effective-verification/SKILL.md).
