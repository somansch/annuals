---
title: "CSS 變數"
description: "一次為所有 Annuals 卡片設定佈景主題。"
---

卡片編輯器能設定的每種顏色、字型大小和字型樣式，也都是 CSS 自訂屬性，其退回鏈最後會落在 Home Assistant 自己的佈景主題變數。因此：

- 在卡片編輯器中把欄位**留空**，就會繼承你的**佈景主題**（或任何自訂 CSS），而不是寫死的值。
- 在編輯器中設定則會為那一張卡片覆寫佈景主題，與任何其他個別卡片的設定相同。

若要一次為所有 Annuals 卡片設定佈景主題，請在佈景主題的 `styles` 下設定這些變數，或透過 `card-mod`／以 `annuals-card` 為目標的自訂 CSS 全域設定。

**命名。** 每個變數的格式都是 `--annuals-<scope>-<element>-<property>`：

| 部分 | 值 |
| --- | --- |
| **scope**（範圍） | `card`（整張卡片）、`row`（清單列中的任何內容）、`timeline`（時間軸版面自己的元素）、`status`（兩種版面共用的四種顏色） |
| **element**（元素） | 欄位自己的完整名稱：`full-name-type-name`、`day-separator-label`、`vip-badge` |
| **property**（屬性） | `color`、`background-color`、`size`、`weight`、`style`、`transform`、`decoration`、`spacing`、`width`、`image`、`opacity`、`repeat` |

## 參考

若某一列同時列出字型的多個屬性（`-size` / `-weight` / …），每一個都是獨立的變數，例如 `--annuals-row-name-size` 和 `--annuals-row-name-weight`。

**起始版本**欄的讀法：**3.0.0** 表示這個確切的名稱自 3.0.0 起就有效；**3.0.0 · 已更名**表示變數當時就已存在，但名稱不同，請見[從 3.0.0 升級](#從-300-升級)中的表格；**3.1.0** 表示新增，在此之前沒有可以設定的東西。顯示兩個版本的列，是由在不同時間加入的兩個部分組成，其中徽章的列需要特別仔細閱讀。

### 卡片

| 變數 | 影響 | 退回使用 | 起始版本 |
| --- | --- | --- | --- |
| `--annuals-card-title-color` | 卡片標題的文字顏色 | 繼承 | 3.0.0 |
| `--annuals-card-title-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` | 卡片標題的字型 | `1.2em` / 一般 | 3.0.0 · 已更名 |
| `--annuals-card-no-events-color` | [「沒有事件」的文字](../card/) | `--secondary-text-color` | 3.1.0 |
| `--annuals-card-no-events-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` | 該行文字的字型 | 繼承 / 一般 | 3.1.0 |
| `--annuals-card-background-color` / `-image` / `-size` / `-repeat` / `-opacity` | 卡片背景 | 透明 / 無 | 3.0.0 · 已更名 |
| `--annuals-card-nav-label-color` | [行事曆導覽](../card-navigation/#行事曆導覽)列上的期間 | `--primary-text-color` | 3.3.0 |
| `--annuals-card-nav-label-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` | 該期間的字型 | `12px` / `500` | 3.3.0 |
| `--annuals-card-nav-button-color` / `-background-color` | 導覽列的箭頭、模式按鈕和行事曆按鈕 | `--secondary-text-color` / `--secondary-background-color` | 3.3.0 |
| `--annuals-card-nav-button-height` | 導覽列上每個按鈕的高度與最小寬度 | `26px` | 3.3.0 |
| `--annuals-card-nav-button-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` | 「日」、「週」、「月」和「年」按鈕上的文字 | `11px` / `500` | 3.3.0 |
| `--annuals-card-nav-active-color` / `-background-color` | 所選的模式，以及選擇器取得焦點時的行事曆按鈕 | `--text-primary-color` / `--primary-color` | 3.3.0 |
| `--annuals-card-add-button-color` / `--annuals-card-edit-button-color` / `--annuals-card-delete-button-color` | 標題旁的 **+** 以及每列的鉛筆和垃圾桶（[從卡片新增、編輯和刪除](../card-navigation/#從卡片新增編輯和刪除)） | `--secondary-text-color` | 3.3.0 |
| `--annuals-card-add-button-hover-color` / `--annuals-card-edit-button-hover-color` / `--annuals-card-delete-button-hover-color` | 同樣的三個按鈕，在指標移到上面或鍵盤焦點在其上時 | `--primary-color`，垃圾桶為 `--error-color` | 3.3.0 |
| `--annuals-card-add-button-size` / `--annuals-card-edit-button-size` / `--annuals-card-delete-button-size` | 這三個按鈕的寬度與高度，圖案會隨之改變 | **+** 為 `28px`，每列的兩個為 `26px`（兩種精簡卡片為 `22px`，時間軸的清單中為 `18px`） | 3.3.0 |
| `--annuals-card-search-color` / `-background-color` / `-size` | [搜尋欄位](../card-navigation/#搜尋欄位) | `--primary-text-color` / `--secondary-background-color` / `12px` | 3.3.0 |

### 狀態：兩種版面共用

| 變數 | 影響 | 退回使用 | 起始版本 |
| --- | --- | --- | --- |
| `--annuals-status-accent-color` | 沒有特殊狀態的事件 | `--primary-text-color` | 3.0.0 · 已更名 |
| `--annuals-status-today-color` | 今天的事件 | `--error-color` | 3.0.0 · 已更名 |
| `--annuals-status-soon-color` | 在「即將」門檻內的事件 | `--warning-color` | 3.0.0 · 已更名 |
| `--annuals-status-past-color` | 過去的事件 | `--secondary-text-color` | 3.1.0 |

### 列：清單版面

| 變數 | 影響 | 退回使用 | 起始版本 |
| --- | --- | --- | --- |
| `--annuals-row-icon-color` | 所有列圖示共用的固定顏色 | 該列自己的狀態顏色 | 3.1.0 |
| `--annuals-row-name-color` ＋字型 | [名稱欄位](../card-list/#列欄位) | 繼承 / 一般 | 3.0.0 · 已更名 |
| `--annuals-row-last-name-color` ＋字型 | 姓氏欄位 | 繼承 / 一般 | 3.0.0 · 已更名 |
| `--annuals-row-full-name-color` ＋字型 | 全名欄位 | 繼承 / 一般 | 3.0.0 · 已更名 |
| `--annuals-row-type-color` ＋字型 | 類型欄位 | 繼承 / 一般 | 3.0.0 · 已更名 |
| `--annuals-row-info-name-color` / `--annuals-row-info-type-color` ＋字型 | **名稱＋類型**中的兩行 | 繼承 / 一般 | 3.1.0 |
| `--annuals-row-full-name-type-name-color` / `--annuals-row-full-name-type-type-color` ＋字型 | **全名＋類型**中的兩行 | 繼承 / 一般 | 3.1.0 |
| `--annuals-row-badge-color` / `--annuals-row-badge-background-color` ＋字型 | 次數徽章，包括文字和膠囊 | 繼承 / `rgba(128, 128, 128, 0.25)` | 3.0.0 · 已更名 |
| `--annuals-row-when-color` ＋字型 | 倒數欄位 | 繼承 / 一般 | 3.0.0 · 已更名 |
| `--annuals-row-date-color` ＋字型 | [日期欄位](../card-settings/#日期格式) | 繼承 / 一般 | 3.0.0 · 已更名 |
| `--annuals-row-custom-text-color` ＋字型 | [自訂文字欄位](../card-list/#列欄位) | 繼承 / 一般 | 3.0.0 · 已更名 |
| `--annuals-row-date-block-weekday-color` / `-day-` / `-month-` ＋字型 | [日期區塊](../card-list/#列欄位)的三行 | 次要 / 主要 / 次要文字顏色 | 3.1.0 |
| `--annuals-row-accent-bar-color` / `-width` | [強調條](../card-list/#列欄位)欄位 | 該列自己的顏色 / `3px` | 3.1.0 |
| `--annuals-row-calendar-color` ＋字型 | [外部行事曆事件](../card-settings/#外部行事曆)自己各欄位共用的退回值 | `--secondary-text-color` | 3.0.0 · 已更名 |
| `--annuals-row-calendar-time-color` / `-location-` / `-description-` ＋字型 | 那三個欄位，各自獨立 | `--annuals-row-calendar-color` | 3.1.0 |
| `--annuals-row-highlight-past-color` / `-today-` / `-soon-` | 各狀態的列色調 | `--secondary-text-color` / 對應的狀態顏色 | 3.0.0 · 已更名 |
| `--annuals-row-vip-badge-color` / `-background-color` | VIP 徽章：星號，以及它後面的圓盤 | 白色 / `--error-color` | 3.1.0 / 3.0.0 |
| `--annuals-row-important-badge-color` / `-background-color` | 重要徽章：圖案和圓盤 | 白色 / `--annuals-status-soon-color` | 3.1.0 / 3.0.0 |
| `--annuals-row-todo-badge-color` / `-background-color` | [待辦事項](../card-settings/#待辦事項)圖釘：圖案和圓盤 | `--error-color` / 透明 | 3.0.0 / 3.1.0 |
| `--annuals-row-day-separator-color` / `-width` / `-style` | [日分隔線](../card-list/#日週和月份分隔線) | `--primary-text-color` / `1px` / 點線 | 3.1.0 |
| `--annuals-row-week-separator-…` / `--annuals-row-month-separator-…` | 同樣的三項，依級別 | 虛線 / 實線 | 3.1.0 |
| `--annuals-row-day-separator-label-color` / `-background-color` ＋字型 | 該線條的[標籤](../card-list/#日週和月份分隔線)及其底板 | `--primary-text-color` / 卡片背景 / `0.75em` | 3.1.0 |
| `--annuals-row-week-separator-label-…` / `--annuals-row-month-separator-label-…` | 同上，依級別 | 同上 | 3.1.0 |

另外還有三個變數是由卡片寫入每一列，而不是從佈景主題讀取，列在這裡只是為了讓 `card-mod` 規則可以讀取它們：`--annuals-row-resolved-icon-color`、`--annuals-row-resolved-bar-color` 和 `--annuals-row-resolved-text-color` 存放該列經過[整條鏈](../card-design/#列的顏色)後實際得出的結果。從佈景主題設定它們沒有任何作用。

### 時間軸

| 變數 | 影響 | 退回使用 | 起始版本 |
| --- | --- | --- | --- |
| `--annuals-timeline-header-color` ＋字型 | 標頭句子 | 繼承 / 一般 | 3.0.0 |
| `--annuals-timeline-tooltip-color` ＋字型 | 圓點的提示文字 | `--secondary-text-color` / 一般 | 3.0.0 |
| `--annuals-timeline-list-color` ＋字型 | 可展開的詳細資料清單 | 繼承 / 一般 | 3.0.0 |
| `--annuals-timeline-button-color` ＋字型 | 詳細資料／更多按鈕 | `--secondary-text-color` / 一般 | 3.0.0 |
| `--annuals-timeline-line-color` / `-width` / `-style` | 水平軸線 | `--divider-color` / `4px` / 實線 | 3.0.0 |
| `--annuals-timeline-divider-color` / `-width` / `-style` | 垂直的過去／未來分隔線 | `--divider-color` / `4px` / 實線 | 3.0.0 |
| `--annuals-timeline-vip-badge-color` / `--annuals-timeline-important-badge-color` / `--annuals-timeline-todo-badge-color` | VIP 星號 / 重要圖案 / [待辦事項](../card-settings/#待辦事項)圖釘，用於圓點上以及標頭和詳細資料清單中 | `--error-color` / `--annuals-status-soon-color` / `--error-color` | 3.0.0 · 已更名 |

## 從 3.0.0 升級

每個變數都改用了這套命名方式，因此針對 3.0.0 撰寫的佈景主題需要更新其中的 Annuals 名稱。卡片本身的設定完全沒有改變，也沒有任何卡片看起來不同，改變的只有佈景主題或 `card-mod` 規則所指向的名稱。目前的情況是：

| | |
| --- | --- |
| **83 個名稱沒有改變** | 所有 `--annuals-row-<field>-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing`，加上 `--annuals-card-title-color` 以及時間軸的四個文字與線條變數。不需要做任何事。 |
| **40 個名稱已改變** | 列於下方。 |
| **125 個名稱是新的** | 在[參考](#參考)中標示為 *3.1.0*。 |

> **其中兩個改變的是意義，而不只是拼寫。** 在 3.0.0 中，`--annuals-vip-badge-color` 和 `--annuals-important-badge-color` 為徽章後面的**圓盤**上色，而上面的符號一律是白色。在 3.1.0 中，兩個部分是分開的，名稱中沒有 `background` 的是**符號**。因此這兩個必須改成 `--annuals-row-vip-badge-background-color` 和 `--annuals-row-important-badge-background-color`，請注意中間的 **background**。若只是加上 `row` 範圍，你就會在不知不覺中為另一個部分上色。待辦事項徽章不受影響：它的 `-color` 一直都是指符號，現在仍然如此。

**全部 40 個更名**

**狀態顏色加上 `status` 範圍**

| 3.0.0 | 3.1.0 |
| --- | --- |
| `--annuals-accent-color` | `--annuals-status-accent-color` |
| `--annuals-soon-color` | `--annuals-status-soon-color` |
| `--annuals-today-color` | `--annuals-status-today-color` |

**卡片自己的標題與背景加上 `card` 範圍**

| 3.0.0 | 3.1.0 |
| --- | --- |
| `--annuals-bg-color` | `--annuals-card-background-color` |
| `--annuals-bg-image` | `--annuals-card-background-image` |
| `--annuals-bg-opacity` | `--annuals-card-background-opacity` |
| `--annuals-bg-repeat` | `--annuals-card-background-repeat` |
| `--annuals-bg-size` | `--annuals-card-background-size` |
| `--annuals-title-decoration` | `--annuals-card-title-decoration` |
| `--annuals-title-size` | `--annuals-card-title-size` |
| `--annuals-title-spacing` | `--annuals-card-title-spacing` |
| `--annuals-title-style` | `--annuals-card-title-style` |
| `--annuals-title-transform` | `--annuals-card-title-transform` |
| `--annuals-title-weight` | `--annuals-card-title-weight` |

**列的欄位加上其字型屬性原本就有的 `row` 範圍**

| 3.0.0 | 3.1.0 |
| --- | --- |
| `--annuals-badge-bg-color` | `--annuals-row-badge-background-color` |
| `--annuals-badge-color` | `--annuals-row-badge-color` |
| `--annuals-calendar-color` | `--annuals-row-calendar-color` |
| `--annuals-date-color` | `--annuals-row-date-color` |
| `--annuals-full-name-color` | `--annuals-row-full-name-color` |
| `--annuals-highlight-past-color` | `--annuals-row-highlight-past-color` |
| `--annuals-highlight-soon-color` | `--annuals-row-highlight-soon-color` |
| `--annuals-highlight-today-color` | `--annuals-row-highlight-today-color` |
| `--annuals-last-name-color` | `--annuals-row-last-name-color` |
| `--annuals-name-color` | `--annuals-row-name-color` |
| `--annuals-row-template` | `--annuals-row-grid-template` |
| `--annuals-row-text-decoration` | `--annuals-row-custom-text-decoration` |
| `--annuals-row-text-size` | `--annuals-row-custom-text-size` |
| `--annuals-row-text-spacing` | `--annuals-row-custom-text-spacing` |
| `--annuals-row-text-style` | `--annuals-row-custom-text-style` |
| `--annuals-row-text-transform` | `--annuals-row-custom-text-transform` |
| `--annuals-row-text-weight` | `--annuals-row-custom-text-weight` |
| `--annuals-text-color` | `--annuals-row-custom-text-color` |
| `--annuals-type-color` | `--annuals-row-type-color` |
| `--annuals-when-color` | `--annuals-row-when-color` |

**時間軸的徽章把版面放在最前面，與其他所有時間軸變數相同**

| 3.0.0 | 3.1.0 |
| --- | --- |
| `--annuals-important-badge-timeline-color` | `--annuals-timeline-important-badge-color` |
| `--annuals-todo-badge-timeline-color` | `--annuals-timeline-todo-badge-color` |
| `--annuals-vip-badge-timeline-color` | `--annuals-timeline-vip-badge-color` |

**徽章的兩個部分現在依其上色的對象命名**

| 3.0.0 | 3.1.0 |
| --- | --- |
| `--annuals-important-badge-color` | `--annuals-row-important-badge-background-color` |
| `--annuals-todo-badge-color` | `--annuals-row-todo-badge-color` |
| `--annuals-vip-badge-color` | `--annuals-row-vip-badge-background-color` |
