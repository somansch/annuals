---
title: "交易所日期"
description: "证券交易所休市或提前收市的日子。"
---

证券交易所并不按国家的法定节假日休市，而是有自己的日历。纽约证券交易所在哥伦布日和退伍军人节照常交易，但在耶稣受难日休市；在感恩节次日和平安夜则提前收市——下午 1 点。Annuals 把这些日子作为一种独立的事件类型导入，即**证券交易所**：它们不是节假日，因此有自己的日历（`calendar.annuals_market`）、在卡片的类型筛选中有自己的条目，也有自己的文字。

![卡片上的交易所日期：纽约在感恩节休市，在次日和平安夜下午 1:00 收市；悉尼在平安夜提前收市，伦敦在平安夜中午 12:30 收市；欧洲中央银行在圣诞节期间和元旦休市](../../../assets/docs/annuals-stock-exchange.png)

选择**导入事件 → 证券交易所**，然后从 `holidays` 库有日历的市场中选择一个——纽约、纳斯达克、芝加哥、多伦多、伦敦、法兰克福、苏黎世、东京、香港、悉尼等，按名称列出并附有市场代码（`New York Stock Exchange (XNYS)`）。如果该市场有可选内容，下一步会询问要导入哪些种类的日期以及名称使用的语言。只提供该市场今年确实有日期的种类——悉尼仍列有不结算日，但自 2017 年以来一个都没有，因此只提供*休市*和*提前收市*：

| 种类 | 含义 |
|---|---|
| 休市 | 市场不交易。 |
| 提前收市 | 市场交易，但提前收市——其数据会说明时间，例如 `Christmas Eve (markets close at 1:00pm)`。 |
| 不结算 | 市场交易，但当天不进行结算（布宜诺斯艾利斯）。 |

只有一种日期和一种语言的市场——欧洲中央银行的 TARGET 日历——会跳过该步骤。最后一步与节假日的列表相同：每个日期都附有下一次的日期和一个复选框。

每个日期都以它对市场的意义命名——`New York Stock Exchange closed`、`New York Stock Exchange closes at 1:00 PM`，数据未给出时间时则为 `Australian Securities Exchange closes early`——使用导入该市场时 Home Assistant 运行的语言。当天所逢的节假日就是它的**原因**，卡片在通常显示类型的位置显示的正是它：*Thanksgiving Day*、*Christmas Eve*。因此，即使卡片只显示名称，一行也能说明会发生什么，而且市场的日期绝不会读起来像旁边的节假日。节假日显示国家的位置，这里显示市场代码（`XNYS`）。传感器为 `sensor.annuals_market_<code>_<reason>`——`name` 是状态，`reason` 是节假日，`category` 是 `public`、`half_day` 或 `restricted_settlement`，`country` 保存市场代码——日历则把一个日期列为 `New York Stock Exchange closed (Thanksgiving Day)`。**删除事件 → 证券交易所**可以再次删除它们，逐个市场删除或一次全部删除。
