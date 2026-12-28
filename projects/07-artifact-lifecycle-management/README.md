# Development Artifact Lifecycle Management｜開發產物生命週期管理

The research question is how to organize workspaces, derived outputs, delivery copies and recovery assets without contaminating maintained source, losing evidence or accumulating unnecessary copies. Preserve the link between actual deliverables, evidence and required approvals.

從建立時辨識用途、存放責任及消費者；保留有效成果，依授權安全退役，不以檔案數量衡量價值。

## Method and deliverables

[Artifact Lifecycle Management](../../skills/development-artifact-lifecycle-management/SKILL.md) defines source-side isolation, retention, recovery and safe retirement. [Information Handoff](../../skills/information-handoff/SKILL.md) determines what must be transferred. [Review](../../skills/review/SKILL.md) decides whether final artifacts remain supported by evidence and approval. The [Git evidence validity demonstration](../../examples/engineering-improvement-lab/docs/evidence-validity.md) illustrates why commit identity alone is insufficient.

## Access-adaptive evidence delivery

Use direct authorized access to the actual candidate when available, including relevant worktree differences. Transfer only missing material; retain evidence and artifacts required by delivery, recovery and independent review. Do not equate a summary, a commit ID or reduced package size with an adequate evidence set. See [Information Handoff](../../skills/information-handoff/SKILL.md).

## Use

Prefer existing repositories, workspaces and output roots. Identify actual consumers and unique evidence before creating or retiring copies. Verify resolved paths, permission, isolation, provenance and reconstructibility; ignore rules are not isolation or retention. Do not remove uncommitted or untracked valuable work, independent repositories or protected data. Choose direct inspection over packaging when accessible; otherwise provide only the necessary delivery copy. Recheck affected evidence at final delivery, without assuming a changed SHA requires all tests to run. See [source boundaries](../../docs/method-sources.md#development-artifact-lifecycle-management). No public deployment, cleanup savings or method effectiveness is claimed.

The v0.6.0 release determines retention from value and obligations, transfers formal dependencies to their durable owners and retires unused resources when authorized. See [Artifact Lifecycle](../../skills/development-artifact-lifecycle-management/SKILL.md).
