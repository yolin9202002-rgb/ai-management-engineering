---
name: review
description: Assess delivered work against the original goal, approved design, normal operating behavior, and sufficient evidence. Use when receiving implementation results, reviewing cumulative architecture at consequential milestones, or deciding acceptance, targeted correction, or closure; not as an extra independent technical review or authorization gate.
---

# 成果審查與驗收｜Review

> v0.6.0 Public Release｜selected source revision V0.11｜待實際試行

**角色：** 規劃者／成果裁決者。依 [核心工作原則](../../principles/core-principles.md) 核對交付成果並決定下一步；單獨部署時由使用端提供可讀取的原則及專案必要規範。執行者與適用獨立技術審查提供證據，本 Skill 不取代它們，不新增 Gate，也不授權正式設計變更、部署或受保護操作。

## 1. 回到原始目標與有效契約

以原始目的、核准設計、當輪任務卡（含 PRE-READ、VALIDATION、STOP）及有效現況裁決；同時辨識本輪成果與總目標的差距。重用有效閱讀與證據，只補影響裁決的規格及最新決策。Agent 宣稱、局部產物、既有實作或附帶效益不能取代主要目標。核對交付身分、範圍與實際受影響行為，版本或環境差異時確認證據適用性。

## 2. 按影響選擇審查深度，核對設計與實際成果

日常依 Agent 的實作方式、實際結構與必要證據掌握成果及其影響；若普通局部修改的既有證據足以支持適用裁決，不要求完整 Source 包或額外審查。共用責任／核心介面變更、後續依賴即將擴張、累積架構偏離疑慮、回饋矛盾或正式要求時，主動深入審查，不等故障出現。需要 Source 裁決時，對照正式契約及直接受影響的實際 Source（含未追蹤檔）與必要相依，核對合法正常前提、入口→責任與處理→結果→終止；辨識共用能力重用、平行權威、新增／移除責任、限制、前置條件、重複工作及背景負擔是否必要且有依據。正確拒絕、隔離 evaluator 或局部 PASS 不代替正常結果。重大共用責任或後續工作依賴該架構時，在錯誤可能向下游擴張前，利用 Task Planning §3 安排的最早有效實物判斷方向；重要接入、累積修改或同型缺陷出現時重估整體責任。能由執行者以有效證據自行核對的事項不另設審查；涉及重大設計或必要獨立性依權責安排，不取代本輪正式成果裁決。執行者回報、檔名、孤立 diff 或獨立 PASS 不代替實際架構判斷。

利用已有設計、差異及定位，核對有效工作區／版本的必要 Source、Runtime 與測試；依影響決定範圍，不例行全庫 Audit。能直接存取有權工作區就直接審查，否則依 [Information Handoff](../information-handoff/SKILL.md) 取得必要檔案、差異或實物（僅必要時 ZIP，含相關未提交／未追蹤內容）。區分日常回饋、轉交證據與自行核實；只有回報而缺少必要 Source 或獨立證據時，可記錄進度及已證範圍，不宣稱實際架構已審查或必要驗收完成；不足以裁決時明示限制；Source 不代替必要 Runtime 或正常入口證據。

核對正常使用的候選、實際啟動入口、資料、配置與驗收環境；測試替代品不能冒充正式等價結果。比較受影響的正式品質判準與測試差異，確認沒有以跳過測試、弱化斷言、吞掉錯誤或任意改變預期取得 PASS。合理的測試更新仍可依核准契約及證據進行；不以禁止所有測試變更取代工程判斷。新建的重要檢查可用已知應通過與應失敗的案例確認其辨識能力。只補實質缺口，不重做有效證據或任意擴張審查。

## 3. 判斷證據是否足以支持結案

對照必要行為、預期結果、實際執行、適用版本與環境及問題處理結果，分別裁決功能、設計與證據。目標環境與測試條件的材料性差異須有代表性證據，合成、歷史或隔離證據不得冒充未觀測的真實外部結果或正常環境驗收。保留正式獨立審查、人工驗收、安全及版本契約；局部通過只接受其實際範圍。

優先重用有效證據。接受或正式交付時核對實際成果是否仍為必要證據與核准所適用的對象；審查後修改、整合基準、契約、資料、環境或交付產物改變時，依實際差異與相依判斷影響（按需用 System Understanding、TDD）。以適用的版本、工作樹、diff 或實物辨識候選；SHA 改變不必全重跑，SHA 相同不代表實際內容及條件未變。只補受影響、失效、具體新風險或正式要求的證據；正式核准與獨立性仍依專案契約，不將舊 PASS 自動套至新成果。對缺證說明待證行為、影響及原因；區分未實作、環境／工具限制與真正安全或授權阻擋。局部問題不阻擋其他安全且已授權的工作。

## 4. 讓裁決產生實際後果

針對相關成果說明實際狀態：已完成且必要證據充分、已實作但尚未充分驗證、未完成／實際偏離，或證據不足無法判定。依專案既有格式簡短裁決；有重大取捨時說明足以讓權責者理解、選擇或拒絕的理由、影響及不確定性，無須另做表單或重複 Agent 回報。

- **PASS／接受：** 原始目標、正式設計及必要驗證成立，結束本輪，不再追加低價值工作。若有仍待本輪審查使用的交付副本，依 Information Handoff 辨識接收者剩餘用途，按 [Development Artifact Lifecycle Management](../development-artifact-lifecycle-management/SKILL.md) 安全退役。接受本輪成果不代表整個專案完成、已部署或獲得其他授權。
- **ADJUST／修正：** 說明具體差異、證據、影響及最小修正或補證。若重複失效，先核對原始目標、共同責任、環境與授權，重新選擇方案；必要時依 [任務規劃與派發](../task-planning/SKILL.md) 調整任務，只處理真正缺口，保留有效成果。
- **STOP／停止：** 說明是停止低收益工作、停止失效修法並重新定位，還是受實質安全／授權邊界阻擋；不把暫停局部工作當成原始目標已完成。反覆沒有材料性進展時，依證據重新比較方案，不原樣重派或只提高模型強度。

兼顧設計、正常使用、程式整體簡潔性及達成同一目標的總成本。若調查已偏離主要目的，或後續證據不能影響裁決，及早停止該低收益工作，保留有效成果。評估下一步是否值得，選擇最低足夠的投入；不因已有大量投入而延長無收益工作。使用者／權責者保有重大方向、正式設計及受保護操作的決策權。

## Sources and status

See [method sources](../../docs/method-sources.md#review) and [v0.6.0 selected adaptations](../../docs/method-sources.md#v060-selected-adaptations) for attribution and limitations. Selected public adaptation of the author’s method revision V0.11; not a full upstream copy or an independent effectiveness trial. Earlier public text and attribution are retained where applicable.
