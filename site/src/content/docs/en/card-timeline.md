---
title: "Timeline"
description: "The events as a horizontal axis."
---

**Layout style** (Layout → General) switches the whole card from the classic row list to a **Timeline**: a compact horizontal axis with a dot per visible event (sized and positioned by how close it is to today), a header sentence for whichever day is soonest/most recent, and a "Details" toggle that expands the full chronological list. Handy for a narrow Sections-view column where a full row list doesn't fit.

![Timeline layout, collapsed](../../../assets/docs/annuals-card-timeline-example-1.png)

Tapping **Details** expands the same axis into the full chronological list, oldest to furthest out:

![Timeline layout, expanded Details list](../../../assets/docs/annuals-card-timeline-example-2.png)

- **Header** (Layout → Timeline): by default, the header shows one sentence per event tied for the very next (or most recent) day, with no cap and nothing pulled in from later days. **Max events per day** caps how many header lines a single day of tied events contributes - anything beyond the cap for that day still gets its own dot on the axis, just without a header line. **Always show N upcoming** always shows at least that many header lines in total, pulling in further days beyond the very next one if needed (each still subject to the cap above). Both are optional; leave either empty for the original, uncapped single-day behavior.
- **Options** (Layout → Timeline): **Show full name** shows each event's full name (first + last) instead of just the first name, everywhere the layout uses a name - the header, a dot's tooltip, and the expandable list. **Show holiday suffix** appends the imported country (+ subdivision) after a holiday's name, e.g. "Pioneer Day (US-UT)". **Show date** appends the short calendar date in parentheses at the very end, e.g. "...is in 3 days (6 Aug)" - left off on the event's own day, since the sentence there already ends "...is today". **Show location** / **Show time** / **Show description** each append an [embedded external calendar event's](../card-settings/#external-calendars) own location/time range/description into that same trailing parenthetical - see there for details; **Show time** also shows a [one-time event's own time](../one-time/#a-time-of-day). **Tap countdown for date** (off by default) makes just the countdown at the end of the sentence tappable, swapping "...is in 2 days" for "...is Mon, 3 Aug 2026" and back - in the header, a dot's tooltip, and the expanded list alike, each with its own state. Unlike **Show date**, this one works on the event's own day too, since "which day is 'today'?" is exactly what you'd tap to find out.
- **"More" button** (Layout → Timeline): the footer button next to "Details" runs its own configurable action - typically a Navigate action pointing at a dashboard using the full List layout - and is hidden entirely while left on "Nothing".
- **Design** tab (Layout → Design) lists this layout's own elements, and only while Timeline is the active layout style. **Header**, **Tooltip**, **List (Details)** and **Details / More button** each get a color and a font. **Timeline line** and **Divider line** each get a width, a style (solid, dashed or dotted) and a color – the second for the vertical line marking the boundary between past and future events, which is only drawn once past events are visible. Below them, [Design rows by event type](../card-design/#row-colors) drives each type's dot and icon color on the axis, in the header and in the list, replacing the built-in default palette.

VIP, Important, and [to-do](../card-settings/#to-dos) badges each get their own Timeline-specific badge color (Layout → Highlight), independent from the List layout's own, since the two layouts render them differently: here a VIP star replaces the dot itself, while an Important exclamation mark sits immediately left of it and a to-do pin immediately right - versus a corner badge on the row icon in List. Only the active layout's color field is shown, since each one colors exactly one layout.

Everything above - per-event-type dot colors, header/tooltip/list fonts and colors, icons - is just as themeable as the classic List layout:

![Timeline layout with custom fonts, colors, and event type colors](/annuals/docs/annuals-card-timeline-example-3.gif)
