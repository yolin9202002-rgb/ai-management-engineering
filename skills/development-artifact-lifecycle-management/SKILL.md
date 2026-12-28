---
name: development-artifact-lifecycle-management
description: Organize development artifacts by purpose, ownership, isolation, retention, and safe retirement. Use when defining workspace locations, generating temporary or derived artifacts, managing worktrees or delivery copies, or resolving accumulated development resources; do not treat routine use as authorization to delete protected data or redesign the workspace.
---

# 開發產物生命週期管理｜Development Artifact Lifecycle Management

> v0.6.0 Public Release｜selected source revision V0.4｜待實際試行

依 [核心工作原則](../../principles/core-principles.md) 及專案有效契約。維持正式工程資產與運作環境完整，從產物建立之前降低副本、污染及維護成本；可獨立改善工程環境或隨任務使用，不新增常駐管理器、清冊、例行清理 Gate 或操作授權。

## 1. 先確認必要性、用途及存放責任

建立檔案、目錄、工作區、診斷工具、交付包或資料副本前，先判斷現有成果、版本、直接引用或工具原生功能是否足夠。只有具實際用途才建立；優先更新或重用已有資源，不以任務編號、重試次數或 Agent 數量建立平行副本。辨識預期使用者／consumer、有效期間、唯一性與可重建性；從建立時利用既有目錄、命名、工具設定或版本資訊使開發產物的用途、存放責任及適用時的版本可辨識，能被後續工作重用、核對或納入安全退役範圍，不逐檔登記。

依實際用途區分：正式維護資產（Source、正式測試、必要設定與規格）；運作及環境資料（依用途、權限、資料責任隔離）；有效工作及交付（目前規劃、審查、交付）；臨時與衍生產物（一次性診斷、測試輸出、可重建 build/cache、暫存及隔離工作副本）；歷史與復原資源（必要備份、回退版本、不可重建證據）。分類不由副檔名、是否被 Git 追蹤或檔案大小單獨決定。正式測試的重構與退役依 [Test Suite Engineering & Maintenance](../test-suite-engineering-maintenance/SKILL.md)；傳遞內容與接收需求依 [Information Handoff](../information-handoff/SKILL.md)。

## 2. 使用既有目錄與工具配置在源頭隔離

依專案已定的 Source、正式資料、工作／交付、暫存及封存位置安排資源。工具支援時直接配置輸出根、測試暫存、build、cache、工作區或忽略規則，將臨時與衍生開發產物隔離於可辨識的開發位置，不污染正式 Source／運作資料；此責任不因直接存取、交付形式或使用工具改變。正式測試、必要工具與設定仍依專案維護；不為形式上的乾淨搬移有效資產或破壞既有入口。沒有合適位置時，依實際環境及授權採最小補充，重大目錄遷移或安全邊界改變由權責者裁決；不強制通用資料夾名稱。

核對實際解析後路徑、權限、執行根與資料根；注意符號連結、junction、共享掛載、長路徑及工具清理作用域。並行或有副作用的工作採必要隔離，避免互相覆寫及誤用正式資料。Git ignore 只影響追蹤／顯示，不是安全隔離、保存或刪除證據；具高影響的隔離以適當權限、獨立環境或工具控制落實。原生暫存目錄、保留設定或 out-of-source build 足夠就沿用；會在開始時清空的目錄只供相應專用工作，不混放正式資料、唯一證據或並行工作。

## 3. 保存有效成果與版本，避免複製歷史

沿用既有 Git、版本庫、備份及正式資料責任。可由有效版本與受控依賴重建時，不為每次審查額外複製完整 Source 或建立新工作樹；確需隔離、交付或復原才建立最小足夠副本。對需要保存的結果／證據，按價值核對來源、版本、完整性、可取得性及復原所需依賴。雜湊相同只表示位元內容相同，不能證明用途、權限或保存義務相同；Git commit 也不自動保存未追蹤檔、忽略資料、外部依賴、未提交變更或獨立 repository 的內容。附件有效期不等於長期保存保證。

需保存的產物沿既有有效來源、版本或備份機制保留；交付副本可由新版本取代，但不能只憑檔名或日期判斷。保存期、歷史稽核及復原責任依專案契約，不預設固定天數或一律存檔；封存不是清理，沒有長期價值的可重建副本無須轉存。

知識紀錄保存可重用判斷與證據定位，而非複製完整現場。若正式啟動或部署依賴歷史暫存配置，先將必要內容納入正式 owner，驗證新入口並取得必要切換授權，再退役舊資源。

## 4. 用途完成後安全退役

在已授權工作範圍內，依實際用途完成、無待用 consumer、無活動寫入／工作及保存責任解除判斷退役；先判斷保存價值與義務；確無保存價值及義務的產物不需再製備份。需保存的唯一成果、必要證據與回退資源須可靠保存，若以可重建為理由，核對必要版本、輸入與工具仍可取得。先取得精確候選範圍與唯讀狀態；有誤刪風險時用現成列舉或 dry-run 核對，不額外建立永久清理機制。保護正式資料、其他人的工作、未提交／未追蹤／被忽略的有價值內容、獨立版本庫、鎖定或暫不可達資源；不以名稱、年齡、Git clean 狀態、HEAD 有 ref 或重複 hash 單獨決定刪除。

工作樹退役時以版本工具核對 repository 身分、分支／提交可達性、實際工作內容及相關資料保存，採適用原生移除方式；不使用強制刪除繞過未保存變更、鎖定、子模組或權限保護。prune 只處理相應失效管理資訊，不當作工作成果保存或一般檔案清理。受保護資源、授權不足、路徑不明或無法確認用途時保留並明示具體缺口，只停止受影響清理。必要的不可逆操作按權責取得確認，不能將清理權限擴展為 commit、push、部署或修改正式資料的權限。

## 5. 以實際環境證據完成，避免額外管理負擔

透過相關實際產物、工具狀態、目錄或差異核對：新輸出位於適當位置且可辨識、正式資產不受污染、必要交付仍可取得、臨時產物可納入後續安全清理，已確認無用副本依授權退役。只在有材料性資源問題時擴大盤點、計量或改善工具設定；區分邏輯檔案大小、實際配置量、耗時與人工維護成本，不以刪除量或零未追蹤檔評價成果。沿現有任務交付簡述有價值的改變、保留原因與剩餘風險；不要求逐檔報告或清理全部歷史。直接改善造成累積的建立／輸出方式，達到當前目的即停止。

## Sources and status

See [method sources](../../docs/method-sources.md#development-artifact-lifecycle-management) and [v0.6.0 selected adaptations](../../docs/method-sources.md#v060-selected-adaptations) for attribution and limitations. Selected public adaptation of the author’s method revision V0.4; not a full upstream copy or an independent effectiveness trial. Earlier public text and attribution are retained where applicable.
