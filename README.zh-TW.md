# AI Management & Engineering

*以人類專業判斷為核心的 AI 輔助工作框架*

[English](README.md)

這個公開候選版本結合三項可重用的工程技能、可調整的工作流程與合成的可執行案例。需求、授權及驗收仍由人負責；工作流程的投入程度應符合任務需要。

> **目前狀態：**v0.1.0。實驗室已有軟體合約測試紀錄；技能尚未經獨立行為評估，也未證明 AI 工作方法具有普遍效益。本專案採用 [MIT License](LICENSE)。

## 開始使用

1. 閱讀[工程工作流程](docs/engineering-workflow.md)，選擇及組合適合任務的技能。
2. 閱讀技能的 `SKILL.md`，並請代理在授權範圍內應用：[系統理解](skills/system-understanding/SKILL.md)、[架構與重構](skills/architecture-refactoring/SKILL.md)、[有效驗證](skills/effective-verification/SKILL.md)。例如：「使用 `skills/system-understanding/SKILL.md` 中的技能，依實驗室需求追查手動入口，回報證據與未知事項。」請提供相關專案檔案及工作範圍。
3. 依[實驗室操作示範](docs/engineering-workflow.md#reproduce-the-lab-walkthrough)閱讀案例，再執行[共同合約測試](examples/engineering-improvement-lab/README.md#run-the-shared-contract)。預期 Baseline 有一項錯誤、Improved 全部通過；請核對自己的實際結果。

技能的 `SKILL.md` 中繼資料採用已記載的 Codex 格式。上述方式直接提供技能指示；各環境的自動探索、安裝與呼叫方式可能不同，本次未驗證。讓代理使用不可信技能前，應先審閱其指示。

## 各部分如何連結

```mermaid
flowchart LR
    R[需求與範圍] --> U[系統理解]
    U --> A[架構與重構]
    A --> V[有效驗證]
    V --> O[證據與決策]
    V -->|新的疑問| U
    L[工程改善實驗室] -. 操作示範 .-> U
    L -. 共同合約 .-> V
```

技能也可獨立或以其他順序使用。另見[整體框架](docs/framework.md)、[核心原則](principles/core-principles.md)、[技能設計](docs/skill-design.md)與[評估規格](docs/evaluation-protocol.md)。[範本](templates/)可視需要用於任務、決策與審查。

## 證據與公開

實驗室是記憶體內的教學案例，不是維護管理產品。[驗證報告](examples/engineering-improvement-lab/docs/evaluation.md)列出受測檔案、結果及限制，並未衡量 AI 工作方法。技能為本專案撰寫的指示，參考資料見[研究來源](REFERENCES.md)；另見[第三方聲明](THIRD_PARTY_NOTICES.md)與[變更紀錄](CHANGELOG.md)。公開前須審查實際發行內容、來源及權利。
