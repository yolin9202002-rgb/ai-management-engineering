---
name: specification-maintenance
description: Maintain durable, authoritative project specifications and decision records when approved requirements change, verified current-state descriptions become outdated, or authorized documentation gaps need correction. Use for necessary specification creation or synchronization, not routine progress reporting, speculative design, or code repair.
---

# 正式規格與文件維護｜Specification Maintenance

> V0.2｜v0.5.0 公開候選｜待實際試行

依 [核心工作原則](../../principles/core-principles.md) 與專案有效契約工作。目標是保存可供後續工作正確引用的有效知識，而非增加文件數量；不自行核准設計、實作或受保護操作。

## 1. 判斷是否需要持久化

已核准的需求、設計或重要決策需要長期引用，或經核實的現況敘述、有效索引與既有文件確有落差時，才安排必要文件維護。修復程式使其回歸原有規格、例行測試、暫時進度或單次交付，若未改變文件所擁有的內容，不必同步正式規格。

尚未定案的方案可保留為討論或草案，不混入有效契約。需要接續的短期狀態依 [Information Handoff](../information-handoff/SKILL.md) 處理；重大未決設計依 [Design Discovery](../design-discovery/SKILL.md) 釐清。

## 2. 分辨權威及證據

依專案既有索引與責任分工，定位直接相關的有效文件、核准決策及必要證據，不預設全文掃描。正式設計決定應有行為；被描述環境及版本的實際產物、Source 或 Runtime 證據決定現況。已核准但尚未實作的設計可正式記錄為預期行為，不得寫成已實作、已驗證或已部署的事實。

原始碼與正式設計不一致時，先確認是否有有效核准的變更及適用版本；不能只為符合目前程式而改寫正式契約，也不能在文件任務中擅自修改程式。交付回報是查核線索，已有可信且仍有效的證據可重用。材料性權威衝突未能解決時，交由權責者裁決，只暫停受影響部分。

## 3. 更新最小必要的正式來源

優先更新真正擁有該內容的現有文件。必要時才建立新的正式規格；說明其用途與責任，避免同一語意由多份文件獨立維護。索引、摘要及決策紀錄可引用權威來源，僅在自身內容受影響時同步。

降低日常讀取成本時先分辨資訊責任，而非縮寫所有文件：專案指示／既有配置留目的、權責、有效入口與工作方式；正式設計與圖保留行為、責任、資料權威、相依、必要限制與例外；計畫留目標、相依、階段成果、進度與有效裁決，引用正式設計而非重抄；Source／實測支持現況；歷史理由與證據沿既有版本／知識來源保存。用穩定章節、圖節點、符號、可讀路徑及適用版本定位，保留圖例與必要全局契約，不要求重畫或新增索引層。只有實質重複且權威、語意、引用、讀取條件均核實才依授權合併；已取代內容保留可追溯原件或版本，不因低頻閱讀而刪除仍需用的契約、例外、設計理由或證據。不可取得的引用補必要內容，不以短摘要取代正式原文。新對話按任務讀取必要範圍，既有有效理解不重讀。此為既有文件的設計與維護方法，不增加必讀文件或平行權威。

依已核准設計記錄足以支持後續工作與驗收的目標、預期行為、責任、必要限制及成功條件（按適用範圍）；重大取捨需要回溯時保存決策理由、影響及適用範圍。內容變更採差異式更新，保留仍有效的文字及必要歷史，不順便改寫無關章節或將技術細節升格為新規範。

依專案既有授權及交付方式，選擇在當輪工作一併完成必要更新或獨立處理；未獲授權時提出必要差異，不直接修改。已取代內容依適用版本及歷史保留方式處理，不留互相競爭的有效契約。

## 4. 核對與停止

依實際文件差異核對核准依據、語意、有效狀態、版本／環境、直接受影響的引用及格式（按需要）。涉及現況事實時核對相應證據；涉及正式行為時核對適用權威。重用既有有效證據，不因純文件維護重跑無關程式測試，也不新增例行審查。必要獨立驗收、版本管理及部署仍依專案契約。

有效規格及受影響引用已正確反映核准內容，且必要核對成立，即完成；無實質落差則不修改。只回報有價值的異動、未核實事項或阻擋。隨模型及工具能力提升，優先利用可信的直接來源與版本差異減少人工同步和重複維護，不因能力提升而改變決策權或證據要求。

## Sources and status

See [method sources](../../docs/method-sources.md#specification-maintenance) and [v0.5.0 research references](../../docs/method-sources.md#v050-candidate-source-baseline) for public attribution and limitations. Adapted from the author’s Workflow Library V0.14 R3 Rev4 candidate (source revision V0.2); private evidence and project-specific history are excluded. This public candidate is not an independent effectiveness trial.
