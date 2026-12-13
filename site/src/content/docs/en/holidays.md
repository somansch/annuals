---
title: "Public holidays"
description: "Importing a country's holidays, school breaks, and names in your language."
---

Find the **"Annuals Settings" hub entry** under **Settings → Devices & Services → Annuals**, click **Configure**, and pick **"Import events" → "Holidays"**. Annuals uses the [`holidays`](https://pypi.org/project/holidays/) Python library - already a dependency of this integration, not a separate download - which covers **250+ countries and territories and 150+ languages** for holiday names, so most countries' holidays are available out of the box. The picker offers the 249 of them that Home Assistant's own country selector recognises - the United Kingdom appears as `GB` (its ISO code) rather than the library's `UK` alias, and Kosovo is unavailable because it has no official two-letter code at all.

The wizard is three steps:

1. **Country** - pick from the full list the `holidays` library supports.
2. **What to import for that country** - five choices:
   - **Which date**: each holiday's **actual date**, its practically-**observed date**, or both as separate events. Actual only, by default. Many countries shift a holiday that falls on a weekend to a nearby weekday - a Saturday US federal holiday is observed the preceding Friday.
   - **Which parts of a multi-day break**, for countries that have them - see [School holidays](#school-holidays-and-other-multi-day-breaks) below.
   - **States/provinces**: leave empty for national holidays only; picking some adds those regions' own holidays on top.
   - **Categories** such as `public`, `bank`, `school` or `catholic`. Which ones are offered depends entirely on what that country's holiday data provides - see the table below.
   - **Language** for the holiday names, also country-dependent.

   Some categories only exist for some regions - India's *Optional (women)* is Himachal Pradesh's alone, Germany's school holidays are per state. Picked without one of those regions, the step says so and names the regions that have any, instead of going on to import nothing.
3. **Which holidays** - every holiday those choices produce, each with its next date (`Thanksgiving Day - 26.11.2026`), in the order they come up, and a checkbox for each. Only the ticked ones are imported. When several categories are picked, each holiday's category follows in brackets. Unticking a holiday that is already in Annuals leaves it as it is; removing is what **Remove events → Holidays** is for.

A holiday the whole country observes is stored **once**, without a region, no matter how many of that country's regions you import; only holidays a region has to itself are kept per region. So importing California and Utah gives you one Thanksgiving, plus Cesar Chavez Day for California and Pioneer Day for Utah.

| Category | Meaning |
|---|---|
| Public | Statutory/legal national holidays |
| Bank | Bank holidays specifically |
| Government | Government/administrative offices closed |
| School | School holidays/breaks (multi-day, e.g. summer break - see [School holidays](#school-holidays-and-other-multi-day-breaks)) |
| Optional | Optional/discretionary holidays |
| Optional (women) | Optional holidays for women employees only (India: Himachal Pradesh - Raksha Bandhan, Karwa Chouth, Bhai Duj) |
| Unofficial | Observed but not legally mandated |
| De facto | Practically observed nationwide, without formal legal status (e.g. Switzerland, Sweden) |
| Half day | Half-day holiday |
| Armed forces | Military-specific observances |
| Workday | A working day despite falling near a holiday (make-up day) |
| Catholic / Christian / Protestant / Orthodox / Hebrew / Islamic / Hindu / Sabian / Yazidi | Religious observances |
| Albanian / Armenian / Bosnian / Roma / Serbian / Turkish / Vlach | Ethnic/minority community observances (mostly North Macedonia's multi-ethnic calendar) |

Which categories are offered for a given country depends entirely on what that country's `holidays` library data provides - most only ever expose Public (and maybe Bank/School); the ethnic and minority-specific ones above are rare, country-specific exceptions.

Re-running the wizard later for the same country (and subdivision) updates the ticked events that are already there instead of creating duplicates. A holiday the country has added since shows up in the list unticked - tick it to add it. The result says which is which, e.g. `16 holiday event(s) queued for US (7 new, 9 updated)`. A holiday is matched by its name in the library’s own default language, ignoring capitalisation - that library occasionally rewrites a name’s capitals and nothing else (five of the ten Dutch public holidays changed that way between two releases), which used to make a re-import add a second copy of each. Where such a pair already exists, the first start after updating to v3.2.0 keeps the capitalised spelling, moves any holiday names you typed onto it, and removes the other, naming both in the log.

Picking **several categories at once has always produced one entry per holiday** where they cover the same date - the library files a statutory holiday under *public* and *government* alike, often under a different name in each. Since v3.2.0 that also holds when the categories are imported one after the other, and across the categories already imported: **public wins**. A public holiday replaces whatever else stands on its date, an import of another category is skipped where something already covers it, and between two non-public categories the one imported first stays. Multi-day school breaks are left out of this, and so is a holiday's *(observed)* entry, which is deliberately separate from its literal one.

## School holidays and other multi-day breaks

![A card listing the start and end of two German states' school holidays, plus the start and end of a multi-day holiday trip](../../../assets/docs/annuals-card-holiday-school-and-vacation.png)

Most holidays are a single day. School holidays are not, and the import treats them as the breaks they are. Three checkboxes decide what you get, in any combination:

| Option | Creates | Default |
|---|---|---|
| **Import the first day of a break** | `Summer Break (start)` | On |
| **Import the last day of a break** | `Summer Break (end)` | Off |
| **Import every day of a break** | `Summer Break (day 1)` … `(day 45)`, one event each | Off |

Those suffixes are translated into Home Assistant's own language - a German server writes `(Beginn)`, `(Ende)`, `(Tag 3)`. The wording is fixed when the entry is created, so switching the server language later doesn't rename events you already have.

The options only appear for countries whose holiday data actually contains such breaks - in practice the handful with a **School** category. Everything else imports exactly as before.

**The first and last day are computed, not taken from the data.** A school calendar lists school days only: Bavaria's 2026 autumn break is listed as Mon Nov 2 to Fri Nov 6. But school breaks up on the Friday before and resumes on the Monday after, so the break really runs Sat Oct 31 to Sun Nov 8 - and that is what gets imported. The first day is found by counting backwards over the weekend and any adjacent public holidays, the last day by counting forwards the same way. The weekend comes from the country itself rather than being assumed to be Saturday and Sunday, so Israel's Friday/Saturday weekend produces the right dates too. A public holiday next to a break is pulled in as well: a Berlin break listed as the single Friday after Ascension Day is imported as Thu to Sun, because the Thursday is Ascension Day.

**One name can cover several breaks.** Bavaria files both its February break and its Easter break as `Oster-/Frühjahrsferien`; every German state files the end of one Christmas break and the start of the next as `Weihnachtsferien`. Breaks are therefore found as runs of consecutive days rather than by name, and a break running across New Year stays a single break rather than being split at January 1st. A public holiday *inside* a break doesn't split it either, even though it isn't a school day and so isn't listed - Baden-Württemberg's Easter break has Good Friday, a weekend and Easter Monday in the middle of it. Only an ordinary working day in between makes it two breaks.

**Joined names are taken apart.** Where two breaks share one composite name, each break gets its own: `Oster-/Frühjahrsferien` becomes `Osterferien` and `Frühjahrsferien`, and in English `Easter/Spring Break` becomes `Easter Break` and `Spring Break`. Which half goes with which break is decided by the public holidays the break actually contains, never by the order the halves are written in - Bavaria writes Easter first, but its *later* break is the Easter one and its February break is the spring one. A break containing no public holiday at all gets the half that has no holiday anchoring it anywhere; that is how Bavaria's February break and Hamburg's March break both come out as `Frühjahrsferien`. Where a language builds the composite the other way round - Ukrainian and Thai put the shared word first and slash the tail - the name is left whole rather than split wrongly. Breaks that can't be told apart this way keep the joined name, numbered `(2)`, `(3)`.

The screenshot above is one card showing all of this at once - Bavaria's and Baden-Württemberg's school holidays imported with **first day** and **last day** ticked, plus a multi-day holiday trip ([Events that span several days](../one-time/#events-that-span-several-days)) and, at *Vacation*, an ordinary single-day one-time event that carries no suffix because there is nothing to distinguish. Two details are worth pointing out:

- **The two states differ where they actually differ.** Their autumn breaks start a week apart (Oct 24 vs Oct 31) and their Christmas breaks start a day apart (Dec 23 vs Dec 24), so those stay separate rows. But both Christmas breaks *end* on the same Sunday, and with *Merge holidays shared by several countries* on, that one row lists both places: `DE (Baden-Württemberg) · DE (Bayern)`. Merging happens per part of a break, not per break.
- **Every date is computed, none of it is listed.** Sat Oct 24, Sat Oct 31, Sun Nov 1, Sun Nov 8 - all weekend days, none of them a school day, none of them in the holiday database. They're the days school actually breaks up and resumes.

> **Note:** If you imported school holidays with an earlier version, re-import the same country and region: those entries are updated in place and move from the first listed school day to the day school actually breaks up. Nothing is duplicated, and nothing needs removing first.

## Holiday names in your language

Each imported holiday keeps the name it was imported under. Where the `holidays` library has no translation for your language - or where you simply want different wording - **Configure** that holiday and pick **Name and translations**: choose a language, type the name, done. The imported name is editable too, so `Assumption Day` can become `Assumption of Mary`.

A stock exchange day has two fields there, one per wording: its **Name**, the market's status (`European Central Bank closed`), pre-filled with how Annuals words it in the language you picked, and its **Reason**, the holiday it falls on (`New Year's Day`). The card shows each in the viewer's language where you wrote one.

These names round-trip through their own CSV, separate from the event export: **Configure → Holiday translations**. Only holidays you actually gave a name to appear in it. Its columns are `country,subdivision,category,holiday_key,observed,language,name,status` - for a stock exchange day `name` is its reason and `status` its own name, for a holiday `status` stays empty. A file from before `status` existed imports as it always did.

Giving several countries' versions of one holiday the same name also lets the card collapse them into a single row - see [Holidays from several places](../card-settings/#holidays-from-several-places).
