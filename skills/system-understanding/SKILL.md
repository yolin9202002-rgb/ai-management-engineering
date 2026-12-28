---
name: system-understanding
description: Interpret approved design plans and diagrams, locate actual system behavior, design rationale, or change impacts using source symbols, references and relevant evidence. Use when ownership, runtime flow, dependencies or change risks are unclear; skip when verified context is sufficient.
---

# 系統理解與影響分析｜System Understanding & Impact Analysis

> v0.6.0 Public Release｜selected source revision V0.5｜待實際試行

依 [核心工作原則](../../principles/core-principles.md) 及專案契約。唯讀調查不授予修改或受保護操作權限。依問題選讀下列 How、Why 或變更影響，不要求全部執行。已有設計圖或計畫時，先掌握本輪相關設計意圖，再核對現況。

## 1. How：定位實際運作

先確認問題、有效版本／工作區、已知事實與必要未知；重用有效理解。已知入口可直接讀取；否則從現有架構索引、檔案搜尋、符號定義及引用定位，按需使用原生工具、文字搜尋或語法分析。先讀必要函式及直接相依，再沿正常觸發、控制／資料流追至結果、必要副作用及終止，辨識 owner、權威、讀寫及失敗邊界。遇到動態配置、間接呼叫、跨語言或具體疑點才擴展；符號搜尋無結果不等於不存在相依。不預建永久 Source 地圖或全面掃描。

直接可讀工作區時，以當前目標、適用基準及執行者回饋定位；必要時先查 status／差異摘要，再讀指定差異、完整相關函式、呼叫者／消費端與設定。包含有關 staged、unstaged、未追蹤檔及外部實物，不以 HEAD 或單一 diff 代替候選。日常已知責任只補差異及必要證據；共用責任／介面變更擴至上下游與全局不變量；重大架構或累積偏離才深入受影響的整體正常路徑。這是 Review 依影響選擇深度的取證方法，非三個固定等級或 Gate。資料與判斷緊密相依時直接讀，不強制先分工；若由工具或低成本能力先定位，保留可追溯原文、可能反證及缺口，可補讀。停止範圍以當前判斷充分為準。

以實際 Source（含相關未追蹤檔）、設定、測試或 Runtime 證據支持說明，區分靜態推知與觀測行為。目錄、設計圖、註解、diff、HEAD 或測試宣告不足以替代實際路徑。

## 2. Why：理解設計圖、計畫與設計理由

從有效設計計畫、架構圖及正式規格找出要達成的使用結果、設計理由與本輪所在位置。讀圖時先辨識圖例、範圍與版本，沿相關節點及箭頭理解模組責任、資料權威、控制／資料流、狀態與邊界；不把示意箭頭當成已核實的呼叫或方向。把涉及的設計責任對應到 §1 的實際入口、owner、介面與消費端，辨識符合、尚未實作、實際偏離及未知之處。例如設計圖指定共用資料介面供多個策略使用，就查正常入口是否經該介面、是否另建平行資料權威；不是只找同名檔案。只查會影響任務的部分，不重畫全圖；以既有圖節點、規格章節、計畫成果與 Source 符號定位，保留相關全局不變量、上游權威及下游責任。重用仍有效的整體理解；設計版本、契約、責任、介面或相依有材料性差異時才補讀受影響部分，基準不明或疑有累積偏離則擴展。文字圖源與圖片皆可按實際可讀性使用，不因轉錄摘要而省略圖例與方向；圖文有歧義時查有效規格與裁決，不自行猜測。依有效正式規格、重大決策及既有裁決定位目的與限制；必要時查 Git 歷史、討論、變更說明或量測，辨識當時取捨及替代方案。區分原始理由與目前效力。Source 能證明行為，不自動證明意圖或改變正式契約。直接證據附定位，推論明示依據；矛盾保留各方證據，不補造歷史，不因未找到紀錄認定不存在。

## 3. Impact：辨識變更影響與關鍵條件

從目標行為、基準與實際／預定變更出發，確認輸入、輸出、錯誤、副作用、責任及必須保留的正式行為。重用 How 的路徑理解，追蹤受影響的呼叫者、消費端及必要間接相依；有線索才擴展共享狀態、保存格式、外部契約、事件時序、版本相容、設定及錯誤恢復。區分預估影響與修改後實際差異，不以檔案數衡量風險。

找到真正決定風險的少數條件（例如副作用不重複、舊資料可讀、權威唯一）；以觸發、失敗路徑、後果及證據區分已確認、已排除、未核實疑點。優先重用適用版本的證據；確定的 Source／契約足夠時不重跑，需執行證據時用最小重現、既有測試或聚焦整合驗證，按 [TDD & Effective Verification](../effective-verification/SKILL.md) 選技術。不可取得的證據只限制相關結論與操作。

區分核准設計、目前 Source／Runtime、適用證據及未核准的研究提案。當設計圖、計畫與實際程式不一致，定位正常入口、責任 owner、消費端、資料與控制流，說明可觀測差異及影響；不能以目前實作反過來改寫已核准目標。必要時用最小行為證據確認動態路徑，不因靜態引用存在就宣稱實際生效。

## 4. 成果及接續

依問題提供必要的路徑、理由或影響、關鍵保留行為、證據位置（檔案／符號、章節或實測）及材料性未知。直接併入當前工作或交付，不建立獨立報告。未決重大設計用 [Design Discovery](../design-discovery/SKILL.md)；已核准工作由 Task Planning／Implementation 承接，Review 裁決。掌握足以回答或支持當前決策的資訊即停止；必要獨立性依專案契約，只有確有資訊增益才分工。

## Sources and status

See [method sources](../../docs/method-sources.md#system-understanding) and [v0.6.0 selected adaptations](../../docs/method-sources.md#v060-selected-adaptations) for attribution and limitations. Selected public adaptation of the author’s method revision V0.5; not a full upstream copy or an independent effectiveness trial. Earlier public text and attribution are retained where applicable.
