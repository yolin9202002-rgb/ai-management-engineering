---
name: design-discovery
description: Clarify uncertain goals or material design decisions, or translate agreed requirements into observable behaviors and acceptance scenarios. Use only the relevant part; skip when approved design and behavior are already sufficient.
---

# 需求理解與行為設計｜Design Discovery & Behavior Design

> V0.4｜v0.4.0 公開候選｜待實際試行

依 [核心工作原則](../../principles/core-principles.md) 及專案契約。目的為取得足以支持下一步的共同理解。未決需求用 §1；已核准但行為未明用 §2–3；已有充分規格直接重用，不重開設計，不因此取得實作或文件變更授權。

## 1. 理解目的與重大決策

從實際使用成果、正常情境及限制出發，按需查證正式設計、現行產物與證據，區分事實、已定案、偏好、假設及真正未決事項。可取得的事實自行查；不能取得則說明對決策的影響。先釐清會影響其他決策的前提。遇到新增機制、限制或反覆例外的提案，區分使用目的、必要條件及候選手段；反問不執行該工作會失去什麼必要成果。以正常情境及必要反例檢查既有能力能否直接承接、移除限制能否成立，或確有能力缺口；不將現有解法當需求，不以減法擅自降低必要契約。對材料性取捨提供真正不同的可行方案、建議及對成果、契約、風險、成本與維護的影響；必要才用圖示、唯讀調查或授權內最小原型。不窮舉分支或預先實作。

只把重大目標、設計、偏好及授權交權責者決策，提供足以讓權責者理解、比較及否決的必要背景、方案理由、影響與不確定性；相依問題依順序，獨立問題可合併。技術細節留給執行者。新證據只調整相關共識，不將建議當核准；已有足夠共識即停止追問。重大且可重用的領域原理、決策理由與適用條件，按需納入既有規格或知識成果，支持人類日後獨立判斷，不將每次工作變成教學。

## 2. 從有效共識形成可觀測行為

定位已核准要求、必要領域定義及現有情境，區分應有行為、現行實作、本輪新增／修改／移除及應維持的契約。修復缺陷不等於改規格。只寫實質差異及直接相依；已有有效規格直接引用。

依正常使用目的描述主體、前提、觸發、輸入、可觀測結果、必要狀態／副作用及終點（按適用範圍）。區分必須、合理預設與可選。每項要求足以判斷成功；不臆造量化界線或限制，不綁定可自主選擇的函式、演算法、工具。正式責任、資料流、時間因果、會計、安全及授權不是可任意更換的技術細節。材料性未決行為由權責者裁決。

## 3. 代表性情境

必要時使用 GIVEN（前提／狀態）、WHEN（實際觸發）、THEN（預期結果與必要不變量）；自然語言、表格或既有測試格式皆可。先確定使用者在合法正常前提下實際能取得的正向結果，再選真正影響結果的邊界、失敗、恢復與相依；正確拒絕不等於正常能力成立。重用有效算例、測試及情境，不窮舉。

示例（非正式契約）：GIVEN 已有有效結果且不需更新；WHEN 開啟讀取畫面；THEN 顯示既有結果，不觸發重複取得、運算或發布。若尚無新資料證據，依用途及正式契約判斷既有結果能否顯示並說明時效；不必先證明所有未知狀態。合法缺口、失效資料及必要查驗仍按契約處理，不由單一情境推導禁止更新。

## 4. 共識與接續

將必要共識、規格位置、行為差異及預期結果直接用於 Task Planning、Implementation 或 Review；情境不是驗證證據，測試技術按 TDD & Effective Verification 選用。需要長期保存的核准內容依 [Specification Maintenance](../specification-maintenance/SKILL.md) 更新原權威，不另建平行規格或追溯台帳。足以支持當前決策或驗收即停止；討論已達目的不強制產生任務卡、規格或實作。

## Sources and status

See [method sources](../../docs/method-sources.md#design-discovery) for public attribution and limitations. Adapted from the author’s Workflow Library V0.14 R3 Rev2 candidate (source revision V0.4); private evidence and project-specific history are excluded. This public candidate is not an independent effectiveness trial.
