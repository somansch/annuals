---
title: "实体"
description: "每个事件的传感器、各个日历，以及它们的所有属性。"
---

你添加的每个事件都是一个独立的配置条目，标题为 `<Type>: <Name>`（例如“生日: Anna”），因此集成页面会按类型分组和搜索。在初始设置时创建的唯一的 **“Annuals 设置”中心条目**拥有按类型共享的日历（以及今后任何跨事件的实体）。除了 [Annuals 设置](../settings/)中列出的工具外，它没有自己的事件字段；除非你要移除整个集成，否则不要手动删除它。

| 实体 | 说明 |
|---|---|
| `sensor.annuals_<type>_<name>` | 每个事件一个。状态是距离下一次发生的天数（[在日期过后保留](../one-time/#在日期过后保留事件)的单次事件为负数）；显示名称是翻译后、带类型的事件名称（例如“Anna的生日”）。entity_id 中的 `<type>` 可避免两个同名事件（例如一个生日和一个结婚纪念日）发生冲突，适用于包括“自定义”在内的每种类型。 |
| `calendar.annuals_<type>` | 每种事件*类型*一个（连同节假日和证券交易所共十一个），以该类型命名（例如“生日”），汇总你所有条目中该类型的每个事件——可从内置的日历仪表盘打开。 |

每个事件的传感器的属性：

| 属性 | 说明 |
|---|---|
| `state` | 距离下一次发生的天数。 |
| `type` | `birthday`、`anniversary`、`name_day`、`wedding_anniversary`、`memorial`、`pet_birthday`、`work_anniversary`、`custom`、`one_time`、`holiday`、`market`（参见[交易所日期](../stock-exchange/)）之一。 |
| `type_label` | 上述类型，翻译成 Home Assistant 所配置的服务器语言（例如“Birthday”/“生日”）——便于组成句子，而无需自己为每种类型写死标签。 |
| `name` | 输入时的纯名称（例如“Anna”），不含实体显示名称中附带的类型——便于在仪表盘上组成句子。 |
| `last_name` | 输入的**姓氏**字段，未填写则为空字符串。`holiday` 事件始终为空字符串。 |
| `full_name` | `name` + `last_name`（例如“Anna Miller”），未填写姓氏则只有 `name`。`holiday` 事件始终等于 `name`。 |
| `next_date` | 下一次发生的日期（ISO 格式）——对于 `one_time` 事件，是其固定、不重复的日期，便于制作倒计时显示。 |
| `previous_date` | 仅限 `holiday` 和 `market` 事件——今天之前最近一次发生的日期（ISO 格式），第一次发生之前为 `null`。卡片的**过去天数**范围就是从它往回计算的，因为日期会移动的节假日，一年前并不在今年的这一天。 |
| `occurrence_number` | 下一个日期将是第几次（例如第 30 个生日为 `30`）——未输入年份时为 `null`。`holiday` 和 `one_time` 事件始终为 `null`，因为两者的重复方式都不适用“周年数”。 |
| `reminder_message` | 针对 `state` 现成的、已翻译的倒计时短语，例如“7 天后”“明天”或“今天”——语言与 `type_label` 相同。 |
| `day`、`month`、`year` | 输入的事件日期（`year` 未知时为 `null`——`one_time` 事件则始终有值，参见[添加事件](../events/)）。不适用于 `holiday` 事件——请改看 `next_date`，因为法定节假日的日期随年份变化。对于带重复规则的 `custom` 事件，`day` 是它会退回的日期，而不是它所在的日期——实际落在哪天由 `next_date` 给出。 |
| `weekday`、`nth` | 仅限带重复规则的 `custom` 事件（参见[是规则而不是某一天的日期](../events/#是规则而不是某一天的日期)）——`weekday` 为 `0`（星期一）到 `6`（星期日），`nth` 为 `1` 到 `4`，或用 `-1` 表示当月的最后一个。没有规则的事件两者都没有，因此它们的存在本身就表示“这个日期是一条规则”。 |
| `interval`、`interval_unit` | 仅限带重复间隔的 `custom` 事件（参见[每隔几个月或几年重复的日期](../events/#每隔几个月或几年重复的日期)）——数字，以及 `months` 或 `years`。此时 `occurrence_number` 从存储的日期起计算步数。 |
| `person`、`entity_picture` | 仅限设置了**人员**的事件——`person.*` 实体 ID，以及作为传感器自身图片的该人员照片。 |
| `time`、`end_time` | 仅限设置了时间的 `one_time` 事件——`HH:MM`，参见[一天中的时间](../one-time/#一天中的时间)。 |
| `todo` | 如果在 [Annual 设置](../settings/#annual-设置自动里程碑)中所选的某个待办事项清单上，有未完成事项当前与此事件匹配，则为 `true`，否则为 `false`（未选择任何清单时始终为 `false`）。 |
| `vip` | 如果此事件设置了 **VIP Annual** 标记则为 `true`，否则为 `false`。 |
| `deceased` | 标记为**已去世**的生日、命名日、宠物生日或结婚纪念日为 `true`，其他一律为 `false`——参见[已故者的日子](../special-days/#已故者的日子)。此时其 `reminder_message` 写作*本应是今天*。 |
| `important` | 如果即将到来的周年数与 [Annual 设置](../settings/#annual-设置自动里程碑)中该类型的某个里程碑相符则为 `true`，否则为 `false`（未输入年份时始终为 `false`，因为没有周年数可检查——`one_time` 事件出于同样的原因始终为 `false`）。 |
| `category`、`country`、`subdivision`、`holiday_key` | 仅限 `holiday` 和 `market` 事件——导入的节假日的类别（参见[导入法定节假日](../holidays/)）、国家代码（`market` 事件则为 `XNYS` 这样的市场代码）、细分地区代码（未选择则为空），以及其稳定的标识键（例如“New Year's Day”），用于匹配对应的实际/顺延日期。其他所有类型为 `null`/不存在。 |
| `observed` | 仅限 `holiday` 事件——如果此实体跟踪的是该节假日实际放假的（因周末而移动的）日期，而不是其字面日期，则为 `true`，参见[导入法定节假日](../holidays/)。其他所有类型为 `false`/不存在。 |
| `end_date`、`days_until_end`、`duration_days`、`in_progress`、`reminder_message_end` | 仅限多日单次事件（参见[跨越多天的事件](../one-time/#跨越多天的事件)）——以 ISO 日期表示的最后一天、到那天的倒计时、事件涵盖的天数、当前是否正在进行，以及结束的倒计时短语译文。单日事件和其他所有类型都没有这些属性。 |
| `days_since` | 仅限[在日期过后保留](../one-time/#在日期过后保留事件)的单次事件，并且只在其结束之后——自事件最后一天以来的天数。其他情况下都不存在。 |
| `break_part` | 仅限 `holiday` 事件——此实体是多日假期的哪一部分：`start`、`end` 或 `day`（参见[学校假期](../holidays/#学校假期和其他多日假期)）。单日节假日和其他所有类型为 `null`，正因如此，针对它的筛选不会影响它们。 |

每个按类型划分的日历的属性（Home Assistant 标准的日历实体属性，反映该类型当前正在进行或下一个到来的事件）：

| 属性 | 说明 |
|---|---|
| `state` | 今天处于该类型的某个事件之内时为 `on`（持续一整天；对于设有[时间](../one-time/#一天中的时间)的单次事件，则为其自身的时段），否则为 `off`。 |
| `message` | 日历中显示的事件摘要，例如“Anna - 生日 (26)”（自定义和单次事件只有名称，因为重复写出类型或始终为 `null` 的周年数是多余的）。 |
| `all_day` | 为 `true`，设有具体时间的单次事件除外。 |
| `start_time`、`end_time` | 事件的日期，格式为 `YYYY-MM-DD HH:MM:SS`（从午夜开始，到下一个午夜结束——对于设有具体时间的单次事件，则为其自身的时间）。 |
| `location`、`description` | 始终为空——目前不填充。 |
