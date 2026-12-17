---
name: performance-analysis-optimization
description: Investigate and improve measured software performance, resource consumption, or unnecessary work using representative workload baselines, focused runtime evidence, and comparable verification. Use for material slowness, idle activity, repeated work, resource regressions, or approved performance improvements; not as a mandatory benchmark for every change.
---

# 效能分析與優化｜Performance Analysis & Optimization

> V0.3｜v0.4.0 公開候選｜待實際試行

依 [核心工作原則](../../principles/core-principles.md) 及專案契約。提供效能診斷與量測方法；與 System Understanding & Impact Analysis、Systematic Debugging、Implementation、TDD & Effective Verification 按需組合。唯讀調查不授予修復、部署或正式環境操作權限，不新增 Gate。

## 1. 確認真正值得改善的工作

先確定使用情境、實際痛點、預期行為及效能目標；依需要觀察啟動、互動延遲、批次完成時間、閒置負載、CPU、記憶體、I/O、網路、外部額度或工作次數。區分單次慢操作、重複觸發、資料量成長及無實際需求的工作。沒有材料性問題或效益不足以抵銷成本時，不主動進行全面效能盤點。已有有效資料與測量直接重用。

## 2. 找到實際瓶頸與無效工作

沿正常觸發、處理、結果與終止位置，確認讀取、下載、驗證、運算、寫入、掃描及背景工作的次數、必要性、可重用性。依有效契約區分已有合格結果的普通讀取、必要輸入變化、合法缺口或失效，以及稽核／重播等不同目的；對各相關情境定位應做與不應做的工作，不將其中一條路徑的必要查驗強加給其他路徑。對需要證明的效能問題，在代表性情境取得基準；按需使用既有計時、工作計數、CPU profile、trace、記憶體快照或聚焦觀測。先用最便宜而充分的證據定位，不預設使用完整 profiler 或建立觀測平台。明顯重複工作可由 Source 與直接行為證據定位；計數器只支持其覆蓋的事件，無新增下載或寫入不能證明無重算，單一入口耗時不能代表其他路徑。先核實量測入口是否會觸發受保護操作；未授權則重用已有證據、採適當隔離或交付具體缺口及待授權量測，不以無關指標替代。未量測的速度改善不得寫成實測成果。

確認熱點是否真的支配目標指標，區分 CPU、I/O、外部等待、排程、資料量、重複運算及資源未釋放；分析實際執行證據，再對應 Source 責任與觸發原因。必要時以控制單一關鍵變因的對照驗證假設。診斷資訊須有界，不能為觀測而改變工作本身或洩漏敏感資料。

## 3. 優先消除工作，再改善執行方式

先比較取消無價值工作、重用有效結果、避免重複觸發、合併必要處理、縮小輸入／工作範圍，再考慮演算法、批次、I/O 或資料結構改善。只有瓶頸證據及必要契約支持時才採用快取、平行化、背景處理或新增機制；同時考慮失效策略、資料一致性、資源競爭、失敗處理及維護成本。不能為速度降低正確性、資料資格、精度、安全或正常使用能力。合理的歷史補缺與必要驗證不得被當成無效工作刪除。

依授權及 Implementation 選最小一致修改；重要介面或正式責任變更交有權者決定。唯讀調查交付瓶頸、原因、證據及建議即可，不擅自實作。

## 4. 用可比較的結果判斷改善

若宣稱速度、資源或成本改善，前後測量應對應相同有效工作、輸入規模、版本與必要環境條件；記錄會影響比較的快取冷暖、併發、外部服務、背景負載與錯誤／完成數（按情境適用）。確認工作真的完成且結果等價，避免因跳過工作、測量錯誤範圍或失敗提早結束而得到虛假改善。按波動與裁決風險選足夠重複次數；單次粗估明示限制，不用噪音或不相容基準裁決方案。

重用既有正確性證據，補直接受影響的行為與效能驗證。沿既有交付簡述情境、量測方法、基準、修改後結果、差異、必要行為是否保持及證據位置；區分測量、Source 推論與未知。無可比較數據時只說明已證實的工作量／結構變化或待證假設，不宣稱速度百分比。未授權或不可取得的實際環境只限制相關結論。

## 5. 完成即停止

原始效能目標、必要正確性及材料性風險達成即結案；若無收益、收益不確定或額外機制成本更高，停止或依權責回退該方案。反覆改善無實質進展時重新評估瓶頸，不無限微調。清理臨時診斷工具與資源；正式觀測僅在有持續價值且獲授權時保留。不新增固定效能報告、常駐監控或定期全量 benchmark。模型、工具與有效證據可使調查更直接時，縮減不必要工作。

## Sources and status

See [method sources](../../docs/method-sources.md#performance-analysis-optimization) for public attribution and limitations. Adapted from the author’s Workflow Library V0.14 R3 Rev2 candidate (source revision V0.3); private evidence and project-specific history are excluded. This public candidate is not an independent effectiveness trial.
