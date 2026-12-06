# AI Management & Engineering｜AI 管理與工程實踐

以人類主導、工程方法與證據為基礎，將工作經驗轉化為可重用的技能、流程與專業知識；不是固定審查制度，也不是自主 Agent 執行平台。

[English](README.md) · [核心原則](principles/core-principles.md) · [技能索引](docs/skills-index.md)

| 研究方向 | 獨立入口 | 共用資源 |
| --- | --- | --- |
| 工作流程與品質管理系統 | [專案 01](projects/01-workflow-management/README.md) | [開發流程](docs/engineering-workflow.md)、[核心原則](principles/core-principles.md) |
| 工作方法與技能圖書館 | [專案 02](projects/02-methods-skills-library/README.md) | [圖書館管理](docs/skill-design.md)、[14 項技能](docs/skills-index.md) |
| AI 協作與任務管理 | [專案 03](projects/03-agent-collaboration/README.md) | [協作配置](docs/agent-collaboration.md)、[合成示範](examples/agent-collaboration-demo/README.md) |
| 軟體工程與技術管理 | [專案 04](projects/04-software-engineering/README.md) | [工程改善 Lab](examples/engineering-improvement-lab/README.md) |
| 專業知識工程與經驗建模 | [專案 05](projects/05-knowledge-engineering/README.md) | [知識方法](docs/knowledge-engineering.md)、[合成示範](examples/knowledge-engineering-demo/README.md) |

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
  E --> R[證據與審查]
  K --> R
  R --> H
```

## 開始使用

依專案目標、有效規格及授權，選取需要的方法。已知適用方法直接讀取；未知才查索引。主文件以英文呈現，技能正文使用繁體中文，搭配英文觸發描述。支援原生 Skill 的環境依其正式接入方式使用，否則提供實際文件；必要引用須可取得，不假設自動載入。完整開發按需選用需求理解、任務規劃、實作與驗證、成果審查四個活動，簡單工作可合併。選擇合適的[任務範本](templates/task-brief.md)、[決策紀錄](templates/decision-record.md)或[審查範本](templates/review-report.md)，不強制填表。

## 證據與公開

工程改善 Lab 記錄軟體合約結果；協作與知識工程案例是虛構的書面示範，並非模型實測或真實企業案例。14 項候選技能的接入、遵循率、成本與效益尚未完成獨立驗證。方法成效應依[評估規格](docs/evaluation-protocol.md)另行評估。不得將測試成功等同於技能因果效益。

[整體框架](docs/framework.md) · [方法來源與歸屬](docs/method-sources.md) · [來源索引](REFERENCES.md) · [第三方聲明](THIRD_PARTY_NOTICES.md) · [版本紀錄](CHANGELOG.md) · [MIT 授權](LICENSE) · [v0.2.0 版本說明](docs/release-v0.2.0.md)
