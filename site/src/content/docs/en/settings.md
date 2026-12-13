---
title: "Annuals Settings"
description: "Milestones, to-do lists, import, export and removal, in one place."
---

A handful of cross-event tools - milestone thresholds, to-do list matching, bulk import/export, holiday name translations, and bulk removal - live in one place, separate from any single event: the **"Annuals Settings" hub entry**, created during [first-time setup](../setup/). Find it under **Settings → Devices & Services → Annuals** and click **Configure**:

![Annuals Settings hub menu](../../../assets/docs/annuals-settings-summary.png)

## Annual Settings (automatic milestones)

Beyond the manual **VIP annual** flag ([Adding an event](../events/)), Annuals can automatically mark an event as **Important** based on its upcoming occurrence number - e.g. an 18th, 30th, or 50th birthday, or a 25th wedding anniversary. This is computed per event type from a list of milestone occurrence numbers, editable under **Annuals Settings → Configure → Annual Settings**.

Each event type gets its own comma-separated list of occurrence numbers (e.g. `18,21,30,40,50,60,65,70,75,80,85,90,95,100` for birthdays) that come pre-filled with sensible cultural defaults - round numbers plus the traditional "special" birthdays, 5-year steps for work anniversaries, and so on. Edit a field to change its milestones, or clear it entirely to disable "Important" detection for that type. Name day and Custom events have no cultural convention, so they default to empty (never automatically "Important") unless you set your own list.

Both `vip` and `important` are exposed as sensor attributes (see [Created entities](../entities/)) and both feed into the [custom dashboard card](../card/)'s filters and badges - VIP is a manual, permanent flag on one event; Important is automatic and only true in the specific year a milestone is reached.

The same form ends with a **To-do lists** field, which picks the `todo.*` lists whose still-open items should mark an event. Every event sensor then carries a `todo` attribute (see [Created entities](../entities/)) - `true` while at least one open item is matched to it, `false` otherwise - so a template, automation, or any other card can react to "this event still has something to do" without going through the Annuals card. An item is matched the same way the [dashboard card](../card-settings/#to-dos) matches it: by its due date first, then by whether its own text names the event (full name, name, type, occurrence number), with an item that fits two events equally well left unmatched. The attribute updates whenever one of the picked lists changes, and again after midnight when each event's next date rolls over; leave the field empty to switch it off, and `todo` is simply `false` everywhere.

This field is deliberately separate from the dashboard card's own **To-dos** option: this one is server-side and shared by everything that reads the sensor, while the card's is per-card and also hands it the items themselves, which it needs to offer ticking them off. They're usually set to the same lists, but neither requires the other.

## Import events

![Import events source picker](../../../assets/docs/annuals-settings-import.png)

Pick a source to import from - useful for bringing in a whole contact list, calendar, or country's holidays at once instead of adding events one by one:

- **[CSV](../import-csv/)** - a plain spreadsheet file, one row per event.
- **[ICS calendar](../import-calendar/#ics-calendar)** - an exported "Birthdays" calendar.
- **[vCard](../import-calendar/#vcard-vcf-file)** - an exported contact card, either birthdays or every other date on the contact (anniversaries, ...).
- **[Holidays](../holidays/)** - a whole country's (and optionally state/province's) public holidays.
- **[Stock exchanges](../stock-exchange/)** - the days a stock exchange is closed, and the days it closes early.

## Export events to CSV

Generates a CSV of every event you added or imported from a CSV, ICS or vCard file, ready to re-import unchanged or keep as a backup - see [Exporting events](../export/).

## Remove events

Removes only the events a particular source actually created - **ICS-imported**, **vCard-imported**, **Holidays**, or **Stock exchanges** - without touching manually added events, CSV-imported events, or events from any other source. Each import's own page explains its own removal option in context. Holidays can be removed by country/region in batches, several at once, or all of them at one go.

## Delete all Annuals data

Permanently removes every event entry, the shared calendars, and the hub itself - the entire integration and everything it created. Requires confirming a warning screen before anything is deleted; this cannot be undone.
