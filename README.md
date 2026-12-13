<!-- ha-marketplace:exclude-start -->
# <img src="https://raw.githubusercontent.com/somansch/annuals/main/custom_components/annuals/brand/icon.png" width="40" height="40" align="top"> Annuals Integration for Home Assistant - more than birthdays/holidays only

[![Marketplace (HACS)](https://img.shields.io/badge/Marketplace%20%28HACS%29-Default-41BDF5?style=for-the-badge&logo=homeassistantcommunitystore&logoColor=white)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=somansch&repository=annuals&category=Integration)
[![Home Assistant](https://img.shields.io/badge/Home%20Assistant-2024.12%2B-41BDF5?style=for-the-badge&logo=homeassistant&logoColor=white)](https://www.home-assistant.io/)
[![License](https://img.shields.io/github/license/somansch/annuals?style=for-the-badge)](https://github.com/somansch/annuals/blob/main/LICENSE)
[![Downloads](https://img.shields.io/github/downloads/somansch/annuals/total?style=for-the-badge&label=Downloads)](https://github.com/somansch/annuals/releases)
[![Downloads latest](https://img.shields.io/github/downloads/somansch/annuals/latest/total?style=for-the-badge&label=Downloads%20latest)](https://github.com/somansch/annuals/releases/latest)
[![Version](https://img.shields.io/github/v/release/somansch/annuals?style=for-the-badge&label=Version&color=e83ef7)](https://github.com/somansch/annuals/releases/latest) <!-- ha-marketplace:exclude-end -->
[![Website](https://img.shields.io/badge/Website-Docs%20%26%20Live%20Demo-E17000?style=for-the-badge)](https://somansch.github.io/annuals/)
[![Buy me a coffee](https://img.shields.io/badge/-Buy%20me%20a%20%E2%98%95%2F%F0%9F%8D%BA-ff6b6b?style=for-the-badge&logo=buymeacoffee&logoColor=white)](https://buymeacoffee.com/ou4lgpvlju)

**Available languages:** English, Deutsch, Français, Nederlands, Polski, Español, Italiano, Português (Brasil), Русский, Svenska, 简体中文, 繁體中文, Čeština, Norsk bokmål, Dansk, Türkçe, Slovenčina, Lietuvių

<img src="https://raw.githubusercontent.com/somansch/annuals/main/docs/annuals-card-summary.png" alt="Six readings of the same events side by side: the list with its search field, the Timeline, a Compact one-line card, the Minimal row, the to-dos it tracks, and an Agenda whose calendar navigation bar stands over one date block per day" width="90%">

**[Website and documentation](https://somansch.github.io/annuals/)** - try the card live in your browser, and read how every part works, in 18 languages.

## Overview

Keeping track of birthdays, holidays, anniversaries, and other yearly dates usually means either a separate app you have to remember to check, or a calendar entry that just says "Anna's birthday" without telling you it's her 30th this year. Annuals brings that into Home Assistant instead, so it can show up on your dashboard, feed your existing notification automations, and answer "how many days until X, and which one is it" without any manual bookkeeping each year.

Typical reasons to use it:
- **Never miss a birthday or anniversary again** - get a notification the morning of, or a heads-up a week before a milestone, using your existing notification setup (mobile app, Alexa, TTS, whatever you already have) or the bundled [reminder blueprint](https://somansch.github.io/annuals/docs/blueprint/), which sets that up for you with no YAML.
- **Know at a glance which occurrence it is** - "Anna turns 30" instead of just "Anna's birthday", computed automatically from the year you entered once.
- **Track more than birthdays** - holidays, name days, wedding anniversaries, memorials, pet birthdays, work anniversaries, or anything custom, each with its own icon and aggregate calendar.
- **Import a whole country's public holidays** in a few clicks, categorized (public, bank, school breaks, religious, ...) - and pick exactly the ones you want.
- **Know when the stock exchange is closed** - import the days New York, London, Frankfurt, Tokyo or another market is closed or closes early, as [stock exchange days](https://somansch.github.io/annuals/docs/stock-exchange/) with their own calendar: *New York Stock Exchange closes at 1:00 PM*, for the day after Thanksgiving.
- **Highlight the ones that matter most** - flag close family as **VIP** so they always stand out, and let round-number milestones (18th, 30th, 50th, ...) mark themselves as **Important** automatically, both on the bundled dashboard card and in your own automations.
- **Bring in a whole contact list at once** via CSV, ICS calendar, or vCard import, instead of adding entries one by one.
- **Count down to a single dated thing that won't recur** - a booked vacation, an appointment, a delivery date - with a **one-time event**, which cleans itself up automatically the day after it passes.
- **See what's still left to do** - point the card at your to-do lists and any event with an open item gets a pin badge on its icon, which you can click to tick the item off ([To-dos](https://somansch.github.io/annuals/docs/card-settings/#to-dos)).
- **See everything in one place** - embed your existing Home Assistant calendars (Google, CalDAV, Local Calendar, ...) alongside Annuals' own events in the same dashboard card, as a row list, a compact one-line sentence, or a horizontal timeline.

Annuals tracks yearly-recurring events - birthdays, holidays, anniversaries, name days, wedding anniversaries, memorials, or anything custom - and reports, for each one, how many days until its next occurrence and which occurrence number that will be (e.g. someone's 30th birthday).

**Architecture note:** each event is its own config entry, the same pattern Home Assistant uses for "helper"-style integrations (Generic Thermostat, Threshold, Derivative, ...). This means finding and editing a specific event later doesn't need a custom picker inside this integration - **Settings → Devices & Services** already has a search box, and clicking an entry's **Configure** opens that one event's form pre-filled, ready to edit.

**Questions, feedback, or just want to see what others are doing with it?** Join the discussion on the [Home Assistant Community thread](https://community.home-assistant.io/t/annuals-more-than-just-a-birthday-tracker/1017120).

## Quick start

1. **Install** via [Marketplace (HACS)](#marketplace-hacs) (or [manually](#manual)).
2. **Settings → Devices & Services → Add Integration → "Annuals"** - this only sets up the shared "Annuals Settings" hub, no event form yet ([First-time setup](https://somansch.github.io/annuals/docs/setup/)).
3. Open the new **"Annuals"** tile and click **Add entry** to create your first event - a name, a type (e.g. Birthday), and a day/month (year optional) ([Adding an event](https://somansch.github.io/annuals/docs/events/)). Repeat for each event, bring in a whole list at once via [CSV](https://somansch.github.io/annuals/docs/import-csv/), [ICS](https://somansch.github.io/annuals/docs/import-calendar/#ics-calendar), or [vCard](https://somansch.github.io/annuals/docs/import-calendar/#vcard-vcf-file) import, or add a country's public [holidays](https://somansch.github.io/annuals/docs/holidays/).
4. Add the events to a dashboard, either way:
   - Drop the created `calendar.annuals_*` entities into the [native Calendar card](https://somansch.github.io/annuals/docs/card/#native-calendar-card) or any other existing card that supports calendar entities.
   - Or use the [custom dashboard card](https://somansch.github.io/annuals/docs/card/) for a purpose-built list/compact/timeline view, and optionally add your already-existing calendars there too ([External calendars](https://somansch.github.io/annuals/docs/card-settings/#external-calendars)).
5. Want to be reminded ahead of time instead of just looking it up? Import the bundled [reminder blueprint](https://somansch.github.io/annuals/docs/blueprint/) and create an automation from it - no YAML required.

That's the whole setup. The [documentation](https://somansch.github.io/annuals/docs/) covers the individual features and options in more depth.

## Documentation

The documentation lives on the [website](https://somansch.github.io/annuals/docs/):

- [Setup](https://somansch.github.io/annuals/docs/setup/) and [Annuals Settings](https://somansch.github.io/annuals/docs/settings/) - milestones, to-do lists, import, export and removal
- [Adding an event](https://somansch.github.io/annuals/docs/events/), with dates on a [rule](https://somansch.github.io/annuals/docs/events/#dates-that-are-a-rule-not-a-day) or an [interval](https://somansch.github.io/annuals/docs/events/#dates-that-repeat-every-few-months-or-years), and [one-time events](https://somansch.github.io/annuals/docs/one-time/) over several days or with a time
- Importing a [CSV file](https://somansch.github.io/annuals/docs/import-csv/), a [calendar or contacts](https://somansch.github.io/annuals/docs/import-calendar/), [public holidays](https://somansch.github.io/annuals/docs/holidays/) and [stock exchange days](https://somansch.github.io/annuals/docs/stock-exchange/), and [exporting events](https://somansch.github.io/annuals/docs/export/)
- [Special days](https://somansch.github.io/annuals/docs/special-days/) - leap years, and the days of people who have died
- [Entities](https://somansch.github.io/annuals/docs/entities/) - every sensor and every attribute, for your own templates
- [Reminder blueprint](https://somansch.github.io/annuals/docs/blueprint/) and [your own automations](https://somansch.github.io/annuals/docs/automations/)
- [The card](https://somansch.github.io/annuals/docs/card/) and its [visual editor](https://somansch.github.io/annuals/docs/card-editor/): [what it shows](https://somansch.github.io/annuals/docs/card-settings/), [list view](https://somansch.github.io/annuals/docs/card-list/), [navigation, search and editing](https://somansch.github.io/annuals/docs/card-navigation/), [timeline](https://somansch.github.io/annuals/docs/card-timeline/), [colors and animations](https://somansch.github.io/annuals/docs/card-design/) and [CSS variables](https://somansch.github.io/annuals/docs/card-css/)

## Installation

### Marketplace (HACS)

The recommended way. Annuals is in the default list of the Marketplace - the store Home Assistant 2026.11 ships, HACS on earlier versions - so there is no repository to add:

[![Open Marketplace repository on My Home Assistant](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=somansch&repository=annuals&category=Integration)

1. Click the button above, or open Marketplace (HACS) in Home Assistant and search for "Annuals"
2. Click **Download**

### Manual

Download `annuals.zip` from the [latest release](https://github.com/somansch/annuals/releases/latest) and extract its contents to the `config/custom_components/annuals` directory:

```bash
mkdir -p custom_components/annuals
cd custom_components/annuals
wget https://github.com/somansch/annuals/releases/latest/download/annuals.zip
unzip annuals.zip
rm annuals.zip
```

A manual install needs no separate Lovelace resource step for the [custom dashboard card](https://somansch.github.io/annuals/docs/card/): it sits in the same tree, and the integration serves it itself on every startup - including the entry under **Settings → Dashboards → Resources**, which it writes and keeps current on its own.

## Help and Contribution

If you find a problem, feel free to open an issue and I will do my best to help. If you have something to contribute, your help is greatly appreciated! If you want to add a new feature, please open an issue first before working on the pull request so we can discuss the details.

---

[![Buy Me A Coffee](https://cdn.buymeacoffee.com/buttons/v2/default-yellow.png)](https://buymeacoffee.com/ou4lgpvlju)
