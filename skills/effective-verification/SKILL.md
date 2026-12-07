---
name: effective-verification
description: Select and design sufficient behavioral tests and direct verification for approved software changes. Use when choosing verification methods, testing important logic or regressions, reviewing test quality, or resolving evidence gaps; use test-first development only where a fast meaningful feedback loop is suitable.
---

# 測試驅動開發與有效驗證｜TDD & Effective Verification

> Public candidate · Workflow Library V0.3 (V0.13 snapshot) · effectiveness of this revision not established.

依 [核心工作原則](../../principles/core-principles.md) 與正式專案契約。此 Skill 提供驗證技術與測試設計方法，供 Task Planning、Implementation、Review 按需使用；不取代既有驗收、獨立審查或授權，不新增 Gate。Systematic Debugging 負責定位根因，System Understanding & Impact Analysis 負責辨識影響，本文負責選擇與建立有效證據。

## 1. 先決定要證明什麼，再選驗證方法

從核准需求、正常操作路徑及材料性失敗風險，確定驗證對象、可觀測行為、獨立預期結果及足以支持裁決的證據。先核對既有測試／證據是否適用目前版本、環境、行為及相依；可重用便不重新建立或執行。只重跑受影響或失效的部分與正式要求，不以測試數量、覆蓋率或全綠作為品質代理指標。

依風險選最低充分方式：清楚的公式或業務邏輯用快速行為測試；未知錯誤先重現；資料、保存或跨模組契約用必要整合驗證；UI 用實際畫面與操作；純文件用直接內容核對；效能用可比條件測量。必要時組合 Source 查核與實際行為證據，不能以一種證據冒充另一種。正式高風險、資料安全、版本、必要人工與獨立驗證要求照常適用。

## 2. 讓測試保護需求，而非綁定實作

優先在穩定且有意義的行為介面觀察輸入、輸出、狀態、副作用與失敗結果；依真正的正式責任選測試層級，不為測試私有函式擴大公開介面。內部結構合理重構、正式行為不變時，測試不應因無關的名稱或呼叫順序失敗；若責任、順序、工作次數或不應發生的運算、讀寫、副作用本身是必要契約，則用可直接辨識違反的證據保護，例如測試內呼叫計數、既有可用追蹤或必要 Source 核對。結果未變或回報重用不等於未重新運算；按實際契約選代表性情境及足以暴露累積負擔的資料，保留必要安全與失效處理。不為此建立永久監控、任意量化限制或固定 benchmark。

預期值來自核准規格、獨立推導的算例、已核實參考資料或有效既有行為；不要重用受測公式產生自己的標準答案、以現有錯誤輸出當基準，或在失敗後為取得 PASS 放寬斷言、更新快照、跳過測試或改寫正式規格。核實測試確實執行且可辨識違反契約的情境。替身優先放在外部依賴及不可控邊界，使用既有隔離機制；不模擬掉本輪要證明的行為。合成、歷史或可控時間資料只證明實際覆蓋的條件，不冒充真實整合或正式運作資格。

## 3. 按需採用 TDD 的短回饋循環

已確認行為、有適當介面且回饋成本低時，可採一個可觀測行為 → RED（測試因預期的缺失／缺陷而失敗）→ GREEN（最小完整實作使其通過）→ 必要的結構改善。每一小段由上一段證據決定，避免先批量建立猜測性測試、提前設計未需功能或一個測試就重新派工。必要的重構在同輪適合時機處理，重用相關驗證。既有有效失敗證據可重用；若新功能尚無合理測試入口，直接選更有效的方法，不強迫為了 TDD 新建架構。慢速 UI／端到端測試可在行為完成後聚焦執行，不以反覆完整重跑取代快速回饋。

測試邊界及必要情境依已核准設計與任務 VALIDATION 決定，合理技術細節可自行處理；只有重大未決契約才請權責者決策，不要求逐項確認測試。失敗先釐清是實作、測試期待、測試環境還是觀測方法出錯，以證據修正；不得只追求變綠。

## 4. 管理測試價值與驗證成本

保留仍能防止重要回歸的測試，優先共用既有 fixture、參數化與代表性情境；避免不同層重複證明同一事實，但各層不同責任與實際整合風險仍須覆蓋。臨時研究／診斷不自動升格永久測試。確認測試重複、脆弱或已失效且不再保護必要行為後，才在授權範圍內合併、替換或移除；不可為降低數量刪除有效保護。開發測試不放入日常運行路徑。清理本輪臨時資源，按專案要求保留可重用證據。

## 5. 以證據而非 PASS 收斂

沿既有交付確認：目標行為是否完整；實際 Source 是否遵守核准責任及契約；必要執行結果是否證明正常路徑與關鍵風險。區分直接觀測、有效既有證據、隔離測試、推論與未驗證項目。測試數量、編譯成功或 Agent 自述不代替上述判斷。遇到缺證先指出具體待證行為與裁決影響，當下可取得的合法證據先完成；不因尚未發生的外部事件而無故等待或擴張停止範圍。

沿任務既有 VALIDATION／STOP 交付最少充分證據；只有具體異常、新材料性風險、證據失效或正式要求才追加最小驗證。已達原始目標、符合正式設計、必要驗證充分且無材料性阻擋即停止。接受成果仍由既有 Review 與專案權責決定。不可為迎合停止條件弱化真實驗收。

## Sources and status

See [method sources](../../docs/method-sources.md#effective-verification) for attribution and limitations. Adapted from the author’s Workflow Library V0.13 snapshot (V0.3); this public candidate is not an independent effectiveness trial.
