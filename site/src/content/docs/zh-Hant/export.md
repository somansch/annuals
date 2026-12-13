---
title: "匯出事件"
description: "你的事件的 CSV 檔案，可從設定或透過操作取得。"
---

在**設定 → 裝置與服務 → Annuals** 下找到 **「Annuals 設定」中樞項目**，點擊**設定**，然後選擇 **「匯出事件為 CSV」**：它會立即產生檔案，提供**下載連結**（真正的檔案，欄位與 CSV 匯入完全相同，請見[匯入 CSV 檔案](../import-csv/)，因此剛匯出的檔案可以原樣再匯入），並以可複製的程式碼區塊直接顯示內容作為備用。下載的檔案以 UTF-8 位元組順序標記開頭，因此試算表程式開啟時，帶有重音符號的名稱不會變成亂碼；匯入時有沒有這個標記都能讀取。只包含手動新增以及由 CSV／ICS／vCard 匯入的事件；匯入的假日不包含在內，請改用[匯入國定假日](../holidays/)重新匯入。

**請對下載連結使用 Ctrl／Cmd＋點擊（或按右鍵 →「另存連結」），而不是直接點擊**：對於這類對話框中的任何連結，Home Assistant 自己的介面都會攔截直接點擊，當成應用程式內的導覽，因此下載永遠不會發生。對話框本身也會寫明這一點作為提醒。

若要排程／自動匯出（例如每晚備份），請改為呼叫 **`annuals.export_csv`** 操作。它一律會以回應資料傳回 CSV，也可以選擇同時寫入 HA 主機上的檔案：

**匯出並讀取回應**

```yaml
action: annuals.export_csv
response_variable: export
```

**直接匯出到檔案**

```yaml
action: annuals.export_csv
data:
  file_path: /config/annuals/backup.csv
```

`file_path` 必須位於 `configuration.yaml` 中 `homeassistant: allowlist_external_dirs` 列出的目錄內，與 CSV 匯入相同。
