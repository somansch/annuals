---
title: "导入 CSV 文件"
description: "文件的各列、再次导入，以及按计划导入。"
---

在**设置 → 设备与服务 → Annuals** 下找到 **“Annuals 设置”中心条目**，点击**配置**，然后选择**导入事件 → CSV**。导入适合一次带入整份联系人清单，而不必逐个添加事件。

文件需要一个包含以下各列的标题行：

| 列 | 必填 | 说明 |
|---|---|---|
| `name` | 是 | 这是谁的事件。 |
| `type` | 是 | 内部英文键之一，不区分大小写：`birthday`、`anniversary`、`name_day`、`wedding_anniversary`、`memorial`、`pet_birthday`、`work_anniversary`、`custom`、`one_time`。始终使用英文，与你的语言设置无关——这里不接受翻译后的标签。 |
| `day`、`month` | 是 | 重复的日期。 |
| `year` | 否，但 `one_time` 必填 | 未知时留空——`one_time` 行不允许留空，参见[添加事件](../events/)。 |
| `icon` | 否 | MDI 图标名称（例如 `mdi:cake-variant`），用于替换该类型的默认图标。 |
| `vip` | 否 | 接受 `1`/`true`/`yes`/`y`/`x`（不区分大小写），将事件标记为 VIP。否则留空或省略该列。 |
| `deceased` | 否 | 取值与 `vip` 相同，用于 `birthday`、`name_day`、`pet_birthday` 和 `wedding_anniversary`：已故者的日子——参见[已故者的日子](../special-days/#已故者的日子)。对其他所有类型都会忽略。 |
| `last_name` | 否 | 与 `name` 分开保存——参见[添加事件](../events/)。 |
| `end_date` | 否 | 仅限 `one_time` 行——晚于该行自身日期的 ISO `YYYY-MM-DD` 日期，使其成为多日事件（参见[跨越多天的事件](../one-time/#跨越多天的事件)）。 |
| `nth`、`weekday` | 否 | 仅限 `custom` 行，且必须两者一起使用——即[是规则而不是某一天的日期](../events/#是规则而不是某一天的日期)中所述的重复规则。`nth` 为 `1` 到 `4`，或用 `-1` 表示当月的最后一个；`weekday` 为 `0`（星期一）到 `6`（星期日）。该行自身的 `month` 是规则适用的月份，此时不读取其 `day`。 |
| `person` | 否 | 仅限七种年度类型——一个 `person.*` 实体 ID，其照片代表该事件，参见[添加事件](../events/)。 |
| `interval`、`interval_unit` | 否 | 仅限 `custom` 行，必须两者一起使用，并且必须有 `year`——即[每隔几个月或几年重复的日期](../events/#每隔几个月或几年重复的日期)中所述的重复间隔。`interval` 是整数，`interval_unit` 是 `months` 或 `years`。 |
| `time`、`end_time` | 否 | 仅限 `one_time` 行——`HH:MM`，参见[一天中的时间](../one-time/#一天中的时间)。`end_time` 需要有 `time`，单日行的结束时间必须晚于开始时间。 |
| `keep_after`、`keep_days` | 否 | 仅限 `one_time` 行——`keep_after` 取值与 `vip` 相同，使事件在结束后保留；`keep_days` 是此后保留的天数（留空：直到你删除它），参见[在日期过后保留事件](../one-time/#在日期过后保留事件)。 |

即使某个值为空，也要保留每一列——缺少末尾逗号的行会使后面的值向左移位。单元格过多的行会在忽略多出部分后读取。单元格可以用逗号、分号或制表符分隔——以标题行所用的为准——因此由使用分号的电子表格保存的文件可以直接导入。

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

以后重新导入同一个 CSV——例如一个集中维护、按计划同步的文件——不会创建重复的事件。每一行都按类型 + 日/月 + 名称与现有条目匹配（不看 year 或 last_name，因此更正错误的出生年份或补填之前缺少的姓氏仍会匹配到同一个人）；匹配成功会就地更新该事件的数据，而不是添加第二个。唯一的例外是姓氏与匹配条目已有的姓氏不同的行：Anna Miller 和 Anna Smith 都出生于 5 月 3 日，是两个人，仍为两个事件。这只适用于从 CSV 导入的事件——以后的导入绝不会改动或匹配手动添加的事件。

对于按计划或自动化的导入（而不是每次都在界面中点击完成），请在自动化、脚本或“设置 → 工具 → 动作”中调用 **`annuals.import_csv`** 动作。列相同，基于文件的去重行为也与手动导入相同。可以以内联文本或 HA 主机上的路径提供 CSV：

**从文件路径导入**

```yaml
action: annuals.import_csv
data:
  file_path: /config/annuals/contacts.csv
```

**从内联内容导入**

```yaml
action: annuals.import_csv
data:
  content: |
    name,type,day,month,year,icon,vip,last_name
    Anna,birthday,12,4,1988,,,Miller
```

`file_path` 必须位于 `configuration.yaml` 中 `homeassistant: allowlist_external_dirs` 所列的目录内。将其与**时间触发器**结合使用，即可按计划保持集中维护的 CSV 同步，无需手动重新上传。
