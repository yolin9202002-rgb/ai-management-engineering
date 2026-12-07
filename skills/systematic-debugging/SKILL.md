---
name: systematic-debugging
description: Diagnose reproducible, intermittent, or unexplained software failures through evidence, focused reproduction, falsifiable hypotheses, and root-cause verification. Use for defects, regressions, or repeated ineffective fixes; not as a mandatory process for simple corrections or a general performance audit.
---

# 系統性除錯｜Systematic Debugging

> Public candidate · Workflow Library V0.2 (V0.13 snapshot) · effectiveness of this revision not established.

**用途：** 將已知異常轉化為可查證的根因及必要修復證據。依 [核心工作原則](../../principles/core-principles.md) 判斷；與 System Understanding & Impact Analysis、Implementation、Review 按需組合。不增加 Gate 或擴張授權。

## 1. 確認異常與可觀測證據

先確認使用者原始操作、預期行為、實際症狀、適用規格及相關環境／版本。重用有效日誌、既有測試、錯誤輸出及 Source；若現有證據已足以確定原因，直接處理，不另建重現框架。未確認的症狀或原因明確區分。設計是否有問題由正式契約與有權者決定，不能以現行錯誤行為作為正確基準。

對不明、間歇或反覆修復失敗的缺陷，優先建立能辨識原始症狀的快速回饋：既有測試、實際操作、資料／輸出比對、可控重現或聚焦 Runtime 觀測。使正常與異常可區分；保留原始情境，再縮小至仍能表現同一失敗的最小條件。間歇問題按需固定輸入、時間、環境或重複觀測；不為完美重現耗盡成本。

## 2. 驗證原因，而非猜測後修改

沿實際執行路徑與狀態查找最早造成錯誤的責任位置；遇重啟問題時查核相關持久化狀態、設定及快取，不預設清除資料即可修復。必要時比較有效版本或狀態。對仍不確定的原因列出少數有依據、可被反證的假設，優先查證資訊價值最高者；一次控制一個關鍵變因，使用斷點、聚焦日誌、測量或可安全執行的對照。已有明確根因時不湊假設數量，不固定要求使用者確認每次探查。

觀察結果不支持假設就調整或排除，不持續沿錯誤方案堆補丁。區分根因、觸發條件、症狀與暫時緩解；若無法重現但已有可靠直接證據，可依證據定位；若仍無法判斷，只交付目前發現、缺少的證據及最小下一步，不宣稱根因已確認或問題已修復。單一缺口不停止其他安全且已授權的工作。

## 3. 在正確責任位置修復

唯讀診斷只交付原因與證據；獲授權修復時依 Implementation 進行最小一致變更，必要時用 System Understanding & Impact Analysis 定位直接相依。保護有效資料及既有正常功能，不以吞錯、強制重置、無依據的 fallback 或額外限制掩蓋異常；合法的錯誤處理仍應保留。重大設計調整、正式環境操作及受保護資源依專案授權。

優先重用能重現原始失敗的驗證。需要回歸測試且有適合的行為介面時，先確認能捕捉修復前的問題，再驗證修復後結果；避免只能證明局部假象的測試。重跑原始情境及直接受影響的必要行為。若缺少合適測試入口或真實環境，說明證據界線，不因此強制重構或全面測試。

## 4. 收斂與交付

臨時診斷只收集必要資訊，遮蔽憑證、敏感資料及不必要的輸出；結束時清理本輪新增的臨時工具、診斷日誌與資源（保留有明確價值且獲授權的正式觀測）。不為除錯新增常駐管理層。沿用既有任務交付，簡述原症狀、根因證據、修正位置、原始情境及回歸驗證結果；區分已證實與尚未證實事項。根因及必要驗證成立即停止；反覆無進展則重新評估假設或取得最小必要證據，不原樣重試。可重用的教訓依既有經驗紀錄s 機制保存，不逐次新增報告。

## Sources and status

See [method sources](../../docs/method-sources.md#systematic-debugging) for attribution and limitations. Adapted from the author’s Workflow Library V0.13 snapshot (V0.2); this public candidate is not an independent effectiveness trial.
