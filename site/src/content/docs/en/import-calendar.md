---
title: "Importing a calendar or contacts"
description: "Bringing in events from an ICS calendar or a vCard file."
---

## ICS calendar

1. **Upload** the `.ics` file. Only all-day entries are read; timed (non-birthday-style) entries are skipped automatically.
2. **Settings** - three, all optional:
   - **Swap first/last name for every entry at once**, for a source calendar that lists the last name first.
   - **Use the year found in each entry's description instead of its start date.** Many exported "Birthdays" calendars set every event to a fixed placeholder year and bury the real birth year in the description as text, e.g. "born 1985". This searches there for a plausible year and uses it whenever one is found, falling back to the start date's year otherwise.
   - **Event type** to import as - Birthday by default.
3. **Review** - every entry, one page at a time for large contact lists, with its proposed first/last name split (split on the last space, e.g. "Anna Maria Miller" → first name "Anna Maria", last name "Miller") and the birthday itself, all pre-filled and editable, plus a checkbox to leave out any entry you don't want. A **Go back to the previous page** field at the top returns to the previous page, or to the Settings step from the first page, without losing anything already entered. Field labels on this page are shown in English only regardless of your language setting.

If an entry's day/month and name overlap with an event you already have (of the same type), it's flagged as a possible duplicate right there in the review step, naming the existing entry - leave the "create as new entry" box unchecked to update that existing entry instead of adding a second one, or check it to bring both in side by side.

Like CSV import, re-running this later for the same calendar updates exactly-matching entries in place (by type + day/month + name) instead of creating duplicates - and anything the review step didn't catch can always be corrected afterward via that entry's own **Configure** button, same as any manually added event.

## vCard (.vcf) file

Find the **"Annuals Settings" hub entry**, click **Configure**, and pick **"Import events" → "vCard"** - this first opens a choice between two branches:

- **Import birthdays** - the wizard is identical to ICS import - upload, then settings (swap first/last name, pick the event type), then the paginated review with editable name/date, duplicate detection, the "create as new vs. update existing" choice, and the **Go back to the previous page** field. Only contacts with a birthday set are read - everything else is skipped.
- **Import other dates (anniversaries, ...)** - reads every date on a contact *except* the birthday: the standard "Anniversary" field, plus any custom-labelled date your contacts app lets you add per contact (e.g. "Anniversary", "Other", or a label typed in by hand). Since these aren't all the same kind of event, there's no single event type to pick up front - the settings step only offers the name-swap toggle, and each entry in review gets its own event type selector, defaulting to Wedding anniversary for anything labelled "Anniversary" and Custom otherwise (the detected label is shown alongside each entry so a wrong guess is easy to spot and correct).

Re-running either branch later for the same contacts/dates updates exactly-matching entries in place, same as ICS/CSV import.
