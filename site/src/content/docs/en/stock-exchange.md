---
title: "Stock exchange days"
description: "The days a stock exchange is closed or closes early."
---

A stock exchange does not close on a country's public holidays, it keeps its own calendar. The New York Stock Exchange trades on Columbus Day and Veterans Day but closes on Good Friday, and it closes early - at 1 p.m. - on the day after Thanksgiving and on Christmas Eve. Annuals imports those days as an event type of their own, **Stock exchange**: they are not holidays, so they get their own calendar (`calendar.annuals_market`), their own entry in the card's type filter and their own wording.

![Stock exchange days on the card: New York closed on Thanksgiving Day and closing at 1:00 PM on the day after and on Christmas Eve, Sydney closing early and London at 12:30 PM on Christmas Eve, and the European Central Bank closed over Christmas and on New Year's Day](../../../assets/docs/annuals-stock-exchange.png)

Pick **"Import events" → "Stock exchanges"** and choose one of the markets the `holidays` library has a calendar for - New York, Nasdaq, Chicago, Toronto, London, Frankfurt, Zurich, Tokyo, Hong Kong, Sydney and more, listed by name with their market code (`New York Stock Exchange (XNYS)`). Where the market has a choice, the next step asks which kinds of days to import and the language of their names. Only the kinds the market has days of this year are offered - Sydney still lists no-settlement days, but has had none since 2017, so it offers *Closed* and *Early close* only:

| Kind | Meaning |
|---|---|
| Closed | The market does not trade. |
| Early close | The market trades, but closes early - its data says when, e.g. `Christmas Eve (markets close at 1:00pm)`. |
| No settlement | The market trades, but nothing is settled that day (Buenos Aires). |

A market with only one kind of day and one language - the European Central Bank's TARGET calendar - skips that step. The last step is the same list as for holidays: every day with its next date and a checkbox for each.

Each day is named for what it is to the market - `New York Stock Exchange closed`, `New York Stock Exchange closes at 1:00 PM`, `Australian Securities Exchange closes early` where its data gives no time - in the language Home Assistant runs in when the market is imported. The holiday it falls on is its **reason**, and that is what the card shows where a type stands: *Thanksgiving Day*, *Christmas Eve*. So a row says what happens even when the card shows nothing but the name, and the market's day never reads like the holiday next to it. The market's code stands where a holiday has its country (`XNYS`). The sensors are `sensor.annuals_market_<code>_<reason>` - `name` is the status, `reason` the holiday, `category` is `public`, `half_day` or `restricted_settlement`, and `country` holds the market code - and the calendar lists a day as `New York Stock Exchange closed (Thanksgiving Day)`. **Remove events → Stock exchanges** removes them again, one market at a time or all at once.
