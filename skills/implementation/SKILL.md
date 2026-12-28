---
name: implementation
description: Implement or repair approved software behavior by inspecting current source and applicable specifications, reusing existing capabilities, making the minimum coherent change, and delivering scoped validation evidence. Use for authorized feature, fix, integration, or refactoring tasks; not for unresolved design decisions, read-only review, or deployment authorization.
---

# 規格導向實作｜Implementation

> v0.6.0 Public Release｜selected source revision V0.11｜待實際試行

**角色：** 執行者（例如 Codex）。完成已授權的實作或修復，交付可核對的成果。依 [核心工作原則](../../principles/core-principles.md) 判斷；單獨部署時由使用端提供可讀取的原則及專案必要規範。適用專案的正式契約、既有 Skill、安全與授權仍有效，不另設 Gate。

## 1. 先對照設計與現況

確認任務目的、設計意圖與本輪在架構中的責任、允許範圍、預期行為、VALIDATION 與 STOP。依任務 PRE-READ 及專案權威入口讀取必要章節，檢查直接受影響的實際 Source（含未追蹤新檔）、呼叫者、共用能力及必要消費端。辨識「觸發 → 處理 → 結果 → 終止」正常路徑與實際差異；已有效的閱讀與證據直接重用，不另寫閱讀報告。若規劃內容有未核實的技術假設，依 Source 核實，不照錯誤假設硬做。

已核准設計決定應有行為，Source 決定目前事實。實作尚未支援設計是正常工作，不是自行更改設計或停止的理由。若正式契約存在材料性矛盾、設計確有問題或必要授權缺失，提供證據、影響及最小替代方案給權責者；只暫停受影響操作，其餘已授權工作繼續。

## 2. 找到根因，完成最小一致變更

修復問題時先用既有結果、日誌、版本或必要重現定位錯誤責任；新增功能時先找既有 owner、介面與可重用能力。從直接修正、重用、合併或移除比較方案，不以繞過、假成功、吞錯或無依據的 fallback 掩蓋缺陷。

在正確責任位置實作完整行為，沿既有介面接入必要直接相依。必要的多檔修改是同一任務，不以修改行數限制完整性。保留無關有效功能、資料及其他人的工作。技術細節由執行者合理決定；重大設計、正式語意及受保護操作依專案權責，不自行變更。非必要的清理、重構或新功能延後。

新增抽象、管理機制、快取、狀態、限制或背景工作前，確認現有機制為何不足、其對正常使用的具體價值及總維護成本。已有能力可達成目標便直接重用。維持正常觸發與工作終點，不讓讀取、結果回傳或錯誤處理反覆引發相同工作。依專案既有目錄及工具設定隔離開發產物與正式運作；建立、重用、保存與安全退役依 [Development Artifact Lifecycle Management](../development-artifact-lifecycle-management/SKILL.md)。正式回歸測試仍須版本管理及保留必要保護。

在核准設計及授權內，執行者直接完成一般技術實作、除錯與修正，不逐項等待指示。發現重大責任、正式契約或授權衝突時才交原權責者裁決。優先修正既有共同機制，避免為了預防假設情境新增服務、介面或配置。程式註解保留不能由程式直接理解的原因、領域語意、不變條件、限制及陷阱；不重述顯而易見的程式行為，保留法律與工具所需註記。

## 3. 用最少充分證據驗證實際行為

依 VALIDATION 與正式要求，在合法環境取得正常路徑、受影響行為及材料性風險的充分證據。重用適用測試與證據；依任務選擇有意義的測試先行、逐步或完成後聚焦驗證，重用有效失敗證據；需要選擇方法或補證時，按需用 [TDD & Effective Verification](../effective-verification/SKILL.md)。需演進正式測試資產才按 [Test Suite Engineering & Maintenance](../test-suite-engineering-maintenance/SKILL.md) 處理，優先重用既有保護。僅因具體發現、新材料性風險、證據失效或正式要求補驗並簡述理由；不例行全量重跑、固定測試數量或增設審查。

使用實際可得且獲授權的資料、環境與工具，必要時重用可控時間或隔離測試。區分開發證據與正式運作資格，不以替代資料冒充真實結果。未發布資料、工具不可用或授權不足時，列出未證行為與原因，只限制相依工作，先完成其餘項目，不放寬正式契約。

保留適用獨立技術審查，針對實際 Source、設計、正常路徑及累積複雜度提供證據。修正材料性發現後依影響及適用版本核對證據，重用仍有效部分，只補受影響、失效或正式要求的驗證與審查。

## 4. 交付可核對的成果，完成即停止

工作中重用現有脈絡，保留重要決策、實際修改及證據定位，避免結案時重新盤點。依專案既有交付格式主動說明如何達成目的，使規劃者能掌握實際結構並正確安排後續；簡單修改用短回饋，重要責任變動才補必要細節。不另建日誌或報告制度：

- **成果與 Source：** 目標行為、適用設計章節、實際修改位置、採用方法及正常路徑（入口、處理、結果、終止）；交代重用哪些機制，重要新增／修改／移除的結構與責任、實際資料／呼叫關係，與原設計的材料性差異及其依據（如有）。必要新限制說明理由；不得把未裁決的正式設計變更當成既定成果。
- **驗證：** 實際執行的方法、結果、證據支持的行為、適用候選及材料性條件；說明仍有效的既有證據及適用獨立審查範圍。若後續又有修改或整合，交代影響證據的實際差異及已補證／未證部分。沿現有成果回報按需附版本、工作樹或實物定位，不另建清冊；不能以測試 PASS 代替設計符合性。
- **狀態：** 已驗證、已實作但未充分驗證、未完成或未知的事項；材料性阻擋與可延後事項分開。按專案要求附工作區／版本身分與必要資源狀態；有交付副本或暫存待後續使用時交代用途及結束條件，依相應產物管理及 Information Handoff 方法接續；不宣稱未授權或未執行的部署、提交、下載或驗收。

例如回饋「沿既有 Reader 接入共用介面，策略只做運算；移除重複資料資格判斷，實際呼叫為 Reader → 共用介面 → 策略（附相關 Source 位置）；正常結果及必要風險反例已驗，正式跨日尚未驗證。」此為虛構的回饋示例，不代表任何產品已實作或驗收。傳達可核對的工程決定與事實，不輸出逐步思考或完整工具日誌。

原始目標達成、必要驗證通過且無材料性阻擋即停止。若未達成，在授權範圍內繼續修正真正缺口；反覆無進展則交代反證及剩餘問題，供規劃者重新選擇方案。最終接受與重大方向仍由有權者裁決。

## Sources and status

See [method sources](../../docs/method-sources.md#implementation) and [v0.6.0 selected adaptations](../../docs/method-sources.md#v060-selected-adaptations) for attribution and limitations. Selected public adaptation of the author’s method revision V0.11; not a full upstream copy or an independent effectiveness trial. Earlier public text and attribution are retained where applicable.
