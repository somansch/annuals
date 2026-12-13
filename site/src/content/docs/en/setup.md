---
title: "Setup"
description: "From the installation to the first event on a dashboard."
---

The first time you go to **Settings → Devices & Services → Add Integration → "Annuals"**, it sets up just the **"Annuals Settings" hub entry** and its shared calendars - no event form, nothing to fill in yet. Add your events afterwards, either one at a time or all at once ([Annuals Settings](../settings/)).

## Quick start

1. **Install** via [Marketplace (HACS)](../installation/#marketplace-hacs) (or [manually](../installation/#manual)).
2. **Settings → Devices & Services → Add Integration → "Annuals"** - this only sets up the shared "Annuals Settings" hub, no event form yet.
3. Open the new **"Annuals"** tile and click **Add entry** to create your first event - a name, a type (e.g. Birthday), and a day/month (year optional) ([Adding an event](../events/)). Repeat for each event, bring in a whole list at once via [CSV](../import-csv/), [ICS](../import-calendar/#ics-calendar), or [vCard](../import-calendar/#vcard-vcf-file) import, or add a country's public [holidays](../holidays/).
4. Add the events to a dashboard, either way:
   - Drop the created `calendar.annuals_*` entities into the [native Calendar card](../card/#native-calendar-card) or any other existing card that supports calendar entities.
   - Or use the [custom dashboard card](../card/) for a purpose-built list/compact/timeline view, and optionally add your already-existing calendars there too ([External calendars](../card-settings/#external-calendars)).
5. Want to be reminded ahead of time instead of just looking it up? Import the bundled [reminder blueprint](../blueprint/) and create an automation from it - no YAML required.
