---
title: "What the card shows"
description: "Date format, countdown, holidays from several places, to-dos and external calendars."
---

## Date format

**Date format** (Settings → General) decides how the [Date column](../card-list/#row-columns) writes an event's date. Eight options, each listed in the dropdown as an actual date rather than a name, so you pick by looking at the result:

| Option | en-US | de |
|---|---|---|
| Short (default) | Aug 11 | 11. Aug. |
| Short, year when needed | Aug 11 / Aug 11, 2027 | 11. Aug. / 11. Aug. 2027 |
| Short with weekday | Wed, Aug 11 | Mi., 11. Aug. |
| Numeric | 8/11 | 11.8. |
| Numeric with year | 8/11/2027 | 11.8.2027 |
| Long | August 11, 2027 | 11. August 2027 |
| Weekday only | Wednesday | Mittwoch |
| Full | Wed, Aug 11, 2027 | Mi., 11. Aug. 2027 |

Day/month order, separators and month spelling come from the browser's own locale data, so every one of the 18 languages gets its own conventions without you configuring anything. The second option adds the year only for dates outside the current year - handy on a card of yearly-recurring events, where the year is noise right up until the one entry it isn't (a [one-time event](../one-time/#on-home-assistants-own-cards) two years out, or an event that just crossed the new year).

The same setting drives the `{date}` placeholder in [Custom text columns](../card-list/#row-columns) and the [Timeline layout](../card-timeline/)'s **Show date**, so one card reads consistently. The full date revealed by tapping a countdown is deliberately left out of it: its job is to spell the day out unambiguously, whatever the columns are set to.

**Say "Today"** (right below) controls whether the Date column writes "Today" instead of the date on an event's own day. On by default; turn it off for a card meant to read as a plain date list.

## Countdown in weeks and months

**Countdown** (Settings → General) decides how a distance in days is written. **Weeks, months and years**, the default, keeps the days for anything closer than two weeks - *today*, *tomorrow*, *in 9 days* - and from there on rounds to the unit that reads naturally: *in 2 weeks* at 14 days, *in 8 weeks* at 55, *in 2 months* at 60, *in 2 years* at 730. **Days** is *in 47 days* and *120 days ago* throughout, which is what every card said before this setting existed. The wording is the browser's own for the card's language, so *za 3 tygodnie* counts weeks the way Polish does without the card having to know how. It applies wherever the card counts: the Countdown column, the `{when}` placeholder and the [Timeline](../card-timeline/)'s sentence.

## Holidays from several places

Once a card carries holidays from more than one country or region, three settings on the Settings → Events tab decide how that reads.

**Merge holidays shared by several countries** collapses one holiday observed in several places into a single row, listing the places after the name. **Region format** writes a region as `US (California)` rather than `US (CA)`; the country stays a code either way.

![Holidays from five US states in one card, with shared holidays merged into a single row](../../../assets/docs/annuals-card-holiday-joined-2.png)

Nationwide holidays show the bare country (`US`), because that is where they apply; a merged row lists each place it came from (`US (Hawaii) · US (Illinois)`).

**Countries and regions** limits the card to some of what you imported. All of them selected means no filter, so a country imported later shows up without revisiting the setting. Note that nationwide holidays carry no region, so selecting only `US (California)` shows California's own holidays without the federal ones - add `US` to bring those back.

### When merging doesn't happen

Merging matches on the **name**, so two places that call the same day different things stay separate - `Day After Thanksgiving` and `Friday After Thanksgiving` in the screenshot above are the same Friday. That is what [Name and translations](../holidays/#holiday-names-in-your-language) is for: rename one to match the other and the next render merges them.

Across countries this is the normal case rather than the exception, because the `holidays` library carries each country's names in that country's own languages - and there is no reason for a Spanish or French calendar to also be translated into German. Import August 15 from Bavaria, Saarland, Spain, France and Italy and you get `Mariä Himmelfahrt`, `Asunción de la Virgen`, `Assomption` and `Ferragosto`: one holiday, five entries, four different names, so only the two German ones merge.

Give the three non-German ones the German name once, and the whole set collapses into one row:

![One holiday observed in five places across four countries, merged into a single row](../../../assets/docs/annuals-card-holiday-joined.png)

The same trick handles a country whose language the library doesn't cover at all: whatever it imported under, you can give it a name in each of the 18 languages and the card will use the one matching its own Language setting.

## To-dos

Settings → Events → **To-dos** points the card at one or more of your existing `todo.*` lists. Every event that still has an open item on one of them gets a small pin badge on its icon - a reminder that there's something left to do about it, right where you're already looking:

![To-do pin badges in the List and Timeline layouts](../../../assets/docs/annuals-card-todo-tasks.png)

Nothing has to be linked up by hand. The card works out which item belongs to which event itself:

- **Due date first**, always. An item with no due date, or one due on a different day than the event, is never matched - no matter what its text says.
- **Then the item's own text**, scoring the event's **full name**, **name**, **type**, and **occurrence number** in that order. So "Buy Anna Miller a gift" beats a plain "Buy a gift" that only happens to share the date.
- **A tie is left alone.** If an item fits two events on that day equally well, it's matched to neither rather than guessed at - the badge only ever appears where the card is actually sure.

This pairs naturally with the bundled [reminder blueprint](../blueprint/)'s optional to-do tracking, which already writes the event's date and name into each item - but hand-written items work exactly as well, as long as the due date is right.

**Complete from card** (on by default, same section): clicking a badged event's icon asks for confirmation and then marks all of that event's open items as completed. Works on the row icon in the List layout, and on the header icon and the expanded Details list in the [Timeline layout](../card-timeline/). Turn it off to leave the badge as a pure indicator. The badge on a Timeline axis dot is display-only either way, since clicking a dot already opens its tooltip.

![Clicking a badged event's icon to complete its to-do item from the card](/annuals/docs/annuals-card-todo-tasks.gif)

**Open to-dos only** (Layout → General → **Show / Hide**) turns the same matching into a filter: only events that still have an open item are shown. It narrows the neighboring **VIP only** / **Important only** toggles rather than joining them - those two combine with each other as "either", and this one then applies on top, so all three on means "the VIP or Important events that still have something to do". Like the other two, it only narrows Annuals' own events: an embedded [external calendar](#external-calendars) event can never carry a to-do the card can see, so it stays in the list rather than being filtered out by a test it could never pass.

The badge's icon and colors live with the other badges under Layout → Highlight: a **To-do tasks** on/off toggle, the MDI icon to use (`mdi:pin` by default), and separate List/Timeline colors (the theme's red by default) - exactly the same set of controls VIP and Important have.

## External calendars

Settings → Events → **External calendars** lets you embed one or more of your existing Home Assistant `calendar.*` entities (Google, CalDAV, a Local Calendar helper, another integration's calendar, ...) alongside Annuals' own events, in the same card. Unlike an Annuals event, an external calendar event lands on its own real date - not a yearly-recurring "next occurrence" - and, within a day it shares with other events, sorts by its own time of day (all-day events first, then timed events earliest-first); an Annuals event sorts as if it were all-day, unless it is a [one-time event with a time](../one-time/#a-time-of-day).

Pick any number of calendars from the entity picker; each one's events within the card's configured day window (`days_ahead`/`days_past`/`soon_days`, same as everything else) are pulled in automatically - no import step, no separate entry, and no effect on Annuals' own `types`/`categories`/VIP/Important filters, which simply don't apply to a calendar event.

An entry that covers several days - a holiday in a shared family calendar, a conference, a school break - follows **Multi-day events** (Settings → Events), the same setting a [one-time event with an end date](../one-time/#events-that-span-several-days) does: its first day, its last day, both, or one row per day. Each row says which part it is, *Ski trip (start)* / *(end)* / *(day 3)*, in the card's own language. An all-day entry is read the way Home Assistant reports it, whose end is the morning after - so a Monday-to-Friday entry is five days, not six - and a timed one that runs past midnight counts the days it actually touches, keeping its start time on the first row and its end time on the last. An ordinary appointment, beginning and ending on one day, is untouched.

To show a calendar event's own time range, location, or description:

- **List layout**: add a **Time**, **Location**, and/or **Description** column ([Row columns](../card-list/#row-columns)), or use the same three toggles inline on the Type field itself (the **External calendars only** group under [Row columns](../card-list/#row-columns)) - either way, they render empty for an event that has none of them.
- **Timeline layout**: turn on **Show time** / **Show location** / **Show description** (Layout → Timeline → Options) - each appends into the same trailing parenthetical **Show date** already uses, e.g. "...is in 3 days (03:00 PM–04:00 PM · Home · Weekly sync)". All four are independent toggles; any combination (or none) can be on at once.

A calendar event's icon comes from the source calendar's own icon. Its dot/text color follows that specific calendar's own **Calendar color** - each embedded calendar keeps its own color rather than sharing one. Its "type" text - wherever a row or Timeline sentence would otherwise show one - is the source calendar's own name by default, e.g. "Team meeting - Family", the same way an Annuals event shows "Anna - Birthday" (turn this off with the **Calendar name** toggle once Time/Location/Description already say enough).

Time, Location and Description each get their own row under **External calendar fields** in the Design tab, whether the field sits in a column of its own or inline on a Type column, so a long description can be sized down without shrinking the time above it. All three default to the theme's secondary text color. Setting them apart from the Annuals fields around them is usually enough to tell an embedded calendar entry from an Annuals event at a glance, without adding a column that says so. The group appears only once a calendar is actually embedded.

## What is over

**Hide what is over** (Settings → Time period) takes an event of today off the card once its end time has passed. An appointment from 2 to 3 is gone at 3, and one with a start but no end the moment it begins. The row leaves on its own: the card sets a timer for that minute rather than waiting for something else to redraw it, so a dashboard left open keeps up.

Only events with a time of day are affected - an [external calendar's](#external-calendars) appointments, and an Annuals event that was given a **Time**. An all-day event stays until the day is over, as it always did, and so does everything on another day. While a period is on screen through [Calendar navigation](../card-navigation/#calendar-navigation) the whole period is shown either way, past days and all.

On from the start. Off, today's events stay until midnight.
