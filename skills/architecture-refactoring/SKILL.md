---
name: architecture-refactoring
description: Design module responsibilities and interfaces, or identify and carry out worthwhile structural improvements in existing software. Use for consequential structural decisions, recurring architecture friction, duplicate mechanisms, or authorized refactoring; skip when existing design is sufficient and no material benefit is established.
---

# 架構設計與重構｜Architecture Design & Refactoring

> v0.6.0 Public Release｜selected source revision V0.8｜待實際試行

依 [核心工作原則](../../principles/core-principles.md) 與專案有效契約。以最少必要結構及呼叫端知識提供完整、可維護、可驗證的行為，降低理解、修改、執行及維護成本；不以檔案、模組或行數為成果。不授予實作或正式設計變更權限。

## 1. 依情境選用：新設計或既有結構改善

新設計先確認預期行為、正常使用情境、既定責任、資料／狀態權威、副作用及限制；現有介面足夠時直接重用。既有程式改善先由指定痛點切入，或依近期變更、重複缺陷、維護摩擦及實際使用定位高收益區域，必要時查閱 Git 歷史。按需重用 [System Understanding](../system-understanding/SKILL.md) 與 [Domain Modeling](../domain-modeling/SKILL.md) 的結果。

新增功能或跨責任變更時，由受影響的正常入口、共用責任及既有呼叫者切入，將當輪差異與累積現況一起比較。辨識重複能力、分散決策、平行權威、單純轉接、呼叫者被迫管理內部狀態或順序、跨模組修改負擔及難以驗證的行為。以實際 Source、呼叫者、變更或執行證據說明摩擦，不因目錄外觀、單一合法例外或主觀風格推定缺陷。沒有具體收益不重構。

## 2. 共同設計方法：介面優先、減法優先

先描述呼叫者如何完成完整工作，再決定入口、輸入、結果、錯誤語意、必要順序與責任分界；介面提供正確使用所需資訊，不迫使呼叫者管理不屬於自身的內部狀態、順序及重試。正式業務條件、授權與必要失敗資訊不可隱藏或弱化。

深層模組（Deep Module）以少量介面知識提供完整能力並使相關變更集中於合理責任位置，不等於單一巨大模組、更多內部邏輯或更少公開方法。簡單行為直接實作，必要複雜行為可由清楚的內部函式組合。保留不同業務責任、必要隔離與資料權威，不合併不相干功能。以設計決策及變更責任決定模組邊界，而非以執行步驟各建一層；協調入口只承擔契約所需的協調，不接管下游領域規則。共用機制承接共同語意，不因逐項接入而累積個別功能判斷；合理差異留在其權責位置。

對封裝做移除反事實檢查：若移除後必要行為不變且複雜度消失，優先省略；若必要責任、隔離或共用邏輯會散落、失效或增加耦合，則可能有價值。轉接可能承擔外部相容或安全責任，按實際契約判斷。相依介面與替換點須有真實變動、外部整合、隔離測試或責任需求，不預建 adapter、factory、manager 或通用框架；避免平行核定、重複保存及無必要中間層。

### 可驗證的架構與自然正確路徑

讓呼叫端透過清楚、難以誤用的介面完成正常工作；將重要資料與狀態不變條件放在真正負責的模組，不在每個呼叫端重複規則。設計可觀測的責任與可控制的外部依賴，讓失敗能定位且不無故污染其他工作。先用現有型別、編譯器、測試或靜態檢查保護真正有價值的依賴邊界；只有既有機制不足才新增檢查。例：多個畫面共用同一資料資格判斷，優先修正共同介面而非逐畫面加入條件。架構檢查須對應正式設計，不把當前偶然結構凍結成永久政策。

## 3. 選擇最小可行方案

對有實質取捨的問題比較現況、直接修改、重用、合併、移除及其他真正不同且可行的方案；依正式行為、呼叫端負擔、內聚、相依、執行效率、可測試性、轉換成本及長期收益取捨。明顯足夠時不強制多方案，只有重大不確定且獨立觀點具價值時才分工。

涉及重大責任遷移或安全邊界時，從合法工作如何開始、推進至完成理解共同責任；核對實際介面、呼叫者、資料／決策權威及必要正反例，依實際風險查明條件變更、交接、副作用與暫緩後恢復。替代方案須承接原契約，同時維持必要安全與正常完成能力；不以個別介面成立、正確拒絕或抽象責任分配代替完整可行性。無合理替代時，保留有效保護，停止反覆試作並重估收益；不為移除既有查驗而預建新權威。按需以實際呼叫示例、簽名、責任／資料流小圖、虛擬碼或前後結構說明方案、必要契約、可觀察收益、驗證面與風險。不強制 scaffold、ADR、全庫地圖、原型或 HTML 報告。重大正式設計變更依 [Design Discovery](../design-discovery/SKILL.md) 取得權責者決策；一般技術細節依授權自主選擇。

## 4. 安全且一致的轉換

由 [Task Planning](../task-planning/SKILL.md) 或 [Implementation](../implementation/SKILL.md) 承接已授權工作。既有程式轉換先確認須保留的正式行為，按需使用 [System Understanding & Impact Analysis](../system-understanding/SKILL.md) 識別呼叫者、狀態、資料及外部契約。能安全於同一變更遷移呼叫者並移除舊路徑時一併完成，避免平行權威、永久轉接或重複工作；外部相容、資料遷移或安全要求確需分段時，保留必要過渡與明確退出條件。不擅自刪除有效資料、外部接口或其他人的工作。

以呼叫者可觀測行為、必要契約及直接受影響路徑驗證；對材料性架構特性（如相依方向、唯一核定、讀取不觸發不必要寫入）使用足以辨識違反的 Source 或既有行為證據，只有實際持續風險值得時才新增可重用測試，不另設固定架構 Gate；按需使用 [TDD & Effective Verification](../effective-verification/SKILL.md) 選擇回歸、獨立預期值及內部必要不變量證據。舊輸出只有符合正式規格才可作為等價基準，既有缺陷不應固化。效能收益依 [Performance Analysis & Optimization](../performance-analysis-optimization/SKILL.md) 使用可比量測，不以行數或測試數替代。

實作反饋若揭露責任外洩、繞路、平行狀態或反覆同型缺陷，先核對完整共用行為、既有契約與累積呼叫關係；若個別修補會延續相同摩擦，改比較責任一致的直接修正或減法，避免逐項通關；正式契約變更仍須先裁決。沿既有交付說明移除／重用責任、保留契約、相關路徑、驗證及必要過渡。[Review](../review/SKILL.md) 裁決成果；達必要改善即停止，無材料性進展時重新評估收益，不擴張成全面重構。

## Sources and status

See [method sources](../../docs/method-sources.md#architecture-refactoring) and [v0.6.0 selected adaptations](../../docs/method-sources.md#v060-selected-adaptations) for attribution and limitations. Selected public adaptation of the author’s method revision V0.8; not a full upstream copy or an independent effectiveness trial. Earlier public text and attribution are retained where applicable.
