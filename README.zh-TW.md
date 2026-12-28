# Human-AI Engineering｜人機協同工程

**設計人與 AI 如何共同工作。**

*增強人類能力，而不讓渡人類主導權。*

> v0.6.0 正式發布｜Reliable & Sustainable AI Engineering 可靠且可持續的人機工程協作

獨立公開研究專案，以人機協作、工程管理與專業能力建構為主題，將實際問題及專業知識轉化為可重用的方法、專案工作流與可查證的工程成果。原以 AI Management & Engineering 名稱發布，Repository 網址及歷史版本不變。

**Human-led 人類主導 · Engineering-driven 工程方法 · Evidence-based 實證導向**

[English](README.md) · [研究架構](docs/framework.md) · [16 項可重用技能](docs/skills-index.md)

## 研究目的

AI 的價值不只是產出更多，而是協助人理解、學習、判斷、創造及實現原本難以完成的構想。本研究以科學探究、工程開發、品質管理及組織能力建置的觀點出發：理解原理、建立方法、解決問題、創造價值，累積可移轉的專業能力。當知識與產出成本改變，問題定義、專業判斷、跨領域協作及價值實現可能成為不同的工作瓶頸；這是研究假說，不代表特定人類能力永遠不會被取代。

人類主導權是目的，能力增強是價值，實質人類控制是必要條件。人保有設定目標、重大決策及改變方向的能力，AI 在適當授權內自主工作。研究追求更好的人機協同智慧，而非最高自動化程度或最多人工核准，並希望透過工作本身累積能力。

## 研究定位與貢獻

本研究由人類主導、AI 輔助，致力於人機協作方法的設計、整合、評估與持續演進。以成熟工程實務、公開研究及協作經驗為基礎，主要貢獻是將它們整合為一致、可適應、重視證據的工程體系，並明確呈現實際工作中的設計取捨；不宣稱底層技巧為本研究發明，也不主張全球首創。

區分外部概念、方法改編、自身整合設計與實證觀察。詳見[方法來源與貢獻](docs/method-sources.md#v060-selected-adaptations)與[評估規格](docs/evaluation-protocol.md)，不將候選設計或未公開觀察表述為已證實成果。

## 研究所建構的工程能力

| 能力 | 研究內容 |
| --- | --- |
| Workflow Composition 工作流組合 | 從通用方法建立基本工作流，依專案目的、權責及環境配置。 |
| Context Engineering 上下文工程 | 保留完整知識，精準取得當前判斷所需的原始資訊。 |
| Adaptive Reasoning 適應性推理 | 依不確定性、相依及錯誤代價配置資料準備、工具及推理能力。 |
| Architectural Fidelity 設計忠實度 | 對照正式責任、實際 Source 與正常行為，及早辨識重大偏離。 |
| Incremental Validation 增量驗證 | 重用有效證據及既有 Runner，保留缺陷偵測及必要獨立性。 |
| Project-local Capability 專案固定能力 | 固定版本及可讀入口，切換 Agent 時只補必要工作差異。 |
| Sustainable Engineering 可持續工程 | 優先解決根因及重用工程機制，依保存價值管理產物。 |
| Method Evolution 方法演進 | 從真實問題、成熟技術與實際證據改善方法，減少無必要工作。 |

## 系統架構

```mermaid
flowchart TD
  H[人類目的與權責] --> P[專案工作流配置]
  L[可重用原則與方法] --> B[基本工作流]
  B --> P
  P --> W[理解與設計 / 規劃變更 / 實作與驗證 / 審查與裁決]
  W --> E[實際成果與適用證據]
  E --> H
  E -->|重要經驗| L
```

**4 核心＋4 高頻＋8 按需能力。** 16 項方法形成軟體開發的基本能力組合，不是每輪必讀清單或新增階段。保留各專案必要契約。詳見[基本工作流](docs/engineering-workflow.md)、[圖書館設計](docs/skill-design.md)、[認知工作配置](docs/agent-collaboration.md#context-preparation-and-engineering-reasoning)。

## 七項研究

一個管理體系、兩項支援能力、四項專業應用，各研究入口連結實際方法及示範。

| 研究方向 | 主要問題 |
| --- | --- |
| [01 工作流程與品質管理](projects/01-workflow-management/README.md) | 專案工作方式與人類主導 |
| [02 工作方法與技能圖書館](projects/02-methods-skills-library/README.md) | 可重用與可組合的工作能力 |
| [03 AI 協作與任務管理](projects/03-agent-collaboration/README.md) | 認知工作與資源配置 |
| [04 軟體工程與技術管理](projects/04-software-engineering/README.md) | 設計忠實度與工程證據 |
| [05 專業知識工程與經驗建模](projects/05-knowledge-engineering/README.md) | 可移轉的知識與判斷能力 |
| [06 測試套件工程與維護](projects/06-test-suite-engineering/README.md) | 長期行為保護與增量驗證 |
| [07 開發產物生命週期管理](projects/07-artifact-lifecycle-management/README.md) | 證據有效性與交付一致性 |

## 研究實作與成果

| 成果 | 可以深入了解的內容 |
| --- | --- |
| [工程改善 Lab](examples/engineering-improvement-lab/README.md) | 可執行的虛構維護登錄系統：用同一組測試比較行為修正與責任收斂。 |
| [證據有效性示範](examples/engineering-improvement-lab/docs/evidence-validity.md) | 相同 Commit 不一定代表相同工作樹；不同 Commit 也可能有相同 Tree。 |
| [Agent 協作示範](examples/agent-collaboration-demo/README.md) | 透過書面合成情境理解協作、成果及有界裁決。 |
| [知識工程示範](examples/knowledge-engineering-demo/README.md) | 透過書面合成情境理解經驗如何形成可移轉知識。 |
| [增量驗證與技術取捨](projects/06-test-suite-engineering/README.md#incremental-validation-and-technology-selection) | 為何優先運用原生選測及輸出控制，何時才值得評估額外工具。 |

Lab 只需要 Python 標準函式庫。基準版15項測試中有1項已知錯誤，改善版同一契約15項均通過；另提供指定案例的精準執行示例。書面案例不是已執行的 Agent 實驗，技術取捨研究也不是實際效能比較。

## 讓 AI 協助深入研究與應用

持續使用時，依[專案固定接入](docs/skill-design.md#project-local-adoption)建立可讀入口及採用版本，不假定不同平台共享本機檔案或歷史對話。

可以讓具備 Repository 存取能力的 AI 研讀此研究、解釋方法與理由，並依自身工作需要提出改善。例如：

> 請閱讀本 Repository 的 README 與研究架構，再依我的任務選擇相關方法及一個代表性案例。說明其設計理由、適用條件、必要前提、證據與限制，與我現有的工作方式比較。區分已示範及待驗證的成果，提供實際檔案與章節定位。不要將本 Repository 當作修改我的專案或安裝工具的授權。

實際應用仍由自己的專案目的、核准設計及授權出發，讀取[核心原則](principles/core-principles.md)及[適用技能](docs/skills-index.md)，保持原始目錄可讀取，或提供適用 `SKILL.md` 及必要引用。技能正文為繁體中文，搭配英文選用 metadata。原生 Skill 安裝依實際平台能力核實。按需使用[任務](templates/task-brief.md)、[決策](templates/decision-record.md)、[審查](templates/review-report.md)或[知識紀錄](templates/knowledge-record.md)範本。不強制安裝工具、模型配置或新管理器。

<details>
<summary>原生技能相容性與歷史安裝觀察</summary>

v0.3.0 隔離測試曾用 Vercel Labs Skills CLI 1.10.1 列出14項技能並複製單項及整套。單項缺少共用原則、其他技能與文件的引用；整套仍缺共用原則及文件。v0.4.0、v0.5.0 與 v0.6.0 的16項技能均未重做該安裝試驗。可列出或安裝不等於 Agent 已載入、選用、獲授權或證實方法有效。應保持完整目錄或明確提供引用原件。

</details>

## 成果界線與研究演進

公開 v0.4.0 已建立七項研究及16項方法。v0.6.0 正式版保留既有 ID，選取更新11項方法，精煉工作流、專案固定接入及工程產物生命週期。不新增工具依賴、安裝器或審查 Gate。不公開私人專案設定及原始證據。合成 Lab 證明特定軟體契約行為，書面示範說明應用方式，均不證明新版方法的因果效益、Token 節省、人類控制或學習成效。詳見[評估規格](docs/evaluation-protocol.md)、[方法來源](docs/method-sources.md)、[版本說明](docs/release-v0.6.0.md)、[變更紀錄](CHANGELOG.md)。

相關研究：[AI-assisted Professional Development（APD）](https://github.com/yolin9202002-rgb/ai-assisted-professional-development) 研究如何透過適應式 AI 對話將經驗轉化為可重用專業知識。兩項專案可獨立使用。

[研究來源](REFERENCES.md) · [第三方聲明](THIRD_PARTY_NOTICES.md) · [MIT 授權](LICENSE)
