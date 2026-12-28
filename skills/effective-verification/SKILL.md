---
name: effective-verification
description: Select and design sufficient behavioral tests and direct verification for approved software changes. Use when choosing verification methods, testing important logic or regressions, reviewing test quality, or resolving evidence gaps; use test-first development only where a fast meaningful feedback loop is suitable.
---

# 測試驅動開發與有效驗證｜TDD & Effective Verification

> v0.6.0 Public Release｜selected source revision V0.9｜待實際試行

依 [核心工作原則](../../principles/core-principles.md) 與正式專案契約。此 Skill 提供驗證技術與測試設計方法，供 Task Planning、Implementation、Review 按需使用；不取代既有驗收、獨立審查或授權，不新增 Gate。Systematic Debugging 負責定位根因，System Understanding & Impact Analysis 負責辨識影響，本文負責選擇與建立有效證據。

## 1. 先決定要證明什麼，再選驗證方法

由核准需求、正常路徑及材料性風險確定可觀測行為、獨立預期與充分證據。重用適用證據前核對實際執行對象、版本、環境、資料、契約及受影響相依；差異不改變所證行為且符合正式要求才可沿用。只補受影響、失效、具體新風險或正式要求的部分；不以數量、覆蓋率或全綠代替品質。

依風險選最低充分方式：清楚的公式或業務邏輯用快速行為測試；未知錯誤先重現；資料、保存或跨模組契約用必要整合驗證；UI 用實際畫面與操作；純文件用直接內容核對；效能用可比條件測量。必要時組合 Source 查核與實際行為證據，不能以一種證據冒充另一種。正式高風險、資料安全、版本、必要人工與獨立驗證要求照常適用。

選用現有測試時，從本輪待證行為與實際變更責任定位既有案例及已可用的 Runner；重用已核實的 interpreter、工作目錄、設定、測試入口與隔離環境，不為每輪重建腳本或初始化環境。以原生指定案例／名稱／既有標記選測，必要時才收集候選清單；例如已確認可用 pytest 時，`python -m pytest -q path/to/test_file.py::test_case --tb=short` 是指定案例與精簡輸出的示例（依專案實際入口替換，不是固定命令）。按直接影響及必要相依擴展；已有適用證據則不重跑。大型 fixture 由程式使用，模型只取相關資料條件、案例及必要 helper；正常輸出取結果摘要，失敗保留預期／實際值、錯誤類型及必要定位，摘要不足時直接回取原文。不因縮短輸出遺失反例、收集錯誤或重要警告。既有方法不足才新增驗證；確需改變測試資產才用 Test Suite Engineering。

## 2. 讓測試保護需求，而非綁定實作

優先在穩定且有意義的行為介面觀察輸入、輸出、狀態、副作用與失敗結果；依真正的正式責任選測試層級，不為測試私有函式擴大公開介面。內部結構合理重構、正式行為不變時，測試不應因無關的名稱或呼叫順序失敗；若責任、順序、工作次數或不應發生的運算、讀寫、副作用本身是必要契約，則用可直接辨識違反的證據保護，例如測試內呼叫計數、既有可用追蹤或必要 Source 核對。結果未變或回報重用不等於未重新運算。依會實質改變預期結果、資格、狀態轉換、失敗機制或副作用的條件選取代表性情境；已證明適用的等價行為重用證據，有實質差異才補驗，按契約選足以暴露累積負擔的資料。涉及合法暫緩或恢復時，同時核對必要保護與正常完成能力，保留必要安全及失效處理。不為此建立永久監控、任意量化限制或固定 benchmark。

預期值來自核准規格、獨立推導的算例、已核實參考資料或有效既有行為；不要重用受測公式產生自己的標準答案、以現有錯誤輸出當基準，或在失敗後為取得 PASS 放寬斷言、更新快照、跳過測試或改寫正式規格。核實測試確實執行且可辨識違反契約的情境。替身優先放在外部依賴及不可控邊界，使用既有隔離機制；不模擬掉本輪要證明的行為。合成、歷史或可控時間資料只證明實際覆蓋的條件，不冒充真實整合或正式運作資格。

### 判定基準、不變條件與測試失真

由正式契約、獨立可推導範例、領域不變條件或可核對參考結果取得預期；不能直接把待測程式的輸出當成正確答案。例：庫存異動後的總量應等於起始量加上有效異動，不以同一計算函式同時產生實際與預期。對關鍵檢查使用代表性的正反例，必要時證明已知缺陷會使檢查失敗。檢視是否跳過必要案例、弱化斷言、吞掉例外或以 mock 取代欲驗證的真正責任。合乎新核准行為的測試變更仍然有效；不要為保護舊測試而保留錯誤產品行為。

## 3. 按需採用 TDD 的短回饋循環

已確認行為、有適當介面且回饋成本低時，可採一個可觀測行為 → RED（測試因預期的缺失／缺陷而失敗）→ GREEN（最小完整實作使其通過）→ 必要的結構改善。每一小段由上一段證據決定，避免先批量建立猜測性測試、提前設計未需功能或一個測試就重新派工。必要的重構在同輪適合時機處理，重用相關驗證。既有有效失敗證據可重用；若新功能尚無合理測試入口，直接選更有效的方法，不強迫為了 TDD 新建架構。慢速 UI／端到端測試可在行為完成後聚焦執行，不以反覆完整重跑取代快速回饋。

測試邊界及必要情境依已核准設計與任務 VALIDATION 決定，合理技術細節可自行處理；只有重大未決契約才請權責者決策，不要求逐項確認測試。失敗先釐清是實作、測試期待、測試環境還是觀測方法出錯，以證據修正；不得只追求變綠。

## 4. 管理測試價值與驗證成本

正式測試需新增、演進、參數化、重用 fixture、合併或退役時，按需用 [Test Suite Engineering & Maintenance](../test-suite-engineering-maintenance/SKILL.md)。本輪不重跑有效測試不等於可永久刪除；一次性診斷不自動成為正式測試。

## 5. 以證據而非 PASS 收斂

依 VALIDATION 交付可核對的實際行為與必要 Source 證據，區分直接觀測、既有證據、隔離測試、推論與未驗證項目，說明適用範圍及缺證對裁決的影響。核對目標行為、責任與契約；測試數量、編譯成功或 Agent 自述不代替證據，局部或隔離結果不得冒充正常使用。當下合法可得的證據先完成，不因未來事件無故等待。

核對實際執行身分、範圍、執行／通過／失敗／跳過及必要失敗定位，沿既有成果回饋傳遞，不另製報告。選測、快取命中或退出碼本身不是待證行為已執行的證據；例如 pytest `--lf` 只重跑已知失敗，無失敗紀錄時預設可能全跑，`--lf --last-failed-no-failures none` 則可能零執行且成功退出。只在符合本輪目標及快取條件時用失敗重跑；零執行、skip、xfail、收集／環境錯誤或截斷結果，均依實際含義及缺證影響判斷，不把未執行或未證明的行為當 PASS。既有有效證據及正式要求可支持不重跑，但須明確區分。

必要證據充分即停止驗證；未達標僅補真缺口，遵守任務 STOP 與正式驗收契約，不為迎合停止條件弱化真實驗收。執行者交付證據，成果接受依 Review 及專案權責，不以測試 PASS 代替產品驗收。

## Sources and status

See [method sources](../../docs/method-sources.md#effective-verification) and [v0.6.0 selected adaptations](../../docs/method-sources.md#v060-selected-adaptations) for attribution and limitations. Selected public adaptation of the author’s method revision V0.9; not a full upstream copy or an independent effectiveness trial. Earlier public text and attribution are retained where applicable.
