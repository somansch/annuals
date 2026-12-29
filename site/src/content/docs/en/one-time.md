---
title: "One-time events"
description: "A countdown to a single date: over several days, with a time of day, and on Home Assistant's own cards."
---

A one-time event is a single date that does not come back: a booked trip, an appointment, a delivery. It needs a year, has no occurrence number, and is deleted the midnight after it is over - unless you [keep it](#keeping-an-event-after-its-date).

## Events that span several days

A one-time event can have an **End date** - that's what turns a single date into a holiday trip, a conference or a hospital stay. Leave it empty and nothing changes; fill it in and the event runs from its start date to that day inclusive. The screenshot under [School holidays and other multi-day breaks](../holidays/#school-holidays-and-other-multi-day-breaks) shows one: a trip listed as its start and its end, next to a plain single-day one-time event that keeps no suffix at all.

What changes once it has one:

- The countdown still counts down to the **start**, and then **stays at 0** for the whole time the event runs rather than going negative. `in_progress` tells the two apart.
- Extra attributes come along: `end_date`, `days_until_end`, `duration_days`, `in_progress` and `reminder_message_end` (the translated countdown phrase for the *end*, e.g. "in 3 days"). They're absent on single-day events, so anything reading them can use their presence as "this one spans several days".
- The event is **removed after its last day**, not after its first - a two-week holiday stays on the dashboard for the whole two weeks.
- On the **calendar entity** it's one all-day event covering the whole range, instead of a single day at the start.
- The **[dashboard card](../card/)** can list it as its first day, its last day, both, or one row per day - Events → *Multi-day events*. The same setting governs a multi-day entry from an [embedded calendar](../card-settings/#external-calendars), so the setting is shown whenever either source can produce one. Each row says which part it is - `Vacation (start)`, `(end)`, `(day 3)`, in the language the card is read in - so it can't be mistaken for an ordinary single-day row. Every row counts from the day it is about, so each one is subject to the card's own past-event settings: on day five of a fortnight the per-day list starts at day five, and the *first day* row is gone unless the card shows past events. A card set to *Only the first day* therefore stops listing a trip once it has begun - *First and last day* keeps it through its end row, *Every day* through the day it is on.
- The **[reminder blueprint](../blueprint/)** can count down to the start, to the end, or both, each using the same "days before" thresholds - Multi-day events → *Remind about*. With to-do tracking on, departure and return become two separate items rather than one that either can tick off.

The **end_date** column also rides along in the [event CSV](../export/), as an ISO `YYYY-MM-DD` date. A CSV written before this existed imports unchanged.

## A time of day

A one-time event can be given a **Time** - the concert at 20:00, the flight at 06:15 - and optionally an **End time**. The countdown does not change: the sensor still counts days, and `in 5 days` is still `in 5 days`. What changes is where the event has a time to show:

- The **calendar entity** lists it as a timed entry rather than an all-day one, from the time to the end time - or an hour long, where no end was given, which is what every calendar app assumes for an appointment. On a [multi-day event](#events-that-span-several-days) the time is on its first day and the end time on its last; without an end time it runs to the end of that last day.
- The **[dashboard card](../card/)** shows it the way it shows an [embedded calendar](../card-settings/#external-calendars)'s time: *20:00–22:30* in the Type cell once **Time** is on under [Row columns](../card-list/#row-columns), and in the `{time}` placeholder. Timed events sort by their time within a day, after the all-day ones.
- The sensor carries `time` and `end_time` as attributes, and the [CSV](../import-csv/) as two columns of the same name.

An end time needs a start time, and on a single-day event has to be after it; on a multi-day one it sits on the last day, so any time of that day is fine.

## Keeping an event after its date

Switch on **Keep after the date** and the event is not deleted when it is over. It then counts the other way: the days since. That is what a "days since" card needs - the day you moved in, the day you quit smoking.

![The two fields on a one-time event's form: the Keep after the date switch and Days to keep](../../../assets/docs/one-time-keep-event.png)

- **Days to keep** says how long it stays: the event is deleted that many days after it is over. Left empty, it stays until you delete it yourself. The number is only used while the switch is on.
- The sensor counts on past zero: `-1` the day after, `-2` the day after that. The same number without the minus is the `days_since` attribute, which is only there once the event is over. `reminder_message` reads "Yesterday" and "12 days ago".
- A [multi-day event](#events-that-span-several-days) counts from its **last** day, and the days to keep count from there too.
- The **[dashboard card](../card/)** lists it as a past event - *12 days ago* - for as long as it is kept, whatever the card's own *Days in the past* says. A multi-day event is then one row, on its last day.
- The **calendar entity** keeps it on its date, like any past entry.
- The **[reminder blueprint](../blueprint/)** does not remind about it: its "days before" never match a negative count.
- The [CSV](../import-csv/) carries both as the columns `keep_after` and `keep_days`.

![The card listing four kept one-time events as past rows, from yesterday to 3 years ago, above the events still to come](../../../assets/docs/one-time-keep-event-card.png)

The event can lie in the past when you create it. A Markdown card that counts up from it:

```yaml
type: markdown
content: >
  {% set event = 'sensor.annuals_one_time_moved_in' %}

  ## {{ state_attr(event, 'full_name') }}

  {% set days = state_attr(event, 'days_since') %}
  {% if days is none %}
  Not yet - {{ states(event) }} days to go
  {% else %}
  **{{ days }} days** since {{ state_attr(event, 'next_date') }}
  {% endif %}
```

## On Home Assistant's own cards

![A badge, a Tile card, and a Markdown card all showing the same one-time event countdown](../../../assets/docs/one-time-examples.png)

A one-time event's sensor (`state` = days left, plus `full_name` and `next_date` attributes) works with Home Assistant's own built-in cards - no custom card needed. Three ways to show it, from smallest to most flexible:

- **Badge/chip** (top of a view or a Heading card) - **Settings** (pencil icon) → **Add badge** → pick the event's sensor. Shows its icon, name, and "X days" as a small pill.
- **Tile card** - add a card, pick the sensor; the suggested Tile card shows the same thing as a small stand-alone card.
- **Markdown card** - for a full sentence that adapts as the countdown reaches zero (e.g. "Still 3 days to go" → "Starts tomorrow!" → "Today's the day! 🎉"):

```yaml
type: markdown
content: >
  ## 🌴 {{ state_attr('sensor.annuals_one_time_vacation', 'full_name') }}

  {% set days = states('sensor.annuals_one_time_vacation') | int(0) %}
  {% if days == 0 %}
  **Today's the day!** 🎉
  {% elif days == 1 %}
  Starts **tomorrow**!
  {% else %}
  Still **{{ days }} days** to go
  {% endif %}

  📅 {{ state_attr('sensor.annuals_one_time_vacation', 'next_date') }}
```

Swap `sensor.annuals_one_time_vacation` for your own one-time event's entity ID to reuse any of these as-is.
