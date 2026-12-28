---
name: skill-evaluation
description: Evaluate whether an AI skill, workflow, or model/tool configuration improves real work. Use when evidence suggests a method failure, when deciding whether to adopt or revise a method, or when a material benefit needs a controlled comparison; do not use as a routine task gate.
---

# 技能成效評估｜Skill Evaluation

> v0.6.0 Public Release｜selected source revision V0.5｜待實際試行

依 [圖書館管理原則](../../docs/skill-design.md) §2、4–5 與 [核心工作原則](../../principles/core-principles.md)。此 Skill 提供工作方法的成效判讀與比較技術；既有 Review 裁決單次工作成果，Effective Verification 建立功能證據，管理原則維護正式版本。本方法不增加例行評估、固定分數、強制雙跑或權責。

## 1. 定義值得回答的問題

先辨識實際需要裁決的差異：方法是否被選中、是否正確執行、是否讓成果更正確或更有效率、是否仍值得保留。以真實工作、既有經驗紀錄 及交付證據為起點。先確定應有行為、不可犧牲的正式要求、可觀測成果及有意義的成本，必要判準在比較前確立，不因結果改寫。缺乏具體問題或改善機會則不評估。

## 2. 先重用證據；必要才比較

- 先看實際產物、操作／工具紀錄、驗收結果及人工修正；能直接裁決就停止。使用者或 Agent 回報、靜態文件、模擬、實際執行分別標明，不將已讀取 Skill 等同有效，也不將成果 PASS 等同 Skill 的因果貢獻。
- 若需識別方法本身的增益且沒有可比證據，選少量具代表性的既有情境或有價值的真實待辦；基準為有效舊方法或未載入候選方法（仍保留正式契約）。兩組使用相同輸入、目的、模型／強度、工具、權限、初始狀態與判準，除欲比較因素外盡量一致。隔離工作環境及對話，避免答案或寫入互相污染。不得為比較而重做受保護操作；無法隔離或控制時記錄混雜因素，僅作探索觀察。
- 有原生執行紀錄便直接重用；可確定判定的行為採直接檢查，設計及品質採具體判準與產物核對，必要時由獨立評估者盲評並依人類要求校準。只有結果變異影響裁決時才追加有意義樣本。不要求固定次數、統計顯著性或完整框架；單次結果不宣稱普遍有效。

診斷依實際證據區分：專案配置與版本是否正確、適用方法是否真的可取得及載入、是否正確選用、是否遵循、方法本身是否足夠、模型／工具能力與專案契約是否匹配。檔案存在、載入紀錄、遵循紀錄及產品驗收各自只支持其相應結論。靜態審查、合成推演、實際使用觀察與控制比較分開；總成本包括重讀、人工糾正、重工與維護。避免因一次失敗新增規則，或因單次 PASS 宣稱方法有因果增益。

## 3. 以實際價值判讀，而非綜合分數

先核對必要正確性、設計、權限及實際遵循已確認方法的情況，重大偏離不能由成本改善抵銷；再比較實際完成程度、時間、Token、人工介入、返工與維護負擔中真正相關且可取得的指標。依 Principles §5 區分權責者的必要確認、交付、授權與驗收，以及因錯誤、遺漏或反覆執行造成的額外介入；必要控制不列為管理失效，保留的控制方式不能被自動化效益抵銷。按研究問題選取相關的人類控制、主導權與能力證據：能否理解重要取捨、有效拒絕／介入／復原，及在新情境或更換工具時保有必要判斷。指令宣稱、正式批准權或 AI 輔助產出不等於實際控制或長期學習；必要時於授權隔離環境核實控制能力。與工作完成、品質及效率一起按需觀察，不設固定六維評分。記錄量測來源、範圍及單位；缺資料填未取得，不估算或冒充節省率。若模型與方法同時改變，只能評估整體配置，不能將增益歸因於其中一項。

失效先辨識：目標／情境不適合、選書或載入失敗、已載入但未遵循、方法內容不充分、模型／工具能力或正式契約問題。以執行紀錄定位；證據不足保留假設，不由單次失敗直接增加規則。選用描述只在有實際漏觸發／誤觸發證據時評估與修改。保留有效方法、提出最小改善、合併替換或淘汰，由既有權責裁決；不自行生效。證據足夠或再測無材料性價值即停止。

## 4. 可直接使用的最小紀錄（只在需要時附於既有交付／Lesson／待證紀錄）

問題與判準｜方法及版本、模型與環境｜基準／候選的實際成果與證據位置｜必要行為結果｜相關成本及未取得項目｜可能根因、混雜因素與裁決。無基準時明示「使用觀察，非比較」。不另建永久評估資料庫或例行報告。

接入時優先使用既有工具、Codex CLI 已支援版本的執行事件及可取得的使用量，必要才採輕量檢查腳本；不依賴未確認可用的託管評估平台，不自行建造評估管理系統。環境無獨立執行能力時，重用既有證據，不假造 A/B；沿用各專案既有待驗證紀錄，不另派逐項測試。

## Sources and status

See [method sources](../../docs/method-sources.md#skill-evaluation) and [v0.6.0 selected adaptations](../../docs/method-sources.md#v060-selected-adaptations) for attribution and limitations. Selected public adaptation of the author’s method revision V0.5; not a full upstream copy or an independent effectiveness trial. Earlier public text and attribution are retained where applicable.
