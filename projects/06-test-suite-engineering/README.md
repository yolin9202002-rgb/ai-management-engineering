# Test Suite Engineering & Maintenance｜測試套件工程與維護

The research question is how to retain durable behavioral protection while reducing redundant testing and maintenance work. Select sufficient evidence for the current change separately from maintaining or retiring the long-term test suite.

以實際行為、失敗機制與正式契約設計測試；重用有效證據，避免為減少數量而失去保護。

## Method and deliverables

[Effective Verification](../../skills/effective-verification/SKILL.md) chooses behavior and evidence, including optional RED–GREEN feedback. [Test Suite Engineering](../../skills/test-suite-engineering-maintenance/SKILL.md) locates existing protection, organizes tests by stable responsibility, evolves cases and fixtures, and retires redundancy only with evidence. The [evaluation protocol](../../docs/evaluation-protocol.md#evidence-validity-at-delivery) distinguishes subject, contract, scope and conditions. Neither method adds a mandatory gate.

## Use

Start from the approved behavior and changed dependencies. Reuse existing tests; extend or parameterize meaningful cases with independent expectations and clear failure location. Preserve distinct failure mechanisms, normal-use and integration evidence, and necessary independence. Select regressions by impact; not running a test now is not proof it can be removed. Verify collection and fault detection when changing the durable suite. See the [existing synthetic lab](../../examples/engineering-improvement-lab/README.md) and [source boundaries](../../docs/method-sources.md#test-suite-engineering-maintenance). The candidate has not established test-suite reduction or cost savings in a public controlled trial.
