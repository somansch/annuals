---
title: "實體"
description: "每個事件的感測器、行事曆，以及它們的所有屬性。"
---

你新增的每個事件都是自己的設定項目，標題為 `<Type>: <Name>`（例如「生日：Anna」），讓整合頁面可以依類型分組和搜尋。在首次設定時建立的唯一 **「Annuals 設定」中樞項目**，則擁有依類型共用的行事曆（以及未來任何跨事件的實體）。除了 [Annuals 設定](../settings/)中列出的工具之外，它沒有自己的事件欄位；除非你要移除整個整合，否則請勿手動刪除它。

| 實體 | 說明 |
|---|---|
| `sensor.annuals_<type>_<name>` | 每個事件一個。狀態是距離下一次的天數（[日期過後保留](../one-time/#日期過後保留事件)的一次性事件則為負數）；顯示名稱是翻譯後、帶有類型的事件名稱（例如「Anna 生日」）。entity_id 中的 `<type>` 讓兩個同名的事件（例如生日和結婚紀念日）不會衝突，適用於包括「自訂」在內的每種類型。 |
| `calendar.annuals_<type>` | 每種事件*類型*一個（連同假日與證券交易所共十一個），以該類型命名（例如「生日」），彙總你所有項目中該類型的每個事件；可從內建的行事曆儀表板開啟。 |

每個事件感測器的屬性：

| 屬性 | 說明 |
|---|---|
| `state` | 距離下一次的天數。 |
| `type` | `birthday`、`anniversary`、`name_day`、`wedding_anniversary`、`memorial`、`pet_birthday`、`work_anniversary`、`custom`、`one_time`、`holiday`、`market`（請見[證券交易所日期](../stock-exchange/)）其中之一。 |
| `type_label` | 上述類型翻譯成 Home Assistant 所設定的伺服器語言（例如「Birthday」／「生日」），方便組成句子，不必自己寫死每種類型的標籤。 |
| `name` | 輸入的原始名稱（例如「Anna」），不含實體顯示名稱中內建的類型文字，方便在儀表板上組成句子。 |
| `last_name` | 輸入的**姓氏**欄位，未設定時為空字串。對於 `holiday` 事件一律為空字串。 |
| `full_name` | `name`＋`last_name`（例如「Anna Miller」），未設定姓氏時只有 `name`。對於 `holiday` 事件一律等於 `name`。 |
| `next_date` | 下一次的日期（ISO 格式）；對於 `one_time` 事件則是它固定、不重複的日期，方便建立倒數顯示。 |
| `previous_date` | 僅限 `holiday` 和 `market` 事件：今天之前最近一次的日期（ISO 格式），在第一次發生之前為 `null`。卡片的**過去天數**範圍就是從它往回計算，因為日期會移動的假日，一年前並不在今年的這一天。 |
| `occurrence_number` | 下一次日期是第幾次（例如 30 歲生日為 `30`），未輸入年份時為 `null`。對於 `holiday` 和 `one_time` 事件一律為 `null`，因為兩者都不是以適用「次數」的方式重複。 |
| `reminder_message` | `state` 的現成倒數用語，已翻譯，例如「7 天後」、「明天」或「今天」，語言與 `type_label` 相同。 |
| `day`、`month`、`year` | 輸入的事件日期（不知道年份時 `year` 為 `null`；`one_time` 事件則一定有值，請見[新增事件](../events/)）。不適用於 `holiday` 事件，因為國定假日的日期會逐年變動，請改看 `next_date`。對於有重複規則的 `custom` 事件，`day` 是清除規則後會回到的日期，而不是它所在的日期；`next_date` 才是它實際落在的日期。 |
| `weekday`、`nth` | 僅限有重複規則的 `custom` 事件（請見[依規則而非固定日期的日子](../events/#依規則而非固定日期的日子)）：`weekday` 是從代表星期一的 `0` 到代表星期日的 `6`，`nth` 是 `1` 到 `4`，或以 `-1` 代表該月的最後一個。沒有規則的事件兩者都沒有，因此只要它們存在，就表示「這個日期是規則」。 |
| `interval`、`interval_unit` | 僅限有重複間隔的 `custom` 事件（請見[每隔幾個月或幾年重複的日期](../events/#每隔幾個月或幾年重複的日期)）：數字，以及 `months` 或 `years`。此時 `occurrence_number` 計算的是從儲存日期起的間隔次數。 |
| `person`、`entity_picture` | 僅限設定了**人員**的事件：`person.*` 實體 ID，以及作為感測器自身圖片的該人員照片。 |
| `time`、`end_time` | 僅限設定了時間的 `one_time` 事件：`HH:MM`，請見[當天的時間](../one-time/#當天的時間)。 |
| `todo` | 若[年度設定](../settings/#年度設定自動里程碑)中所選的待辦清單之一有尚未完成的項目目前對應到此事件，則為 `true`，否則為 `false`（未選擇任何清單時也一律為 `false`）。 |
| `vip` | 若此事件設定了 **VIP 年度事件**標記則為 `true`，否則為 `false`。 |
| `deceased` | 在標記為**已故**的生日、命名日、寵物生日或結婚紀念日上為 `true`，其他一律為 `false`，請見[已故者的日子](../special-days/#已故者的日子)。此時它的 `reminder_message` 會寫成*本應是今天*。 |
| `important` | 若即將到來的次數符合該類型在[年度設定](../settings/#年度設定自動里程碑)中的某個里程碑則為 `true`，否則為 `false`（未輸入年份時一律為 `false`，因為沒有次數可以檢查；`one_time` 事件也因同樣的原因一律為 `false`）。 |
| `category`、`country`、`subdivision`、`holiday_key` | 僅限 `holiday` 和 `market` 事件：匯入假日的類別（請見[匯入國定假日](../holidays/)）、國家代碼（`market` 事件則為市場代碼，例如 `XNYS`）、行政區代碼（未選擇時為空），以及用來對應實際日期／補假日期另一方的固定識別鍵值（例如「New Year's Day」）。其他類型為 `null` 或不存在。 |
| `observed` | 僅限 `holiday` 事件：若此實體追蹤的是假日實務上的補假日期（因週末而移動），而不是實際日期，則為 `true`，請見[匯入國定假日](../holidays/)。其他類型為 `false` 或不存在。 |
| `end_date`、`days_until_end`、`duration_days`、`in_progress`、`reminder_message_end` | 僅限多日的一次性事件（請見[橫跨多天的事件](../one-time/#橫跨多天的事件)）：以 ISO 日期表示的最後一天、距離該日的倒數、事件涵蓋的天數、目前是否正在進行，以及已翻譯的結束倒數用語。單日事件和其他所有類型都沒有這些屬性。 |
| `days_since` | 僅限[日期過後保留](../one-time/#日期過後保留事件)的一次性事件，而且只在事件結束之後：距離事件最後一天已過的天數。其他情況都沒有這個屬性。 |
| `break_part` | 僅限 `holiday` 事件：此實體是連休的哪個部分，`start`、`end` 或 `day`（請見[學校假期](../holidays/#學校假期和其他連休)）。單日假日和其他所有類型都是 `null`，因此針對它的篩選條件不會影響這些事件。 |

每種類型的行事曆屬性（Home Assistant 標準的行事曆實體屬性，反映該類型目前正在進行或接下來的事件）：

| 屬性 | 說明 |
|---|---|
| `state` | 今天落在該類型的某個事件中時為 `on`（持續一整天；若是設有[時間](../one-time/#當天的時間)的一次性事件，則為它自己的時段），否則為 `off`。 |
| `message` | 行事曆中顯示的事件摘要，例如「Anna - 生日 (26)」（自訂和一次性事件只有名稱，因為重複寫出類型或一律為 `null` 的次數是多餘的）。 |
| `all_day` | 為 `true`，設有當天時間的一次性事件除外。 |
| `start_time`、`end_time` | 事件的日期，格式為 `YYYY-MM-DD HH:MM:SS`（從午夜開始，到隔天午夜結束；若是設有當天時間的一次性事件，則為它自己的時間）。 |
| `location`、`description` | 一律為空，目前不會填入內容。 |
