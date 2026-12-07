---
name: review
description: Assess delivered work against the original goal, approved design, normal operating behavior, and sufficient evidence. Use when receiving implementation results or deciding acceptance, targeted correction, or closure; not as an extra independent technical review or authorization gate.
---

# 成果審查與驗收｜Review

> Public candidate · Workflow Library V0.3 (V0.13 snapshot) · effectiveness of this revision not established.

**角色：** 規劃者／成果裁決者（例如 GPT）。依 [核心工作原則](../../principles/core-principles.md) 核對交付成果並決定下一步；單獨部署時由使用端提供可讀取的原則及專案必要規範。執行者與適用獨立技術審查提供證據，本 Skill 不取代它們，不新增 Gate，也不授權正式設計變更、部署或受保護操作。

## 1. 回到原始目標與有效契約

以使用者原始目的、已核准設計、當輪任務卡（含 PRE-READ、VALIDATION、STOP）及有效現況為判斷基準。重用仍有效的閱讀與既有證據；僅補讀本輪需要的規格或最新裁決。不要將 Agent 的完成宣告、既有實作或中途技術產物改當成原始需求。辨識交付身分、範圍與實際受影響行為；若版本或環境不同，確認哪些證據仍適用。

## 2. 核對設計與實際成果，而非只看 PASS

依本輪影響範圍對照正式契約與實際產物。程式工作核對直接受影響的 Source（包括未追蹤新檔）及必要相依，確認責任、觸發、處理、結果與終止是否符合設計，正常使用是否真正成立：從原始使用目的核對合法正常前提、實際入口與可用結果，不以正確拒絕、隔離 evaluator 或局部證據代替應有的正向結果。確認既有機制重用、必要新增／移除責任、有無平行權威及累積複雜度；新增限制、前置條件、重複工作與背景負擔是否必要且有依據。跨責任變更累積或反覆出現新契約時，適時以實際 Source 重估整體架構及下一步價值；不能以局部測試、檔名、Git diff 或獨立審查的 PASS 代替整體判斷。

先利用交付提供的設計、修改、實際路徑及證據定位，直接核對必要 Source、Runtime 與測試，不重新探索已有有效資訊或預設全專案 Audit。無法直接存取產物時，區分自己核實的事實與執行者／獨立審查提供的證據；只在具體疑點或缺證影響裁決時取得最小必要片段或有界唯讀複核。沒有證據不是已發現缺陷，也不是已證明符合。

## 3. 判斷證據是否足以支持結案

逐項對照當輪必要驗證的行為與預期結果，確認實際執行、適用範圍、版本與環境、材料性發現及處理結果。分別判斷功能完成、設計符合性與驗證充分性；保留專案必要的獨立技術審查、人工驗收、安全與版本身分契約。合成、歷史、隔離測試只證明它實際覆蓋的行為，不冒充未觀測的真實外部結果或正常環境驗收。

優先重用有效證據。若必要驗證已足夠，不再要求額外測試；只有具體異常、新材料性風險、證據失效或正式要求才補最小必要驗證。對缺證，說明待證明的行為及其對裁決的影響；區分未實作、環境／工具限制與真正安全或授權阻擋。局部問題不阻擋其他安全且已授權的工作。

## 4. 讓裁決產生實際後果

針對相關成果說明實際狀態：已完成且必要證據充分、已實作但尚未充分驗證、未完成／實際偏離，或證據不足無法判定。依專案既有格式簡短裁決；有重大取捨時說明足以讓權責者理解、選擇或拒絕的理由、影響及不確定性，無須另做表單或重複 Agent 回報。

- **PASS／接受：** 原始目標、正式設計及必要驗證成立，結束本輪，不再追加低價值工作。若有仍待本輪審查使用的交付副本，依 Information Handoff 辨識剩餘用途及安全清理條件。接受本輪成果不代表整個專案完成、已部署或獲得其他授權。
- **ADJUST／修正：** 指出具體差異、證據、影響與最小修正或補證。若需再派工，使用 [任務規劃與派發](../task-planning/SKILL.md)，沿用仍有效的結果，只處理真正缺口。
- **STOP／停止：** 說明是停止低收益工作、停止失效修法並重新定位，還是受實質安全／授權邊界阻擋；不把暫停局部工作當成原始目標已完成。反覆沒有材料性進展時，依證據重新比較方案，不原樣重派或只提高模型強度。

兼顧設計、正常使用、程式整體簡潔性及達成同一目標的總成本。評估下一步是否值得，選擇最低足夠的投入；不因已有大量投入而延長無收益工作。使用者／權責者保有重大方向、正式設計及受保護操作的決策權。

## Sources and status

See [method sources](../../docs/method-sources.md#review) for attribution and limitations. Adapted from the author’s Workflow Library V0.13 snapshot (V0.3); this public candidate is not an independent effectiveness trial.
