---
title: "CSS 变量"
description: "一次为所有 Annuals 卡片设置主题。"
---

卡片编辑器能设置的每一种颜色、字体大小和字体样式，同时也是一个 CSS 自定义属性，其回退链最终指向 Home Assistant 自身的主题变量。因此：

- 在卡片编辑器中将某个字段**留空**，它就会继承你的**主题**（或任何自定义 CSS），而不是使用写死的值。
- 在编辑器中设置它，则会为那一张卡片覆盖主题，与任何其他针对单张卡片的设置一样。

要一次为所有 Annuals 卡片设置主题，请在主题的 `styles` 下设置这些变量，或通过 `card-mod`/自定义 CSS 以 `annuals-card` 为目标进行全局设置。

**命名。** 每个变量都写作 `--annuals-<scope>-<element>-<property>`：

| 部分 | 取值 |
| --- | --- |
| **scope** | `card`（整张卡片）、`row`（列表行中的任何内容）、`timeline`（时间轴布局自身的元素）、`status`（两种布局共用的四种颜色） |
| **element** | 字段自身的名称，完整拼写——`full-name-type-name`、`day-separator-label`、`vip-badge` |
| **property** | `color`、`background-color`、`size`、`weight`、`style`、`transform`、`decoration`、`spacing`、`width`、`image`、`opacity`、`repeat` |

## 参考

如果某一行把字体的多个属性列在一起（`-size` / `-weight` / …），则每个都是独立的变量，例如 `--annuals-row-name-size` 和 `--annuals-row-name-weight`。

**自版本**一列的含义：**3.0.0** - 这个确切的名称自 3.0.0 起可用；**3.0.0 · 已更名** - 该变量当时已存在，但名称不同，参见[从 3.0.0 升级](#从-300-升级)中的表格；**3.1.0** - 新增，此前没有可设置的内容。显示两个版本的行有两个部分，它们在不同时间加入，其中徽章的行尤其需要仔细阅读。

### 卡片

| 变量 | 影响 | 回退到 | 自版本 |
| --- | --- | --- | --- |
| `--annuals-card-title-color` | 卡片标题的文字颜色 | 继承 | 3.0.0 |
| `--annuals-card-title-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` | 卡片标题的字体 | `1.2em` / 常规 | 3.0.0 · 已更名 |
| `--annuals-card-no-events-color` | [“无事件”那一行](../card/) | `--secondary-text-color` | 3.1.0 |
| `--annuals-card-no-events-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` | 该行的字体 | 继承 / 常规 | 3.1.0 |
| `--annuals-card-background-color` / `-image` / `-size` / `-repeat` / `-opacity` | 卡片背景 | 透明 / 无 | 3.0.0 · 已更名 |
| `--annuals-card-nav-label-color` | [日历导航](../card-navigation/#日历导航)栏上的时间段 | `--primary-text-color` | 3.3.0 |
| `--annuals-card-nav-label-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` | 该时间段的字体 | `12px` / `500` | 3.3.0 |
| `--annuals-card-nav-button-color` / `-background-color` | 导航栏的箭头、模式按钮和日历按钮 | `--secondary-text-color` / `--secondary-background-color` | 3.3.0 |
| `--annuals-card-nav-button-height` | 导航栏上每个按钮的高度和最小宽度 | `26px` | 3.3.0 |
| `--annuals-card-nav-button-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` | 日、周、月和年按钮上的字符 | `11px` / `500` | 3.3.0 |
| `--annuals-card-nav-active-color` / `-background-color` | 选中的模式，以及日期选择器获得焦点时的日历按钮 | `--text-primary-color` / `--primary-color` | 3.3.0 |
| `--annuals-card-add-button-color` / `--annuals-card-edit-button-color` / `--annuals-card-delete-button-color` | 标题旁的 **+** 以及行内的铅笔和垃圾桶（[在卡片上添加、编辑和删除](../card-navigation/#在卡片上添加编辑和删除)） | `--secondary-text-color` | 3.3.0 |
| `--annuals-card-add-button-hover-color` / `--annuals-card-edit-button-hover-color` / `--annuals-card-delete-button-hover-color` | 指针悬停或键盘焦点在其上时的同样三个按钮 | `--primary-color`，垃圾桶为 `--error-color` | 3.3.0 |
| `--annuals-card-add-button-size` / `--annuals-card-edit-button-size` / `--annuals-card-delete-button-size` | 这三个按钮的宽度和高度；图形随之变化 | **+** 为 `28px`，行内两个为 `26px`（紧凑或极简时为 `22px`，时间轴的列表中为 `18px`） | 3.3.0 |
| `--annuals-card-search-color` / `-background-color` / `-size` | [搜索框](../card-navigation/#搜索框) | `--primary-text-color` / `--secondary-background-color` / `12px` | 3.3.0 |

### 状态 - 两种布局共用

| 变量 | 影响 | 回退到 | 自版本 |
| --- | --- | --- | --- |
| `--annuals-status-accent-color` | 没有特殊状态的事件 | `--primary-text-color` | 3.0.0 · 已更名 |
| `--annuals-status-today-color` | 今天的事件 | `--error-color` | 3.0.0 · 已更名 |
| `--annuals-status-soon-color` | 处于“即将到来”阈值内的事件 | `--warning-color` | 3.0.0 · 已更名 |
| `--annuals-status-past-color` | 过去的事件 | `--secondary-text-color` | 3.1.0 |

### 行 - 列表布局

| 变量 | 影响 | 回退到 | 自版本 |
| --- | --- | --- | --- |
| `--annuals-row-icon-color` | 所有行图标统一的固定颜色 | 该行自身的状态颜色 | 3.1.0 |
| `--annuals-row-name-color` + 字体 | [名称列](../card-list/#行内各列) | 继承 / 常规 | 3.0.0 · 已更名 |
| `--annuals-row-last-name-color` + 字体 | 姓氏列 | 继承 / 常规 | 3.0.0 · 已更名 |
| `--annuals-row-full-name-color` + 字体 | 全名列 | 继承 / 常规 | 3.0.0 · 已更名 |
| `--annuals-row-type-color` + 字体 | 类型列 | 继承 / 常规 | 3.0.0 · 已更名 |
| `--annuals-row-info-name-color` / `--annuals-row-info-type-color` + 字体 | **名称 + 类型**中的两行 | 继承 / 常规 | 3.1.0 |
| `--annuals-row-full-name-type-name-color` / `--annuals-row-full-name-type-type-color` + 字体 | **全名 + 类型**中的两行 | 继承 / 常规 | 3.1.0 |
| `--annuals-row-badge-color` / `--annuals-row-badge-background-color` + 字体 | 周年数徽章，文字和药丸底 | 继承 / `rgba(128, 128, 128, 0.25)` | 3.0.0 · 已更名 |
| `--annuals-row-when-color` + 字体 | 倒计时列 | 继承 / 常规 | 3.0.0 · 已更名 |
| `--annuals-row-date-color` + 字体 | [日期列](../card-settings/#日期格式) | 继承 / 常规 | 3.0.0 · 已更名 |
| `--annuals-row-custom-text-color` + 字体 | [自定义文本列](../card-list/#行内各列) | 继承 / 常规 | 3.0.0 · 已更名 |
| `--annuals-row-date-block-weekday-color` / `-day-` / `-month-` + 字体 | [日期块](../card-list/#行内各列)的三行 | 次要 / 主要 / 次要文字颜色 | 3.1.0 |
| `--annuals-row-accent-bar-color` / `-width` | [强调色条](../card-list/#行内各列)列 | 该行自身的颜色 / `3px` | 3.1.0 |
| `--annuals-row-calendar-color` + 字体 | [外部日历事件](../card-settings/#外部日历)自身各字段的共同回退值 | `--secondary-text-color` | 3.0.0 · 已更名 |
| `--annuals-row-calendar-time-color` / `-location-` / `-description-` + 字体 | 这三个字段，各自单独设置 | `--annuals-row-calendar-color` | 3.1.0 |
| `--annuals-row-highlight-past-color` / `-today-` / `-soon-` | 按状态的行着色 | `--secondary-text-color` / 对应的状态颜色 | 3.0.0 · 已更名 |
| `--annuals-row-vip-badge-color` / `-background-color` | VIP 徽章——星形，以及其后的圆形底 | 白色 / `--error-color` | 3.1.0 / 3.0.0 |
| `--annuals-row-important-badge-color` / `-background-color` | Important 徽章——图形和圆形底 | 白色 / `--annuals-status-soon-color` | 3.1.0 / 3.0.0 |
| `--annuals-row-todo-badge-color` / `-background-color` | [待办事项](../card-settings/#待办事项)图钉——图形和圆形底 | `--error-color` / 透明 | 3.0.0 / 3.1.0 |
| `--annuals-row-day-separator-color` / `-width` / `-style` | [日期分隔线](../card-list/#日期周和月份分隔线)的线条 | `--primary-text-color` / `1px` / 点线 | 3.1.0 |
| `--annuals-row-week-separator-…` / `--annuals-row-month-separator-…` | 同样的三项，按各自的级别 | 虚线 / 实线 | 3.1.0 |
| `--annuals-row-day-separator-label-color` / `-background-color` + 字体 | 该线条的[标签](../card-list/#日期周和月份分隔线)及其底块 | `--primary-text-color` / 卡片背景 / `0.75em` | 3.1.0 |
| `--annuals-row-week-separator-label-…` / `--annuals-row-month-separator-label-…` | 同样的内容，按各自的级别 | 同上 | 3.1.0 |

另有三个变量由卡片写入每一行，而不是从主题读取，列在这里只是为了让 `card-mod` 规则可以读取它们：`--annuals-row-resolved-icon-color`、`--annuals-row-resolved-bar-color` 和 `--annuals-row-resolved-text-color` 保存该行经过[整条链](../card-design/#行颜色)之后实际得到的颜色。在主题中设置它们没有效果。

### 时间轴

| 变量 | 影响 | 回退到 | 自版本 |
| --- | --- | --- | --- |
| `--annuals-timeline-header-color` + 字体 | 标题行的句子 | 继承 / 常规 | 3.0.0 |
| `--annuals-timeline-tooltip-color` + 字体 | 圆点的提示框 | `--secondary-text-color` / 常规 | 3.0.0 |
| `--annuals-timeline-list-color` + 字体 | 可展开的详情列表 | 继承 / 常规 | 3.0.0 |
| `--annuals-timeline-button-color` + 字体 | 详情 / 更多按钮 | `--secondary-text-color` / 常规 | 3.0.0 |
| `--annuals-timeline-line-color` / `-width` / `-style` | 水平轴 | `--divider-color` / `4px` / 实线 | 3.0.0 |
| `--annuals-timeline-divider-color` / `-width` / `-style` | 过去与未来之间的竖直分隔线 | `--divider-color` / `4px` / 实线 | 3.0.0 |
| `--annuals-timeline-vip-badge-color` / `--annuals-timeline-important-badge-color` / `--annuals-timeline-todo-badge-color` | VIP 星形 / Important 图形 / [待办事项](../card-settings/#待办事项)图钉，用于圆点、标题行和详情列表 | `--error-color` / `--annuals-status-soon-color` / `--error-color` | 3.0.0 · 已更名 |

## 从 3.0.0 升级

所有变量都改用了新的命名方案，因此针对 3.0.0 编写的主题需要更新其中的 Annuals 名称。卡片自身的配置没有任何变化，也没有任何卡片的外观改变——变的只是主题或 `card-mod` 规则所针对的名称。你的情况如下：

| | |
| --- | --- |
| **83 个名称未变** | 所有 `--annuals-row-<field>-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing`，以及 `--annuals-card-title-color` 和四个时间轴的文字与线条变量。无需任何操作。 |
| **40 个名称已更改** | 列于下方。 |
| **125 个名称为新增** | 在[参考](#参考)中标记为 *3.1.0*。 |

> **其中两个不仅改了写法，还改了含义。** 在 3.0.0 中，`--annuals-vip-badge-color` 和 `--annuals-important-badge-color` 为徽章后面的**圆形底**着色，其上的符号始终为白色。在 3.1.0 中，这两部分是分开的，不含 `background` 的名称指的是**符号**。因此，这两个变量必须改为 `--annuals-row-vip-badge-background-color` 和 `--annuals-row-important-badge-background-color`——注意中间的 **background**。如果只是加上 `row` 范围，你会在不知不觉中为另一部分着色。待办事项徽章不受影响：它的 `-color` 一直指符号，现在仍然如此。

**全部 40 个更名**

**状态颜色增加 `status` 范围**

| 3.0.0 | 3.1.0 |
| --- | --- |
| `--annuals-accent-color` | `--annuals-status-accent-color` |
| `--annuals-soon-color` | `--annuals-status-soon-color` |
| `--annuals-today-color` | `--annuals-status-today-color` |

**卡片自身的标题和背景增加 `card` 范围**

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

**行字段增加 `row` 范围，其字体属性早已如此**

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

**时间轴的徽章把布局放在前面，与其他所有时间轴变量一样**

| 3.0.0 | 3.1.0 |
| --- | --- |
| `--annuals-important-badge-timeline-color` | `--annuals-timeline-important-badge-color` |
| `--annuals-todo-badge-timeline-color` | `--annuals-timeline-todo-badge-color` |
| `--annuals-vip-badge-timeline-color` | `--annuals-timeline-vip-badge-color` |

**徽章的两个部分现在按其着色的对象命名**

| 3.0.0 | 3.1.0 |
| --- | --- |
| `--annuals-important-badge-color` | `--annuals-row-important-badge-background-color` |
| `--annuals-todo-badge-color` | `--annuals-row-todo-badge-color` |
| `--annuals-vip-badge-color` | `--annuals-row-vip-badge-background-color` |
