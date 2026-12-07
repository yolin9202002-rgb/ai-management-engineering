---
name: agent-delegation-model-routing
description: Choose single-agent work, bounded delegation, independent comparison, or dependent work coordination when the current goal benefits from multiple agents or model configurations. Use for material coordination or model-selection decisions; skip routine direct work and reuse existing planning and handoff methods.
---

# Agent 委派、模型路由與工作編排｜Agent Delegation, Model Routing & Orchestration

> Public candidate · Workflow Library V0.4 (V0.13 snapshot) · effectiveness of this revision not established.

## 1. 先決定是否委派

依[核心工作原則](../../principles/core-principles.md)、現行專案契約及可用能力，先比較直接工具／單 Agent、必要獨立審查、可並行子任務及多方案比較。單一執行者足以完成時不分派；能以確定性工具核對的事項不另開模型。只有並行的資訊增益、隔離上下文、必要獨立性或降低高代價錯誤的價值足以抵銷額外成本時才委派。正式要求的獨立性不因省成本取消。

## 2. 能力與責任配置

- 核實環境中可實際使用的 Agent、模型、推理強度、工具、授權、資料可讀性與工作區；未確認的能力不當成既有接入。依任務及專案現行路由選最低足夠能力，環境阻擋不靠升級模型解決。
- 主 Agent 保留目標、適用權威、必要裁決與整合責任。專業子 Agent 負責有界工作；只在工作確實需要接管時轉交完整責任，且不移轉使用者保留的決策權。
- 依實際相依選擇順序或並行；唯讀調查較適合並行。寫入工作必須有明確且不衝突的責任／檔案或隔離工作區；不為簡單單路徑修改建立多份工作樹。
- 重用 Task Planning 的目標、契約、授權、驗證及停止條件，Information Handoff 提供接收者缺少的資訊；不另建固定委派模板或重抄規則。

## 3. 工作相依與接續（只在多項工作確有相依時）

- 以原目標及必要成果切分工作；每項有唯一責任者、必要輸入與交付。先確定真正相依的成果及可使用條件，而非只排執行順序。若工作可在同一授權及成果邊界內完整完成，直接執行；成果分段依 Task Planning §3 判斷，與 Agent 數量無關。
- 互不相依且無寫入衝突的工作可以並行；相依工作於前項必要成果實際取得且適用後接續。等待期間可完成其餘安全且已授權工作。必要的獨立審查須針對正確的實際產物及版本，不能與尚未完成的修改混為同一證據。
- 重用原生 Agent 狀態、訊息與共享產物。回傳成功不等於成果成立；確認接收方實際取得必要結果及正確版本，才能開始相關下游。發現新證據或變更時只重新判斷受影響的相依工作；有效分支結果保留。失敗、取消、待授權與真正完成要區分，不將整體工作一律阻擋或無限重派。
- 主 Agent 依實際結果安排下一步；若順序、條件已確定且工具本身能直接執行，優先採原生或既有確定性操作，不增加模型判斷。只有既有機制確實不足、反覆出現同類接續需求且有可證明收益時才評估程式化編排。模型委派不轉移正式權責。

## 4. 直接接續與整合

優先使用環境原生委派、回傳與工作區能力；有材料性能力缺口才評估外部介面，不預建協調服務。只委派需要的工作，收回精簡成果、來源／產物位置、材料性問題與必要證據；不以多 Agent 同意取代驗證。主 Agent 對照正式契約整合，重用有效結果並完成原目標。若分支阻塞，僅停止相依工作；不得自行提升權限、反覆派發或宣稱尚未實際回傳的結果。

重大且存在真實替代方案的問題，可按同一目標、限制及驗收準則獨立探索，隔離產物，選一個一致的基礎方案，僅整合有價值且相容的部分，再用既有 Review／Validation 判斷。不要例行固定候選數、跨模型投票或強制多模型；方案明確時直接做。

## 5. 成果與停止

以原始目標、實際交付、必要獨立性及總成本判斷。依需要觀察實際委派、返回、整合及人工介入；無比較證據不聲稱節省時間或 Token。達標即停止；未接入原生工具時沿用合法可行的直接或人工交付方式，不新增無必要中間系統。涉及正式規格變更與受保護操作仍依專案授權。

原生 Subagents 按上述責任與相依使用；長任務見 [Development Workflow §4](../../docs/engineering-workflow.md)。不預建 DAG、佇列、輪詢或協調服務。

## Sources and status

See [method sources](../../docs/method-sources.md#agent-delegation-model-routing) for attribution and limitations. Adapted from the author’s Workflow Library V0.13 snapshot (V0.4); this public candidate is not an independent effectiveness trial.
