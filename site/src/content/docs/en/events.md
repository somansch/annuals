---
title: "Adding an event"
description: "The kinds of events, their fields, and dates that follow a rule or an interval."
---

**Settings → Devices & Services**, click the **"Annuals"** integration tile to open the list of existing entries, then **Add entry** - once per event. (You only go through **Add Integration** once, during the [setup](../setup/); every event after that is added from within the "Annuals" tile.)

The first screen asks **what kind of event this is**, because the answer decides what the form after it needs to ask:

| | Kind | Covers |
|---|---|---|
| 🎂 | **A yearly date for someone** | Birthday, Anniversary, Name day, Wedding anniversary, Memorial, Pet birthday, Work anniversary |
| ⏳ | **A one-time event** | One-time event - a single date, deleted automatically once it is over unless you keep it |
| 🗓️ | **A custom event** | Custom - your own yearly date, on a day or on a [rule](#dates-that-are-a-rule-not-a-day) |

Each kind then gets a form carrying only its own fields, instead of one form carrying every field with labels explaining which types they do not apply to. Editing an event later skips this screen: the event has already chosen its kind, so **Configure** opens its form directly.

![The first screen when adding an event, offering a yearly date for someone, a one-time event or a custom event](../../../assets/docs/annuals-add-event.png)

| Field | Description |
|---|---|
| **Name** | Whose event this is (e.g. "Anna"). Becomes the entry's title and the entity name (together with Last name, if set). |
| **Last name** | Optional, not offered for holidays. Lets you keep first and last name separate - e.g. use just the first name for a compact card, or the full name elsewhere. Exposed as the `last_name` and `full_name` (first + last, or just first if no last name is set) sensor attributes, and as `{last_name}`/`{full_name}` placeholders and dedicated column types in the [custom dashboard card](../card/). |
| **Person** | Optional, the seven yearly types only. A person in Home Assistant whose picture stands for this event: the sensor carries it as its `entity_picture`, the [dashboard card](../card/) draws it in place of the icon, and the [reminder blueprint](../blueprint/) attaches it to the push notification. A new photo on the person is a new photo here. |
| **Event type** | The types this kind covers - each gets a matching icon and its own aggregate calendar. One-time and Custom each cover a single type, so their dropdown says which it is rather than offering a choice. Changing an event from one kind to another isn't possible for the same reason; delete it and add it again. |
| **Day** / **Month** | The recurring date. Deliberately separate fields instead of a date picker - a picker would make you click back month by month to reach a birth year like 1970. A **Custom** event can be given a rule instead of a day - *the first Sunday in September* - see [Dates that are a rule, not a day](#dates-that-are-a-rule-not-a-day) below. |
| **Year** | Type it directly (one keystroke instead of a picker). Optional on a yearly or custom event - leave it empty when unknown and the `occurrence_number` attribute is hidden, since it can't be computed without a starting year. Required on a **one-time event**, which is one exact date and has no unknown year to leave empty. |
| **End date** | **One-time events only**, optional - see [Events that span several days](../one-time/#events-that-span-several-days). |
| **Time** / **End time** | **One-time events only**, optional - see [A time of day](../one-time/#a-time-of-day). |
| **Keep after the date** / **Days to keep** | **One-time events only**, optional - see [Keeping an event after its date](../one-time/#keeping-an-event-after-its-date). |
| **Repeats on the** / **…weekday of the month** | **Custom events only**, optional, both together - see [Dates that are a rule, not a day](#dates-that-are-a-rule-not-a-day). |
| **Repeats every** / **…months or years** | **Custom events only**, optional, both together - see [Dates that repeat every few months or years](#dates-that-repeat-every-few-months-or-years). |
| **Icon override** | Optional. Home Assistant's native icon picker. Leave empty to use the type's default icon. |
| **VIP annual** | Optional, off by default. Marks this one event as VIP - independent of type or occurrence number, e.g. a close family member's birthday you always want to stand out. Purely a display flag: the [custom dashboard card](../card/) can filter to VIP-only and show a distinct badge. |
| **Deceased** | Optional, off by default, for birthdays, name days, pet birthdays and wedding anniversaries: the person has died. The day is kept and marked - the sensor carries `deceased: true`, its reminder reads *Would have been today*, and the card says what the day would have been. See [Days of people who have died](../special-days/#days-of-people-who-have-died). |

| Type | Default icon |
|---|---|
| Birthday | `mdi:cake-variant` |
| Anniversary | `mdi:calendar-star` |
| Name day | `mdi:calendar-account` |
| Wedding anniversary | `mdi:ring` |
| Memorial | `mdi:candle` |
| Pet birthday | `mdi:paw` |
| Work anniversary | `mdi:briefcase` |
| Custom | `mdi:calendar-heart` |
| One-time event | `mdi:timer-sand` |

**One-time event** is different from every other type: it never recurs, so its Year is required (not optional), and there's no occurrence number or Annual Settings milestone for it. Once its date has passed, it's automatically deleted the following midnight - no manual cleanup needed. It's meant for a single dated thing you want a countdown to, e.g. a booked family vacation, that has no reason to stick around once it's over. Where it has one - a date to count the days since - switch on [Keep after the date](../one-time/#keeping-an-event-after-its-date).

Two more types, **Holiday** and **Stock exchange**, aren't offered in this form - a holiday has no single day/month/year of its own (a public holiday's date shifts by country and year), so it's only ever created via [Importing public holidays](../holidays/), and a stock exchange's day via [its own import](../stock-exchange/).

To edit or remove an event afterwards, find its entry under **Settings → Devices & Services → Annuals**, and use **Configure** (edit) or the "⋮" menu (delete).

To add many events at once instead of one at a time see [Annuals Settings](../settings/).

## Dates that are a rule, not a day

Some dates are not a date. Mother's Day is the second Sunday in May, so it is 10 May one year and 9 May the next; Father's Day in Australia is the first Sunday in September. Days like these are observances rather than public holidays, so the database behind [Importing public holidays](../holidays/) mostly does not carry them - and a fixed day and month would be right in one year and wrong in every other.

So a **Custom** event can be given a rule instead of a day. Its form carries two more fields for it: **Repeats on the** (*First*, *Second*, *Third*, *Fourth* or *Last*) and the **...weekday of the month**. Together with the **Month** above them, that is the whole rule. Leave both empty - which is how the form opens - and the event keeps the plain day and month you entered, exactly as before.

The two fields are on the custom event's form and on no other, which is what picking the kind of event first buys. Every other type is one particular person's own date: a birthday happens on the day it happened, not on the second Sunday of anything.

| Observance | Rule |
|---|---|
| Mother's Day (US, and most countries) | Second Sunday in May |
| Father's Day (US, UK, Canada) | Third Sunday in June |
| Father's Day (Australia, New Zealand) | First Sunday in September |
| Friendship Day (US) | First Sunday in August |
| Sweetest Day (US) | Third Saturday in October |

A few notes on the edges:

- **The two fields go together.** Setting one and not the other is refused rather than half-applied, so an event never ends up on a date nobody chose.
- **The Day field is not read while a rule is set** - it is left exactly as you typed it, so clearing the rule puts the event back on that date.
- **There is no *Fifth*.** Two months in three have no fifth Sunday, so it would be a choice that quietly produces nothing in most years. ***Last*** is what anyone reaching for it means, and it is a rule in its own right: *last Monday in May* is the fourth Monday in some years and the fifth in others.
- **Valentine's Day is not a candidate**, although it looks like one - it is 14 February every year. Add it as a Custom event with a day and a month, as before.
- **Two shapes a rule of this kind cannot express**: a date counted from another one (Black Friday is the day after Thanksgiving; US Election Day is the Tuesday after the first Monday in November), and anything tied to Easter, which moves by arithmetic of its own. Both still need a fixed date each year, or a calendar of their own.
- **Holidays that *are* in the holidays database are unaffected.** Thanksgiving, Memorial Day and the rest already resolve per year on their own - import them as usual and nothing here applies to them.

The sensor reports where the rule landed in `next_date`, as it does for every event, and carries the rule itself as the `weekday` (Monday = 0) and `nth` (`-1` for last) attributes. An event without a rule has neither and is unchanged in every respect.

## Dates that repeat every few months or years

Not everything worth a countdown comes round once a year. The dentist wants you every six months, the car inspection is every two years, a passport every ten - and a birthday-shaped event, which repeats on its day every year, cannot say that. So a **Custom** event can be given an interval instead: **Repeats every** with a number, and **…months or years** beside it. Together with the day, month and year above them, that is the whole rule - *from 10 March 2026, every 6 months* - and the event lands on 10 September 2026, 10 March 2027 and so on, the day of the month kept and pulled back to the last day of a month that has no 31st.

What follows from it:

- **The year is needed.** An interval is counted from the stored date, and a date without a year has nothing to count from - the form says so rather than guessing.
- **The occurrence number counts steps**, not years: the stored date is 0, one interval later is 1. The badge on the card and `occurrence_number` on the sensor both read that way, and the [milestones](../settings/#annual-settings-automatic-milestones) for Custom apply to it as to any other number.
- **Not with a rule.** *Every 6 months* and *the first Sunday of the month* are two different shapes of recurrence; the form refuses both at once.
- **The calendar lists every step in range** - a six-monthly event twice in a year, a five-yearly one mostly not at all - and the [dashboard card](../card/)'s [calendar navigation](../card-navigation/#calendar-navigation) does the same when paging through months.
- **The CSV carries it** as two columns, `interval` and `interval_unit` - see [Importing events from a CSV file](../import-csv/).

The sensor reports `interval` and `interval_unit` as attributes, absent on every event without one. Leaving both fields empty keeps the event on its day once a year, exactly as before.
