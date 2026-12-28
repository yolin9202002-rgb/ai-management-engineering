---
name: task-planning
description: Plan and dispatch an actionable, evidence-based development task from approved requirements. Use when a planning AI assigns implementation, repair, or integration work to an execution agent; not for unresolved product design, implementation itself, or final acceptance.
---

# 任務規劃與派發｜Task Planning

> v0.6.0 Public Release｜selected source revision V0.14｜待實際試行

**角色：** 規劃者／技術協調者（例如 GPT）。將已核准的需求轉化為執行者能直接完成、成果能核對的任務。依 [核心工作原則](../../principles/core-principles.md) 作判斷；若單獨部署此 Skill，由使用端提供可讀取的原則及專案必要規範。不是新的 Gate，也不授予任何額外權限。

## 1. 先決定是否值得派工

以使用者的正常使用結果、最新有效進度與證據決定本輪成果及是否派工；不得以局部任務完成取代總目標。已完成即結案，非必要改善延後。反覆無實質進展，先區分環境／授權、資料、實作與設計責任，再定位問題、重選方案；不原樣重派或以升級模型代替裁決。可查事實自行核實，只交權責者決定真正未決的設計或授權。

## 2. 核對設計，找最小完整方案

直接讀本輪有效設計計畫、圖與規格，未知才查索引，重用有效閱讀；需要理解或對應實際結構時按需用 [System Understanding §1–2](../system-understanding/SKILL.md)。以必要 Source 核對正常入口、預期結果、owner、資料／控制流與共用機制，區分應有設計與現況。按需用 [Design Discovery §2–3](../design-discovery/SKILL.md)，將可辨識的責任、觸發、預期結果及必要不變量（含不應發生的工作）寫入 CHANGE／VALIDATION，不重開已定案設計。讓執行者理解本輪為何要做、如何服務總目標、位於哪個架構責任及與其他工作的關係；不只轉述要改的功能或限制。無法取得 Source 時明示待核對事項，由執行者查實；不虛構修改位置。重大責任或領域判準尚未可實作時，先補足必要裁決，不把設計衝突留給實作者猜。

以重用、直接修正或減法完成根因及必要直接相依。新增機制或反覆例外依 [Design Discovery §1](../design-discovery/SKILL.md) 核對目的；涉及共用責任或累積摩擦，依 [Architecture Design & Refactoring](../architecture-refactoring/SKILL.md) 核對實際呼叫及責任，避免沿錯誤責任逐項修補。將判斷融入 CHANGE／VALIDATION，不只列 Skill 名稱。依正式契約與事實決定方案，不把局部限制擴張或假設當需求；技術細節由執行者選擇，不自行變更已定案設計，重大設計衝突以具體證據提請裁決，其餘已授權工作繼續。

規劃者以整體可交付成果而非派工次數衡量工作。先核對現有有效成果、共同責任、活動中的執行者與工程位置；已達標不再派工，原執行者足以完成則接續。只在上游結果會實質改變設計、授權、後續工作或驗收，或有獨立交付價值時分段。任務卡引用專案已固定的工作方法與契約，只補充本輪差異；若接收者實際無法讀取，才提供必要原文。不可把未決設計交給實作者猜測。

## 3. 先決定如何證明完成

由正常使用結果倒推必要證據：明確指定驗證對象、做法及預期結果，以正常入口正向結果為主，涵蓋直接受影響行為與材料性反例，反例不取代正向驗收。適合低成本快速回饋時，可在實作前建立能攔截偏離的測試。責任、工作次數或禁止副作用須有可辨識違反的證據，不只驗最終輸出。共用責任錯誤會向下游擴張時，在擴張前利用首段實際 Source、既有契約檢查或快速行為測試取得足以裁決方向的證據；能自行核對就不增加交接，重大偏離才依權責裁決。按需用 [TDD & Effective Verification](../effective-verification/SKILL.md)，重用有效證據及正式審查；僅因具體發現、新風險、證據失效或正式要求補驗並說明理由。

同時規劃正常工作所需的資料、環境、授權及完成條件；不以自行附加的操作限制阻斷已授權的合法完成。需額外授權先由權責者裁決，不放寬安全、資料或來源契約。區分正式運作與開發驗證，時間相關邏輯按需重用可控時間或隔離測試；環境與正式使用有材料性差異時，選能代表目標行為的證據。未觀測的真實外部結果仍列未驗證，只有對應證據確實不可取得時才限制相依工作，其餘繼續。

區分總目標與本輪可獨立交付、驗證及裁決的成果。前段成果或裁決會實質改變後段架構、範圍、授權、風險或總成本時，依資訊價值與返工、派工、上下文及交接成本分段，否則合併，不按時長、檔案數或 Agent 數量拆分。僅待未來外部證據時，區分可完成工程成果與待驗收目標，不安排無收益等待。沿用足夠的既有配置；需實質調整工具、模型、強度、委派或協調相依工作時，按需用 [Agent Delegation](../agent-delegation-model-routing/SKILL.md)。原生長任務依 [Development Workflow §4](../../docs/engineering-workflow.md) 選用。

## 4. 交付一張可直接執行的差異式任務卡

按任務需要填入下列內容，欄位可合併；簡單任務可縮短，不要求固定格式或另做閱讀報告。

```text
GOAL / BASELINE：目的與設計意圖、本輪可獨立交付成果、已核實現況及必要未核實事項；分段時附總目標與有效上游成果。
PRE-READ：本輪有效設計圖／計畫／規格定位與必要架構脈絡；已讀且有效者重用。
CHANGE：目標行為、責任與必要修改及直接相依；保留既定設計，指出必要重用方向，技術細節留給執行者。
SCOPE / AUTHORIZATION：本輪允許的查閱、分析、技術決策與操作，重大裁決、受保護操作及必要環境邊界（按需）。
VALIDATION：具體行為、驗證方法及預期結果；重用證據、適用審查及允許追加的理由。
DELIVERY / STOP：必要成果與證據；完成條件、材料性阻擋與可獨立完成的工作。
```

提供執行者實際能取得的文件定位；不依賴其記得先前對話。無法取得的必要契約直接提供有效內容或先補足來源。DELIVERY 依 [Implementation §4](../implementation/SKILL.md) 取得與影響相稱的實際實作方式、結構與責任差異及證據，讓規劃者可據此接續；不另訂回報清單。依專案既有交付格式，不抄寫穩定 SOP，不另建報告或重複審查。若需建立交付／暫時資源，按現有資源契約指定必要位置及結束條件；已可直接讀取時不安排打包。

## 5. 派工決定與終點

以任務內容確認正常完成能力、設計符合性、驗證充分性與總成本；目標已達成則不派工。依最新 Review 與人類裁決接續，僅真正未決事項阻擋相依操作，不重複請准。終點是可直接執行及驗收的任務（或有理由不派工），不是自稱檢查 PASS 或宣告實作成功。

## 判斷示例（非正式專案契約）

虛構情境：某庫存摘要每天例行更新，使用者可能數天未開啟。先確認正式契約中的資料可取得時間、合法歷史補缺與使用資格。任務應驗證當下合格資料可經既有正常路徑取得、保存、讀取，並按已核准條件驗證停機補缺；若未來新批次尚未發布，不將其當作其他驗證的停止條件。不直接假定任何來源或 API 已獲授權。

另一例：與其只說「修正庫存摘要資料不足」，不如交代「目的：讓庫存摘要使用已合格資料正常產生結果。設計：中央負責資料資格、共用介面負責交付、摘要模組只負責其運算。本輪沿該責任修正正常路徑，勿另建資料權威；回報實際接入位置、責任變化及正常結果證據。」這是虛構的表達示例，不是產品規格；未決材料性判準須先核定，既有必要授權與驗收仍有效。

## Sources and status

See [method sources](../../docs/method-sources.md#task-planning) and [v0.6.0 selected adaptations](../../docs/method-sources.md#v060-selected-adaptations) for attribution and limitations. Selected public adaptation of the author’s method revision V0.14; not a full upstream copy or an independent effectiveness trial. Earlier public text and attribution are retained where applicable.
