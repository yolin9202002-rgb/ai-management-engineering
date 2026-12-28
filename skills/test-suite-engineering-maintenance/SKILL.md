---
name: test-suite-engineering-maintenance
description: Maintain and refactor durable software test suites by locating existing behavioral protection, evolving test cases and fixtures, eliminating verified redundancy, and preserving fault detection. Use when adding to an existing suite, consolidating accumulated tests, improving test organization or execution cost, or retiring obsolete test assets; skip suite-wide work for an isolated change without material maintenance benefit.
---

# 測試套件工程與維護｜Test Suite Engineering & Maintenance

> v0.6.0 Public Release｜selected source revision V0.3｜待實際試行

依 [核心工作原則](../../principles/core-principles.md) 與專案正式契約。本文維護長期測試資產；[TDD & Effective Verification](../effective-verification/SKILL.md) 決定當前需要證明的行為與證據。可獨立改善既有套件，或與實作組合。不擴張授權，不新增驗收階段。

## 1. 從既有行為保護定位測試

新增功能、修復或測試重構時，先依受影響的正式契約、實際入口、責任與失敗機制定位既有測試、fixture、測試資料及必要執行設定。已知位置直接讀取；只有重複、維護摩擦或成本問題涉及更廣範圍時才擴大調查。不要求全庫盤點。對重要回歸辨識目前實際保護的情境、獨立預期值、觀測邊界與執行環境；缺證由 TDD Skill 補足。

## 2. 依穩定責任組織長期測試資產

沿專案已有結構與 runner，讓測試按長期功能、契約及行為責任可定位，而非按派工編號、修補歷史累積。單元、整合、正常使用及特殊風險各保護不同責任；相同結果不代表相同驗證價值。選最低充分層級，保留真正需要的跨責任整合與正常入口證據，不固定測試比例或目錄名稱。只有可定位性、隔離或維護收益成立才調整結構。正式測試與執行設定納入適用版本管理；一次性診斷與生成物置於專案指定隔離區，不混入正式運作或預設測試集合。

## 3. 優先演進既有測試，保持失敗可辨識

已有充分保護直接重用；正式契約合法變更才更新相應預期；新增同一行為的邊界與輸入可擴充或參數化，保留具意義的個別情境名稱、獨立預期及清楚失敗定位。不同契約、失敗機制、環境或觀測邊界仍可獨立測試。不為減少檔案而合併不相干行為，也不為每輪修正新增平行版本。

重複初始化按真實共用需求抽取小型 fixture 或測試資料建構器，保留測試意圖及重要輸入可讀；採足夠且最窄的資源作用範圍。昂貴、唯讀且可安全共用的資源才擴大生命週期；可變狀態、時間、環境及外部依賴維持隔離與恢復。避免隱性全域狀態、測試順序依賴、過度 mock、巨型 fixture 與測試內重寫產品邏輯。測試框架與程式介面不為無收益的重用而複雜化。

## 4. 有證據地合併、替換與退役

區分程式碼重複與行為保護重複；名稱、斷言、覆蓋率或 PASS 相同不足以證明等價。核對正式契約、代表性狀態、歷史缺陷、錯誤機制、觀測介面、隔離及副作用。責任合法遷移時，在新 owner 的真實入口承接原風險與正常行為，必要跨責任整合仍保留，不因舊測試位置錯置而刪去反例。只有保護已充分承接、契約正式退役或診斷用途完成才在授權內合併／移除；仍有獨立價值的慢速或脆弱測試先修復或替換。

保留原有效情境與必要獨立反例；確認修改後 runner 仍收集並執行相應案例、預期值仍有效。高影響或等價有疑慮時，重用歷史失敗、已知缺陷、合法隔離的受控反例或其他直接證據比較前後偵測能力；不強制 mutation testing，不以相同通過數作證。無法充分確認被取代的保護便不刪除。必要驗收、獨立審查、版本與安全契約照常適用。

### 可重用的長期行為保護

以穩定領域判準、共同契約及代表性失敗模式組織測試，而非依歷史任務無限累積。優先演進既有案例、共用可信 fixture 或獨立判定基準；不同風險即使輸出相似仍可能需要不同案例。合併前核對被保護行為、失敗辨識與適用條件，必要時用正反案例核對。一次性診斷用完可退役，不必一律進正式套件；正式迴歸測試的刪除須有行為保護仍充分或契約已變更的依據。

## 5. 分開改善長期維護成本與本輪執行成本

分開結構重構、永久精簡與本輪回歸選擇。前兩者保留必要保護；本輪依 TDD §1 按實際變更及相依選擇測試，其他有效測試仍保留。跨共用責任、選擇可信度不足或正式要求時擴大，不以固定數量或任意覆蓋率裁決；不得省略重要正常使用與整合證據。

只有材料性慢速或重複成本才使用既有 runner 計時、fixture／I/O 觀察及代表性可比量測；優先消除無效初始化、重用安全資料及縮小必要工作，再考慮平行執行。效能診斷及比較依 [Performance Analysis & Optimization](../performance-analysis-optimization/SKILL.md)。區分結構精簡、執行案例減少與實測時間改善；未量測不宣稱節省率。

## 6. 交付與停止

沿既有任務交付簡述實際更新／重用／新增／退役的必要測試、保留的行為保護、必要執行證據與尚未確認範圍；不另建測試資產清冊或固定報告。臨時資源依 [Development Artifact Lifecycle Management](../development-artifact-lifecycle-management/SKILL.md) 與專案授權安全退役。達到當前驗證與維護目的即停止；不把局部修改擴張為全面測試重構。

## Sources and status

See [method sources](../../docs/method-sources.md#test-suite-engineering-maintenance) and [v0.6.0 selected adaptations](../../docs/method-sources.md#v060-selected-adaptations) for attribution and limitations. Selected public adaptation of the author’s method revision V0.3; not a full upstream copy or an independent effectiveness trial. Earlier public text and attribution are retained where applicable.
