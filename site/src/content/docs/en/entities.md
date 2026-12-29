---
title: "Entities"
description: "The sensor of every event, the calendars, and all their attributes."
---

Each event you add is its own config entry, titled `<Type>: <Name>` (e.g. "Birthday: Anna") so the integration page groups and searches by type. The single **"Annuals Settings" hub entry**, created during first-time setup, owns the shared per-type calendars (and any future cross-event entities). It has no event fields of its own beyond the tools listed under [Annuals Settings](../settings/); don't delete it manually unless you're removing the whole integration.

| Entity | Description |
|---|---|
| `sensor.annuals_<type>_<name>` | One per event. State is the number of days until its next occurrence (negative on a one-time event [kept after its date](../one-time/#keeping-an-event-after-its-date)); the display name is the translated, type-prefixed event name (e.g. "Birthday Anna"). The `<type>` in the entity_id keeps two events sharing a name (e.g. a birthday and a wedding anniversary) from colliding, and applies to every type including "Custom". |
| `calendar.annuals_<type>` | One per event *type* (eleven in all, with Holiday and Stock exchange), named in the plural (e.g. "Birthdays"), aggregating every event of that type across all your entries - open it from the built-in Calendar dashboard. |

Attributes on each event's sensor:

| Attribute | Description |
|---|---|
| `state` | Days until the next occurrence. |
| `type` | One of `birthday`, `anniversary`, `name_day`, `wedding_anniversary`, `memorial`, `pet_birthday`, `work_anniversary`, `custom`, `one_time`, `holiday`, `market` (see [Stock exchange days](../stock-exchange/)). |
| `type_label` | The type above, translated into Home Assistant's configured server language (e.g. "Birthday"/"Geburtstag") - handy for building sentences without hardcoding your own per-type labels. |
| `name` | The plain name as entered (e.g. "Anna"), without the type prefix baked into the entity's display name - handy for building sentences on a dashboard. |
| `last_name` | The **Last name** field as entered, or an empty string if not set. Always an empty string for `holiday` events. |
| `full_name` | `name` + `last_name` (e.g. "Anna Miller"), or just `name` if no last name was set. Always equal to `name` for `holiday` events. |
| `next_date` | Date (ISO format) of the next occurrence - for `one_time` events, its fixed, non-recurring date, handy for building a countdown display. |
| `previous_date` | `holiday` and `market` events only - date (ISO format) of the last occurrence before today, `null` before its first one. What the card's **Days in the past** window counts back from, since a holiday that moves was not on this year's day a year ago. |
| `occurrence_number` | Which occurrence the next date will be (e.g. `30` for a 30th birthday) - `null` when no year was entered. Always `null` for `holiday` and `one_time` events, since neither recurs in a way "occurrence number" applies to. |
| `reminder_message` | A ready-made, translated countdown phrase for `state`, e.g. "in 7 days", "Tomorrow", or "Today" - same language as `type_label`. |
| `day`, `month`, `year` | The event's date as entered (`year` is `null` when unknown - always set for `one_time` events, see [Adding an event](../events/)). Not applicable to `holiday` events - see `next_date` instead, since a public holiday's date shifts by year. On a `custom` event with a recurrence rule, `day` is the date it would fall back to rather than the one it is on - `next_date` is where it actually lands. |
| `weekday`, `nth` | `custom` events with a recurrence rule only (see [Dates that are a rule, not a day](../events/#dates-that-are-a-rule-not-a-day)) - `weekday` is `0` for Monday to `6` for Sunday, `nth` is `1` to `4` or `-1` for the last one in the month. Both absent on every event without a rule, so their mere presence means "this date is a rule". |
| `interval`, `interval_unit` | `custom` events with a repeat interval only (see [Dates that repeat every few months or years](../events/#dates-that-repeat-every-few-months-or-years)) - the number and `months` or `years`. `occurrence_number` then counts steps from the stored date. |
| `person`, `entity_picture` | Events given a **Person** only - the `person.*` entity id, and that person's picture as the sensor's own picture. |
| `time`, `end_time` | `one_time` events given a time only - `HH:MM`, see [A time of day](../one-time/#a-time-of-day). |
| `todo` | `true` if a still-open item on one of the to-do lists picked under [Annual Settings](../settings/#annual-settings-automatic-milestones) is currently matched to this event, `false` otherwise (and always `false` while no list is picked). |
| `vip` | `true` if the **VIP annual** flag is set on this event, `false` otherwise. |
| `deceased` | `true` on a birthday, name day, pet birthday or wedding anniversary flagged **Deceased**, `false` on everything else - see [Days of people who have died](../special-days/#days-of-people-who-have-died). Its `reminder_message` then reads *Would have been today*. |
| `important` | `true` if the upcoming occurrence number matches one of that type's milestones in [Annual Settings](../settings/#annual-settings-automatic-milestones), `false` otherwise (always `false` when no year was entered, since there's no occurrence number to check - always `false` for `one_time` events for the same reason). |
| `category`, `country`, `subdivision`, `holiday_key` | `holiday` and `market` events only - the imported holiday's category (see [Importing public holidays](../holidays/)), country code (a market code such as `XNYS` for a `market` event), subdivision code (empty if none was chosen), and its stable identity key (e.g. "New Year's Day") used to match its actual/observed counterpart. `null`/absent on every other type. |
| `observed` | `holiday` events only - `true` if this entity tracks the holiday's practically-observed (weekend-shifted) date rather than its literal one, see [Importing public holidays](../holidays/). `false`/absent on every other type. |
| `end_date`, `days_until_end`, `duration_days`, `in_progress`, `reminder_message_end` | Multi-day one-time events only (see [Events that span several days](../one-time/#events-that-span-several-days)) - the last day as an ISO date, the countdown to it, how many days the event covers, whether it's running right now, and the translated countdown phrase for the end. All absent on single-day events and on every other type. |
| `days_since` | One-time events [kept after their date](../one-time/#keeping-an-event-after-its-date) only, and only once they are over - the days since the event's last day. Absent everywhere else. |
| `break_part` | `holiday` events only - which part of a multi-day break this entity is: `start`, `end`, or `day` (see [School holidays](../holidays/#school-holidays-and-other-multi-day-breaks)). `null` on single-day holidays and on every other type, which is what lets a filter for it leave them alone. |

Attributes on each per-type calendar (standard Home Assistant calendar entity attributes, reflecting whichever event is current or comes up next for that type):

| Attribute | Description |
|---|---|
| `state` | `on` when today falls within one of this type's events (for the whole day, or for its own hours on a one-time event with a [time](../one-time/#a-time-of-day)), `off` otherwise. |
| `message` | The event summary shown in the calendar, e.g. "Anna - Birthday (26)" (just the name for Custom and One-time events, since restating the type or an always-`null` occurrence number would be redundant). |
| `all_day` | `true`, except on a one-time event with a time of day. |
| `start_time`, `end_time` | The event's date, formatted as `YYYY-MM-DD HH:MM:SS` (start at midnight, end the next midnight - or its own times on a one-time event with a time of day). |
| `location`, `description` | Always empty - not currently populated. |
