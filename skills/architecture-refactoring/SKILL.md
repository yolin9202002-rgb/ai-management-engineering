---
name: architecture-refactoring
description: Design module responsibilities and interfaces, or identify and carry out worthwhile structural improvements in existing software. Use for consequential structural decisions, recurring architecture friction, duplicate mechanisms, or authorized refactoring; skip when existing design is sufficient and no material benefit is established.
---

# 架構設計與重構｜Architecture Design & Refactoring

> Public candidate · Workflow Library V0.2 (V0.13 snapshot) · effectiveness of this revision not established.

依 [核心工作原則](../../principles/core-principles.md) 與專案有效契約。以最少必要結構及呼叫端知識提供完整、可維護、可驗證的行為，降低理解、修改、執行及維護成本；不以檔案、模組或行數為成果。不授予實作或正式設計變更權限。

## 1. 依情境選用：新設計或既有結構改善

新設計先確認預期行為、正常使用情境、既定責任、資料／狀態權威、副作用及限制；現有介面足夠時直接重用。既有程式改善先由指定痛點切入，或依近期變更、重複缺陷、維護摩擦及實際使用定位高收益區域，必要時查閱 Git 歷史。按需重用 [System Understanding](../system-understanding/SKILL.md) 與 [Domain Modeling](../domain-modeling/SKILL.md) 的結果。

辨識重複能力、分散決策、平行權威、單純轉接、呼叫者被迫管理內部狀態或順序、跨模組修改負擔及難以驗證的行為。以實際 Source、呼叫者、變更或執行證據說明摩擦，不因目錄外觀、單一合法例外或主觀風格推定缺陷。沒有具體收益不重構。

## 2. 共同設計方法：介面優先、減法優先

先描述呼叫者如何完成完整工作，再決定入口、輸入、結果、錯誤語意、必要順序與責任分界；介面提供正確使用所需資訊，不迫使呼叫者管理不屬於自身的內部狀態、順序及重試。正式業務條件、授權與必要失敗資訊不可隱藏或弱化。

深層模組（Deep Module）以少量介面知識提供完整能力並使相關變更集中於合理責任位置，不等於單一巨大模組、更多內部邏輯或更少公開方法。簡單行為直接實作，必要複雜行為可由清楚的內部函式組合。保留不同業務責任、必要隔離與資料權威，不合併不相干功能。

對封裝做移除反事實檢查：若移除後必要行為不變且複雜度消失，優先省略；若必要責任、隔離或共用邏輯會散落、失效或增加耦合，則可能有價值。轉接可能承擔外部相容或安全責任，按實際契約判斷。相依介面與替換點須有真實變動、外部整合、隔離測試或責任需求，不預建 adapter、factory、manager 或通用框架；避免平行核定、重複保存及無必要中間層。

## 3. 選擇最小可行方案

對有實質取捨的問題比較現況、直接修改、重用、合併、移除及其他真正不同且可行的方案；依正式行為、呼叫端負擔、內聚、相依、執行效率、可測試性、轉換成本及長期收益取捨。明顯足夠時不強制多方案，只有重大不確定且獨立觀點具價值時才分工。

按需以呼叫示例、簽名、責任／資料流小圖、虛擬碼或前後結構說明目標方案、必要契約、可觀察收益、驗證面與風險。不強制 scaffold、ADR、全庫地圖、原型或 HTML 報告。重大正式設計變更依 [Design Discovery](../design-discovery/SKILL.md) 取得權責者決策；一般技術細節依授權自主選擇。

## 4. 安全且一致的轉換

由 [Task Planning](../task-planning/SKILL.md) 或 [Implementation](../implementation/SKILL.md) 承接已授權工作。既有程式轉換先確認須保留的正式行為，按需使用 [System Understanding & Impact Analysis](../system-understanding/SKILL.md) 識別呼叫者、狀態、資料及外部契約。能安全於同一變更遷移呼叫者並移除舊路徑時一併完成，避免平行權威、永久轉接或重複工作；外部相容、資料遷移或安全要求確需分段時，保留必要過渡與明確退出條件。不擅自刪除有效資料、外部接口或其他人的工作。

以呼叫者可觀測行為、必要契約及直接受影響路徑驗證；按需使用 [Effective Verification](../effective-verification/SKILL.md) 選擇回歸、獨立預期值及內部必要不變量證據。舊輸出只有符合正式規格才可作為等價基準，既有缺陷不應固化。效能收益依 [Performance Analysis & Optimization](../performance-analysis-optimization/SKILL.md) 使用可比量測，不以行數或測試數替代。

實作反饋若揭露責任外洩、繞路、平行狀態或大量同類特例，重新核對介面及責任，優先局部修正或減法；正式契約變更仍須先裁決。沿既有交付說明移除／重用責任、保留契約、相關路徑、驗證及必要過渡。[Review](../review/SKILL.md) 裁決成果；達必要改善即停止，無材料性進展時重新評估收益，不擴張成全面重構。

## Sources and status

See [method sources](../../docs/method-sources.md#architecture-refactoring) for attribution and limitations. Adapted from the author’s Workflow Library V0.13 snapshot (V0.2); this public candidate is not an independent effectiveness trial.
