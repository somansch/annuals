---
title: "Reminder blueprint"
description: "Reminders ahead of time, without writing any YAML."
---

A ready-to-use automation [blueprint](https://github.com/somansch/annuals/blob/main/blueprints/automation/annuals/annual_reminders.yaml) covers the common "remind me ahead of time" case without writing any YAML yourself:

[![Open your Home Assistant instance and show the blueprint import dialog with a specific blueprint pre-filled.](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fraw.githubusercontent.com%2Fsomansch%2Fannuals%2Fmain%2Fblueprints%2Fautomation%2Fannuals%2Fannual_reminders.yaml)

- **Choose** either a hand-picked list of events, or every event of one or more chosen types (e.g. all birthdays and wedding anniversaries) - no need to list entities one by one or update the automation when you add a new event.
- **Filter** by VIP and/or Important, each independently set to "must be" or "must NOT be" - and when both are active, choose whether they need to match together (AND) or either is enough (OR).
- **Multi-day events**: for a one-time event with an end date (a holiday trip, a conference), count down to the day it starts, the day it ends, or both - each using the same "days before" thresholds. The end reminder gets its own to-do item, so ticking off "pack the bags" doesn't swallow the reminder about coming home.
- **Filter holidays** by **category** (Public, School, Bank, …) and by which **part of a multi-day break** may remind - start, end, or the individual days. Anything the filter doesn't apply to passes it, so *Public + School* with *Start of the break* reminds about every public holiday, and about school holidays only on the day they begin rather than on all forty-five of them. Both are plain narrowing filters and stay out of the VIP/Important AND-OR logic.
- **Multiple lead times** in one go, e.g. `7,1,0` for a week before, the day before, and the day itself - each is a one-time ping, not a repeating nag.
- **Notify anywhere**, each its own collapsible section - mix and match freely:
  - **Mobile App Notify**: push to one or more devices via the Companion App, each with a tappable "Done" button - and with the person's picture, where the event has one (see **Person** under [Adding an event](../events/)).
  - **Notifications**: show up in Home Assistant's own notification bell, and/or keep a dashboard status helper (`input_text`) updated for a Markdown/Entity card.
  - **Text-to-Speech Announcement**: speak the reminder on one or more media players via any TTS engine - several due reminders the same day are announced one after another, never overlapping.
  - **Custom Actions**: anything else with the normal action editor - email/SMTP, WhatsApp/Telegram/Signal/ntfy, whatever.
- **Customizable text**: the notification title and message are templates you can edit, with variables for the event's name, type, occurrence number, days until, and more - the event type and countdown phrase (`{{ ev_type }}`, `{{ reminder_message }}`) come pre-translated into Home Assistant's configured language.
- **Optional to-do list tracking**: each due reminder becomes an item on a to-do list of your choice, using the rendered notification title as its text - due date/time and description are set automatically from the event's own date and the notification message, so there's nothing extra to fill in. Completing it (from the list, via the mobile notification's "Done" button, or straight from the [dashboard card](../card-settings/#to-dos)) resolves the reminder for good: once checked off, that event is skipped by every channel above too, not recreated by a later lead time or a manual re-run.

See the blueprint's own field descriptions (visible when creating an automation from it) for the full details on each option.
