---
name: domain-modeling
description: Clarify and maintain shared domain terminology, concept boundaries, and relationships when ambiguity or inconsistent naming materially affects decisions, specifications, implementation, or review. Skip for routine term lookup or already settled language.
---

# 共用領域語言與概念建模｜Domain Modeling

> Public candidate · Workflow Library V0.1 (V0.13 snapshot) · effectiveness of this revision not established.

依 [核心工作原則](../../principles/core-principles.md) 與專案有效契約工作。目的為使使用者、AI、正式規格與實際產物共享準確的概念理解，不以新增術語或文件數量為成果。

## 1. 定位實質語意問題

當同一詞彙代表不同概念、不同詞彙代表同一概念、概念責任或適用邊界不清，且可能影響工作時，先查閱既有正式定義、相關決策與必要實際產物。沿用有效專案語言；一般查詞不需啟動本 Skill。不要為已能正確理解的日常語句強制統一用字。

區分領域概念、技術實作及工作流程。相同詞彙在不同領域可能具有合理的不同語意，應標明適用範圍，不強制全專案一詞一義。

## 2. 建立共同理解

以簡短明確的名稱及定義描述概念，必要時指出易混淆的概念、關係、責任及適用邊界。用具體正常情境及足以區別概念的反例確認語意，不窮舉情境。必要時依 [System Understanding](../system-understanding/SKILL.md)調查實際行為及設計理由。

以正式設計與實際證據分別確認預期語意及現況；發現衝突時指出具體位置，不因現行命名或程式行為擅改正式設計。可由現有證據解決的歧義自行釐清；涉及未決領域語意或重大取捨時依 [Design Discovery](../design-discovery/SKILL.md) 取得權責者裁決。

## 3. 保存最小必要的共用語言

已確認且值得長期重用的定義，優先依 [Specification Maintenance](../specification-maintenance/SKILL.md) 更新既有權威或引用；只有術語分散、反覆誤解且獨立詞彙表確有價值時，才依授權提出精簡的專案詞彙表。可採「術語｜定義｜適用範圍或易混淆概念（必要時）｜權威來源（必要時）」；不複製策略、技術規格、設計理由或實作細節。正式行為、重要決策與歷史理由仍由原權威承擔。

未獲文件變更授權時提出必要差異，不直接寫入；沒有必要持久化的語意澄清不增加文件。禁止把暫定術語升格為正式定義，或為命名一致性自行全面重命名 Source。

## 4. 使用與停止

在後續需求、規格、派工、程式命名及審查中沿用已確認的領域概念；僅於直接相關處按需查閱定義。必要命名或行為修正交由適用實作及審查方法處理，按需接入既有工作。

當相關概念已能支持當前決策或工作，且必要權威差異已核對或清楚標示時停止。隨模型能力與工具改善，優先重用可直接取得的正式語意，精簡、合併或移除不再有價值的詞彙內容。保留需要人類確認的領域決策及必要證據。

## Sources and status

See [method sources](../../docs/method-sources.md#domain-modeling) for attribution and limitations. Adapted from the author’s Workflow Library V0.13 snapshot (V0.1); this public candidate is not an independent effectiveness trial.
