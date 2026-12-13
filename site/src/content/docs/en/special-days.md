---
title: "Special days"
description: "Leap years, and the days of people who have died."
---

## Leap years

The integration accounts for leap years (February 29) when calculating the number of days until the next anniversary.

If your birthday is on February 29th it is calculated correctly, and it does not fall back to March 1st — instead, in non-leap years it falls back to February 28th.

Concretely:
- Leap year (e.g. 2028): the event falls exactly on February 29th.
- Non-leap year (2025, 2026, 2027, 2029, …): the event falls on February 28th.

This is a deliberate design choice: it guarantees an occurrence every year (not just once every four years), and `occurrence_number` (e.g. "turning 30") still counts correctly, since it's simply computed as target year - birth year, independent of the exact day.

## Days of people who have died

A birthday is often kept after the person is gone - to remember the day, not to be told that someone "turns 90 today". The yearly event form has a **Deceased** switch for that, on birthdays, name days, pet birthdays and wedding anniversaries. When adding an event the switch is shown whatever the type, since the type is picked on that same form and a form cannot hide a field by another field's value; it is ignored on the other types, and the form says so. When editing, the type is known, and the switch is only there on those four. The event stays, with its year and occurrence number, and three things change:

- The sensor carries `deceased: true`, so a template or an automation can tell such a day apart without naming anyone - `selectattr('attributes.deceased', 'equalto', false)` keeps the living.
- Its `reminder_message` reads *Would have been today* / *Would have been in 7 days* instead of *Today* / *in 7 days*, in the server's language - which is what the bundled reminder blueprint's notification says.
- The card words the Timeline sentence as *Anna's 90th birthday would have been today*, and the row is muted by default; **Events of the deceased** under Layout → General sets it to muted, hidden, or drawn like any other event. **Deceased only** beside the VIP and Important filters narrows the card to those days - a card of its own for remembrance days.

The flag is never guessed from a memorial entry: the day of death is often unknown, and a name is not an identity. CSV import and export carry it as a `deceased` column.

![The card in the Timeline layout: Matthew's 95th birthday would have been tomorrow as the sentence over the axis, and in the list below it and Cooper's 5th pet birthday muted among the other events, each worded would have been](../../../assets/docs/annuals-card-deceased.png)
