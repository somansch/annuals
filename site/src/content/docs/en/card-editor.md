---
title: "The visual editor"
description: "How the editor is laid out, and why it only shows part of itself."
---

![Annuals card visual editor](../../../assets/docs/annuals-card-editor.png)

The editor is split into two panels. **Settings** holds what the card shows - **General** (title, language, date format), **Events** (which types to include, holidays, to-dos, external calendars) and **Time period** (days ahead, days past, the "soon" threshold). **Layout** holds how it looks - **General** (list or timeline, and the event filters), **List view** (the row columns, separators, tap actions), **Timeline**, **Design** (one block per element: its color, its font, its style), **Highlight** (badges and the per-status colors) and **Card Background**.

That is a lot of settings, and a form listing all of them at once would be unusable. So the editor shows only what your card can actually use, and nothing else. On the **Design** and **Highlight** tabs, each block also folds to a single line: the tab lists what can be set, and clicking a line opens it - an element's colour and font on Design, an event type's or an embedded calendar's colours further down that same tab, a badge's icon and colours or a status's own colours on Highlight. Opening one closes the previous. The switches that sit on such a line keep working as switches, so a badge is still turned on and placed from the line that names it. A control appears when either of two things is true:

- **The data exists.** The Time, Location and Description settings wait until an [external calendar](../card-settings/#external-calendars) is embedded; the to-do filter and badge wait for a [to-do list](../card-settings/#to-dos); the holiday settings wait for holidays to be among the selected event types, and each event type gets a block of its own only while that type is selected.
- **The function is switched on.** A color field appears once its own switch is on; the Accent bar's block appears once that column is in the row; the Date block's three lines appear with the Date block column; every list-only setting disappears in the Timeline layout, and vice versa; and the whole Timeline panel collapses to a one-line note while the card is in list layout.

Two rules keep that from hiding something you still need. **Anything you have actually configured stays visible**, even after its source goes away - remove a to-do list and the to-do settings you had set are still there, ready for the next one. And a `{placeholder}` inside a [Custom text column](../card-list/#row-columns) counts as using that field, so `{name} turns {occurrence}` keeps the Name and Occurrence entries listed in Design.

Every row carries an **"i"** with a sentence on what it does, so nothing depends on guessing from the label alone.

## Where to find what

| Where in the editor | Covered in |
| --- | --- |
| Settings → **General** | Card title, a **Buttons** section for the [+ and the row's pencil and trash can](../card-navigation/#adding-editing-and-deleting-from-the-card), then **Text and format**: the ["no events" line](../card/), [Date format](../card-settings/#date-format), Language and Countdown |
| Settings → **Events** | [Holidays from several places](../card-settings/#holidays-from-several-places), [To-dos](../card-settings/#to-dos), [External calendars](../card-settings/#external-calendars) |
| Settings → **Time period** | [**Hide what is over**](../card-settings/#what-is-over), days ahead, days past and the "soon" threshold - one switch and three plain number fields; with [Calendar navigation](../card-navigation/#calendar-navigation) on they shape the list the card opens with, and a period paged to ignores all but the threshold |
| Layout → **General** | The layout switch, and the VIP / Important / open-to-do filters |
| Layout → **List view** | [Calendar navigation](../card-navigation/#calendar-navigation), [Row columns](../card-list/#row-columns), [Day, week and month separators](../card-list/#day-week-and-month-separators), [Row click/tap behavior](../card-list/#row-clicktap-behavior), and the fold and *Minimal* under [Card size](../card/#card-size) |
| Layout → **Timeline** | [Timeline layout](../card-timeline/) |
| Layout → **Design** and **Highlight** | [Row colors](../card-design/#row-colors), [Icon animations](../card-design/#icon-animations) - and, through them, every element's own color and font, plus a **Buttons** block for the [three buttons' size, icon and color](../card-navigation/#adding-editing-and-deleting-from-the-card) |
| Layout → **Card Background** | A color, an image, its sizing and its opacity, all behind one switch |
