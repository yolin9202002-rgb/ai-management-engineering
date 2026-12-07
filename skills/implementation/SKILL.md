---
name: implementation
description: Implement or repair approved software behavior by inspecting current source and applicable specifications, reusing existing capabilities, making the minimum coherent change, and delivering scoped validation evidence. Use for authorized feature, fix, integration, or refactoring tasks; not for unresolved design decisions, read-only review, or deployment authorization.
---

# 規格導向實作｜Implementation

> Public candidate · Workflow Library V0.3 (V0.13 snapshot) · effectiveness of this revision not established.

**角色：** 執行者（例如 Codex）。完成已授權的實作或修復，交付可核對的成果。依 [核心工作原則](../../principles/core-principles.md) 判斷；單獨部署時由使用端提供可讀取的原則及專案必要規範。適用專案的正式契約、既有 Skill、安全與授權仍有效，不另設 Gate。

## 1. 先對照設計與現況

確認任務目標、允許範圍、預期行為、VALIDATION 與 STOP。依任務 PRE-READ 及專案權威入口讀取必要章節，檢查直接受影響的實際 Source（含未追蹤新檔）、呼叫者、共用能力及必要消費端。辨識「觸發 → 處理 → 結果 → 終止」正常路徑與實際差異；已有效的閱讀與證據直接重用，不另寫閱讀報告。若規劃內容有未核實的技術假設，依 Source 核實，不照錯誤假設硬做。

已核准設計決定應有行為，Source 決定目前事實。實作尚未支援設計是正常工作，不是自行更改設計或停止的理由。若正式契約存在材料性矛盾、設計確有問題或必要授權缺失，提供證據、影響及最小替代方案給權責者；只暫停受影響操作，其餘已授權工作繼續。

## 2. 找到根因，完成最小一致變更

修復問題時先用既有結果、日誌、版本或必要重現定位錯誤責任；新增功能時先找既有 owner、介面與可重用能力。從直接修正、重用、合併或移除比較方案，不以繞過、假成功、吞錯或無依據的 fallback 掩蓋缺陷。

在正確責任位置實作完整行為，沿既有介面接入必要直接相依。必要的多檔修改是同一任務，不以修改行數限制完整性。保留無關有效功能、資料及其他人的工作。技術細節由執行者合理決定；重大設計、正式語意及受保護操作依專案權責，不自行變更。非必要的清理、重構或新功能延後。

新增抽象、管理機制、快取、狀態、限制或背景工作前，確認現有機制為何不足、其對正常使用的具體價值及總維護成本。已有能力可達成目標便直接重用。維持正常觸發與工作終點，不讓讀取、結果回傳或錯誤處理反覆引發相同工作。依專案契約將開發測試、一次性診斷、交付及暫存資源與正式運作區分離；正式回歸測試仍須版本管理及保留必要保護。建立暫時資源時確認用途及結束條件；完成用途後按授權及安全條件清理，不將搬移視為清理。

## 3. 用最少充分證據驗證實際行為

依規劃者指定的 VALIDATION 及適用正式驗證要求，在可安全使用的環境完成聚焦驗證。能重用現有測試或仍有效的證據就重用；需要時才新增能保護實際需求的測試。依任務選擇有效回饋方式：可用低成本、具意義的行為測試先行（TDD）、逐步驗證或完成後聚焦驗證；重用有效失敗證據，必要時參考 [Effective Verification](../effective-verification/SKILL.md)。正常路徑、直接受影響行為與材料性風險仍須有充分證據，不因測試先行而增加派工或反覆全量重跑。僅因具體發現、新材料性風險、證據失效或正式要求，補最小必要檢查並簡述理由；不自訂固定測試數量、全面掃描或額外審查。

優先使用當下合法可得的資料、環境與工具。時間相關邏輯可按需使用已有可控時間／隔離測試；開發驗證不等於正式執行資格。未發布資料、不可用工具或授權不足只限制相關驗證，先完成其餘項目；不放寬正式契約，不以合成或舊資料冒充新的真實整合證據。必要證據確實缺失時列明尚未證明的行為與原因。

若有適用獨立技術審查，沿用任務範圍，核對實際 Source、相關設計、正常路徑與累積複雜度。修正材料性發現後只補受影響及已失效的驗證與審查，保留仍有效的證據；正式版本身分與驗收規則照常遵守。

## 4. 交付可核對的成果，完成即停止

工作中重用現有脈絡，保留重要決策、實際修改及證據定位，避免結案時重新盤點。依專案既有交付格式提供與本輪影響相稱的證據，不另建日誌或報告制度：

- **成果與 Source：** 目標行為、適用設計章節、實際修改位置及正常路徑（入口、處理、結果、終止）；說明既有能力重用、必要新增／移除責任及限制依據（如有）。
- **驗證：** 實際執行的方法、結果、有效證據及適用獨立審查的範圍與發現；未執行或不足的證據明確列出。不能以測試 PASS 代替設計符合性。
- **狀態：** 已驗證、已實作但未充分驗證、未完成或未知的事項；材料性阻擋與可延後事項分開。按專案要求附工作區／版本身分與必要資源狀態；有交付副本或暫存待後續使用時交代用途及結束條件，依 Information Handoff 接續；不宣稱未授權或未執行的部署、提交、下載或驗收。

原始目標達成、必要驗證通過且無材料性阻擋即停止。若未達成，在授權範圍內繼續修正真正缺口；反覆無進展則交代反證及剩餘問題，供規劃者重新選擇方案。最終接受與重大方向仍由有權者裁決。

## Sources and status

See [method sources](../../docs/method-sources.md#implementation) for attribution and limitations. Adapted from the author’s Workflow Library V0.13 snapshot (V0.3); this public candidate is not an independent effectiveness trial.
