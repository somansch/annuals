---
title: "匯入 CSV 檔案"
description: "檔案的欄位、再次匯入，以及按排程匯入。"
---

在**設定 → 裝置與服務 → Annuals** 下找到 **「Annuals 設定」中樞項目**，點擊**設定**，然後選擇 **「匯入事件」→「CSV」**。匯入適合用來一次帶入整份聯絡人清單，而不必逐一新增事件。

檔案需要包含下列欄位的標題列：

| 欄位 | 必填 | 說明 |
|---|---|---|
| `name` | 是 | 這是誰的事件。 |
| `type` | 是 | 內部英文鍵值之一，不分大小寫：`birthday`、`anniversary`、`name_day`、`wedding_anniversary`、`memorial`、`pet_birthday`、`work_anniversary`、`custom`、`one_time`。一律使用英文，不受語言設定影響；這裡不接受翻譯後的標籤。 |
| `day`、`month` | 是 | 重複的日期。 |
| `year` | 否，但 `one_time` 必填 | 不知道時留空；`one_time` 的列不允許留空，請見[新增事件](../events/)。 |
| `icon` | 否 | 用來覆寫該類型預設圖示的 MDI 圖示名稱（例如 `mdi:cake-variant`）。 |
| `vip` | 否 | 接受 `1`/`true`/`yes`/`y`/`x`（不分大小寫），將事件標記為 VIP。否則請留空或省略該欄。 |
| `deceased` | 否 | 與 `vip` 的值相同，適用於 `birthday`、`name_day`、`pet_birthday` 和 `wedding_anniversary`：已故者的日子，請見[已故者的日子](../special-days/#已故者的日子)。其他類型一律忽略。 |
| `last_name` | 否 | 與 `name` 分開保存，請見[新增事件](../events/)。 |
| `end_date` | 否 | 僅限 `one_time` 的列：晚於該列本身日期的 ISO `YYYY-MM-DD` 日期，會讓它成為多日事件（請見[橫跨多天的事件](../one-time/#橫跨多天的事件)）。 |
| `nth`、`weekday` | 否 | 僅限 `custom` 的列，而且必須兩者一起填寫：即[依規則而非固定日期的日子](../events/#依規則而非固定日期的日子)中所述的重複規則。`nth` 是 `1` 到 `4`，或以 `-1` 代表該月的最後一個；`weekday` 是從代表星期一的 `0` 到代表星期日的 `6`。該列本身的 `month` 是規則適用的月份，此時不會讀取它的 `day`。 |
| `person` | 否 | 僅限七種每年類型：`person.*` 實體 ID，其照片會代表此事件，請見[新增事件](../events/)。 |
| `interval`、`interval_unit` | 否 | 僅限 `custom` 的列，必須兩者一起填寫，而且要有 `year`：即[每隔幾個月或幾年重複的日期](../events/#每隔幾個月或幾年重複的日期)中所述的重複間隔。`interval` 是整數，`interval_unit` 是 `months` 或 `years`。 |
| `time`、`end_time` | 否 | 僅限 `one_time` 的列：`HH:MM`，請見[當天的時間](../one-time/#當天的時間)。`end_time` 需要有 `time`，在單日的列中必須晚於它。 |
| `keep_after`、`keep_days` | 否 | 僅限 `one_time` 的列：`keep_after` 與 `vip` 的值相同，會在事件結束後保留它；`keep_days` 是之後保留的天數（留空：直到你刪除它），請見[日期過後保留事件](../one-time/#日期過後保留事件)。 |

即使值為空也請保留每個欄位，結尾少了逗號的列會讓後面的值往左位移。多出一個儲存格的列會在忽略該儲存格後讀取。儲存格可以用逗號、分號或定位字元分隔（以標題列使用的為準），因此由寫入分號的試算表程式儲存的檔案可以直接匯入。

```csv
name,type,day,month,year,icon,vip,last_name,end_date,nth,weekday,person,interval,interval_unit,time,end_time,deceased,keep_after,keep_days
Anna,birthday,12,4,1988,,,Miller,,,,person.anna,,,,,,,
Max,pet_birthday,3,9,2020,mdi:dog,,,,,,,,,,,,,
Acme Corp,work_anniversary,1,7,2015,,,,,,,,,,,,,,
Test Custom,custom,1,1,,mdi:test-tube,1,,,,,,,,,,,,
Family Vacation,one_time,15,7,2026,mdi:airplane,,,2026-07-29,,,,,,,,,,
Mothers Day,custom,1,5,,mdi:flower,,,,2,6,,,,,,,,
Dentist,custom,10,3,2026,mdi:tooth,,,,,,,6,months,,,,,
Concert,one_time,20,9,2026,mdi:music,,,,,,,,,20:00,22:30,,,
Moved In,one_time,1,3,2026,mdi:home,,,,,,,,,,,,1,
```

之後重新匯入同一個 CSV（例如按排程同步的集中維護檔案）不會產生重複的事件。每一列都會依類型＋日／月＋名稱與現有項目比對（不含年份或 last_name，因此更正錯誤的出生年份或補上原本缺少的姓氏，仍會對應到同一個人）；若有對應，就會就地更新該事件的資料，而不是新增第二個。唯一的例外是某列的姓氏與對應項目已有的姓氏不同：Anna Miller 和 Anna Smith 都在 5 月 3 日出生，是兩個人，也會保持為兩個事件。這只適用於由 CSV 匯入的事件；手動新增的事件絕不會被之後的匯入更動或比對。

若要排程或自動匯入（而不是每次都在介面上點選），請從自動化、腳本或「設定 → 工具 → 操作」呼叫 **`annuals.import_csv`** 操作。欄位相同，依檔案內容避免重複的行為也與手動匯入相同。CSV 可以用內嵌文字提供，也可以用 HA 主機上的路徑提供：

**從檔案路徑匯入**

```yaml
action: annuals.import_csv
data:
  file_path: /config/annuals/contacts.csv
```

**從內嵌內容匯入**

```yaml
action: annuals.import_csv
data:
  content: |
    name,type,day,month,year,icon,vip,last_name
    Anna,birthday,12,4,1988,,,Miller
```

`file_path` 必須位於 `configuration.yaml` 中 `homeassistant: allowlist_external_dirs` 列出的目錄內。搭配**時間觸發器**，就能按排程讓集中維護的 CSV 保持同步，不需要手動重新上傳。
