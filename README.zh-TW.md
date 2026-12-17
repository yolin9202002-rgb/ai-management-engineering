# Human-AI Engineering｜人機協同工程

**AI 工作流程 · Agent Skills · 人機協同智慧**

**增強人類能力，而不讓渡人類主導權。**

> v0.4.0｜可靠工程與適應性資源最佳化

以人機協作、AI 輔助軟體開發、Agent 協調與專業知識工程為主題的公開研究專案，包含可重用的 Workflow Library、16 項候選技能、工程工作流程及應用示範。原以 AI Management & Engineering 名稱發布，Repository 網址及歷史版本維持不變。

本專案是一項獨立研究，探索如何透過 AI 擴展人理解、學習、判斷、創造及實現構想的能力。研究源於科學研究、工程方法開發、品質管理及組織能力建置的專業觀點：理解原理 → 建立方法 → 解決問題 → 創造價值 → 累積可移轉的能力。

當知識取得與產出成本改變，專業價值可能更取決於問題定義、專業判斷、跨領域協作及技術能否轉化為實際成果。這是待驗證的研究假說，而非認定某項人類能力永遠不會被取代。

**人類主導權是目的，能力增強是價值，實質人類控制是必要條件。** 人保有形成目的、作出重大選擇及改變方向的能力；AI 在適當授權內自主工作，擴展人所能實現的構想。研究追求的是更好的人機協同智慧，而不是最高自動化程度或最多人工核准。我將 AI 視為探索、研究與實現構想的協作者，而不是理解、判斷及學習責任的替代者；希望透過工作本身累積能力，而不只是完成更多工作。

**Human-led 人類主導 · Engineering-driven 工程方法 · Evidence-based 實證導向**

[English](README.md) · [核心原則](principles/core-principles.md) · [技能索引](docs/skills-index.md)

## 依工作需求選用技能

| 我想要… | 建議先看 |
| --- | --- |
| 釐清需求與驗收情境 | [design-discovery](skills/design-discovery/SKILL.md) |
| 理解陌生程式庫及變更影響 | [system-understanding](skills/system-understanding/SKILL.md) |
| 規劃並派工給 AI Coding Agent | [task-planning](skills/task-planning/SKILL.md) |
| 協調多個 AI Agent 或選擇模型 | [agent-delegation-model-routing](skills/agent-delegation-model-routing/SKILL.md) |
| 排除反覆發生的故障或回歸問題 | [systematic-debugging](skills/systematic-debugging/SKILL.md) |
| 設計軟體架構或重構 | [architecture-refactoring](skills/architecture-refactoring/SKILL.md) |
| 設計有效測試及行為驗證 | [effective-verification](skills/effective-verification/SKILL.md) |
| 跨 Agent 與對話交接上下文 | [information-handoff](skills/information-handoff/SKILL.md) |
| 評估 AI 技能或流程是否改善工作 | [skill-evaluation](skills/skill-evaluation/SKILL.md) |
| 維護、合併或安全退役測試 | [test-suite-engineering-maintenance](skills/test-suite-engineering-maintenance/SKILL.md) |
| 隔離、保存與退役開發產物 | [development-artifact-lifecycle-management](skills/development-artifact-lifecycle-management/SKILL.md) |

[全部 16 項技能及選用條件](docs/skills-index.md) · [專業知識工程](docs/knowledge-engineering.md)

## 七項研究

七項研究維持一個管理體系、兩項支援能力、四項專業應用的關係，詳見[研究架構](docs/framework.md)。

| 研究方向 | 獨立入口 | 共用資源 |
| --- | --- | --- |
| 工作流程與品質管理系統 | [專案 01](projects/01-workflow-management/README.md) | [開發流程](docs/engineering-workflow.md)、[核心原則](principles/core-principles.md) |
| 工作方法與技能圖書館 | [專案 02](projects/02-methods-skills-library/README.md) | [圖書館管理](docs/skill-design.md)、[16 項技能](docs/skills-index.md) |
| AI 協作與任務管理 | [專案 03](projects/03-agent-collaboration/README.md) | [協作配置](docs/agent-collaboration.md)、[合成示範](examples/agent-collaboration-demo/README.md) |
| 軟體工程與技術管理 | [專案 04](projects/04-software-engineering/README.md) | [工程改善 Lab](examples/engineering-improvement-lab/README.md) |
| 專業知識工程與經驗建模 | [專案 05](projects/05-knowledge-engineering/README.md) | [知識方法](docs/knowledge-engineering.md)、[合成示範](examples/knowledge-engineering-demo/README.md) |
| 測試套件工程與維護 | [專案 06](projects/06-test-suite-engineering/README.md) | [測試套件方法](skills/test-suite-engineering-maintenance/SKILL.md) |
| 開發產物生命週期管理 | [專案 07](projects/07-artifact-lifecycle-management/README.md) | [產物管理方法](skills/development-artifact-lifecycle-management/SKILL.md)、[證據有效性示範](examples/engineering-improvement-lab/docs/evidence-validity.md) |

## 可靠工程與適應性資源最佳化

本版強化設計理解與意圖傳達、架構忠實度與最低充分設計、自主解題與協作、證據有效性與重用、資源最佳化及交付一致性。維持四個工作階段。[方法工程與 Harness Engineering](docs/framework.md#method-and-harness-engineering) 說明人類權責、方法、執行條件及原生能力的關係，不代表已建立獨立 Harness 平台或證實效率提升。

## 各部分如何連結

```mermaid
flowchart LR
  H[人類目標與授權] --> W[工作流程管理]
  W --> S[工作方法與技能]
  W --> A[AI 協作與任務管理]
  S --> E[軟體工程]
  A --> E
  S --> K[專業知識工程]
  A --> K
  E --> T[測試套件維護]
  E --> D[開發產物管理]
  T --> R[證據與審查]
  D --> R
  E --> R
  K --> R
  R --> L[人類判斷與學習]
  L --> H
```

## 開始使用

依專案目標、有效規格及授權，選取需要的方法。已知適用方法直接讀取；未知才查索引。主文件以英文呈現，技能正文使用繁體中文，搭配英文觸發描述。支援原生 Skill 的環境依其正式接入方式使用，否則提供實際文件；必要引用須可取得，不假設自動載入。完整開發按需選用需求理解、任務規劃、實作與驗證、成果審查四個活動，簡單工作可合併。選擇合適的[任務範本](templates/task-brief.md)、[決策紀錄](templates/decision-record.md)或[審查範本](templates/review-report.md)，不強制填表。

**AI Agent 使用方式：** 建議保持完整 Repository 及原有目錄結構可供讀取，或明確提供所需的共用原則及引用方法。`SKILL.md` 採 Agent Skills metadata 格式，正文為繁體中文。前一版 v0.3.0 的隔離測試中，Vercel Labs Skills CLI 1.10.1 可列出全部 14 項技能，並將單項及整套技能複製安裝至專案；單項安裝缺少共用原則、其他技能及文件的引用，整套安裝仍缺少共用原則及文件的引用。本次16項候選技能尚未重做該安裝試驗。可列出或安裝不等於 Agent 已載入、選用、獲得授權或證實方法有效。

## 相關研究

[AI-assisted Professional Development（APD）](https://github.com/yolin9202002-rgb/ai-assisted-professional-development) 探索如何透過 AI 適應式對話，將個人經歷轉化為有結構、可重用的專業知識。兩項獨立專案都以增強人類能力並保有人類主導權為目標，可各自使用。

## 證據與公開

工程改善 Lab 記錄軟體合約結果；協作與知識工程案例是虛構的書面示範，並非模型實測或真實企業案例。16 項候選技能依 Workflow Library V0.14 R3 Rev2 適配公開版。先前私人實務提供改善經驗，但新版的遵循率、品質、成本、控制及人類學習效益尚無公開比較證據。AI 輔助產出不等於人類可保有的能力。方法成效應依[評估規格](docs/evaluation-protocol.md)另行評估。不得將測試成功等同於技能因果效益。

[整體框架](docs/framework.md) · [方法來源與歸屬](docs/method-sources.md) · [來源索引](REFERENCES.md) · [第三方聲明](THIRD_PARTY_NOTICES.md) · [版本紀錄](CHANGELOG.md) · [MIT 授權](LICENSE) · [v0.4.0 版本說明](docs/release-v0.4.0.md)
