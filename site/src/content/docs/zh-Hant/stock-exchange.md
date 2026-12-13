---
title: "證券交易所日期"
description: "證券交易所休市或提早收市的日子。"
---

證券交易所並不是在國家的國定假日休市，而是有自己的行事曆。New York Stock Exchange 在哥倫布日和退伍軍人節照常交易，但在耶穌受難日休市；而在感恩節隔天和平安夜則會提早到下午 1 點收市。Annuals 將這些日子匯入為獨立的事件類型，也就是**證券交易所**：它們不是假日，因此有自己的行事曆（`calendar.annuals_market`）、卡片類型篩選中自己的項目，以及自己的用字。

![卡片上的證券交易所日期：紐約在感恩節休市，並在隔天和平安夜於下午 1:00 收市；雪梨在平安夜提早收市，倫敦在平安夜於下午 12:30 收市；歐洲中央銀行在聖誕節期間和元旦休市](../../../assets/docs/annuals-stock-exchange.png)

選擇 **「匯入事件」→「證券交易所」**，然後挑選 `holidays` 函式庫有行事曆的其中一個市場：紐約、Nasdaq、芝加哥、多倫多、倫敦、法蘭克福、蘇黎世、東京、香港、雪梨等，依名稱列出並附上市場代碼（`New York Stock Exchange (XNYS)`）。若該市場有選擇的餘地，下一步會詢問要匯入哪些種類的日子，以及名稱使用的語言。只會提供該市場今年確實有的種類：雪梨的資料仍列有不交割日，但自 2017 年起就沒有出現過，所以只提供*休市*和*提早收市*：

| 種類 | 意義 |
|---|---|
| 休市 | 市場不交易。 |
| 提早收市 | 市場有交易，但提早收市；資料會說明時間，例如 `Christmas Eve (markets close at 1:00pm)`。 |
| 不交割 | 市場有交易，但當天不進行交割（布宜諾斯艾利斯）。 |

只有一種日子和一種語言的市場（歐洲中央銀行的 TARGET 行事曆）會略過這個步驟。最後一步與假日的清單相同：每個日子都附有下一次的日期和勾選方塊。

每個日子都以它對市場的意義命名：`New York Stock Exchange closed`、`New York Stock Exchange closes at 1:00 PM`，若資料沒有提供時間則為 `Australian Securities Exchange closes early`，使用匯入市場當時 Home Assistant 的語言。當天的假日則是它的**原因**，卡片會在原本顯示類型的位置顯示它：*Thanksgiving Day*、*Christmas Eve*。因此即使卡片只顯示名稱，該列仍會說明發生什麼事，市場的日子也絕不會看起來像旁邊的假日。假日顯示國家的位置，這裡顯示市場代碼（`XNYS`）。感測器是 `sensor.annuals_market_<code>_<reason>`，其中 `name` 是狀態，`reason` 是假日，`category` 是 `public`、`half_day` 或 `restricted_settlement`，`country` 則是市場代碼；行事曆會把這一天列為 `New York Stock Exchange closed (Thanksgiving Day)`。**移除事件 → 證券交易所**可以再把它們移除，一次一個市場，或一次全部移除。
