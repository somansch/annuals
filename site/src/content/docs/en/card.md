---
title: "The card"
description: "Adding the card, its language, its size, and Home Assistant's own Calendar card."
---

Annuals bundles its own Lovelace card (`custom:annuals-card`). There is no separate frontend package to install: it ships with the integration and registers itself automatically.

Add it to a dashboard the normal way - search for "Annuals Card" in the card picker - or add it **by entity**. Picking an Annuals event sensor, one of Annuals' own calendars or any other calendar there offers the card among the suggestions, already configured for what you picked.

Everything after that is set in the visual editor, no YAML required: which event types to show, the time window, the VIP and Important filters, the appearance of every element in a row, what past, today and soon rows look like, and an optional background image or color. If you imported a holiday's actual *and* observed date, **Prefer observed date** (Settings → Events) folds the pair into one entry - it drops the "(observed)" suffix and hides the duplicate.

The card's own UI text (not the integration's entities/config-flow, which follow your server's language setting) follows **your personal profile language** - the **Language** on your profile page (click your name at the bottom of the sidebar) - and is available in the same 18 languages as the rest of the integration.

To override that per card, set **Language** (Settings → General) to one of those 18 language codes: the card then reads the same for everyone who sees it, no matter whose profile is looking at it - useful for a wall-mounted tablet, a shared household dashboard, or simply a card you want in a specific language. It covers the card's own text and its date/time formatting together, so the two never end up in different languages. Left on **Automatic**, each viewer keeps seeing their own language, exactly as before. The card *editor* always stays in your own profile language, so pinning a card to a language you don't read never leaves you stuck in a form you can't find your way back out of. Missing a language? The **"Missing your language?"** link right below opens a pre-filled feature request for it.

**No events text** (Settings → General) is what the card writes in place of the list when it has nothing to show. Left empty it stays the built-in phrase, translated into whichever language the card is read in - the same way an empty **Card title** keeps the default one. Its own appearance sits in Layout → **Design**, in a block directly under Card title: a color, a size and the four style toggles, like every other element. Both layouts fall back to the same line, so the block is always listed rather than following the row columns.

One integration, six ways to read the same events - the List view, the Timeline, a Compact one-line card, the Minimal row, the to-dos it tracks, and an Agenda-style list:

![Six readings of the same events side by side: the list with its search field, the Timeline, a Compact one-line card, the Minimal row, the to-dos it tracks, and an Agenda whose calendar navigation bar stands over one date block per day](../../../assets/docs/annuals-card-summary.png)

## Card size

A card in a **sections** view can be resized: open its editor, pick the **Layout** tab, and one slider sets the width in twelfths of the section while the other sets the height in rows of 56px. The card takes exactly what it is given. Height follows the content until you pin a row count - **Auto height** - because that is what this card is: a list as long as the events in it. Pinned shorter than its events, the list scrolls inside the height it has.

The floor is **one row**, and **six of twelve columns** in the List layout: below about 240px the rows start overflowing their own width and names wrap until the card is twice as tall. The **Timeline** asks for four, being a single horizontal axis that holds together much narrower.

![A tall list card folded after five events with a chevron below them, a Timeline card, and a card one row tall showing a single event](../../../assets/docs/annuals-card-flexible-sizing.png)

**Fold the rest away** (Layout → **List view**) shows only the first few events and puts the rest behind a chevron, with **Events shown** saying how many stand before it - three unless you say otherwise. The rest are not built at all until the chevron is tapped, so a long list behind the fold costs nothing. The chevron sits below the list rather than in it, staying put while the list scrolls under it. Tapping it is a look, not a setting: it is never written to the dashboard, so unfolding a card on your phone does not unfold it for everyone else. List layout only - the [Timeline](../card-timeline/) already has its own **Details** under the axis.

**Minimal (one row, tight edges)** sits directly under *Compact* on that same tab, and is offered while Compact is on. It trims the card's own edges from 16px to 6px and the row's own spacing from 6px to 2px, which is what makes a single row fit a card one grid row tall - the usual edges alone take more than half of it, and a row with an icon needs 42px of the 56. The row is centred in whatever height is left rather than hanging from the top edge. Both trims are for a card showing **one event**: with more, the rest is cut off or has to be scrolled, exactly as before.

## Native Calendar card

Add a **Calendar card** pointed at one or more of the `calendar.annuals_<type>` entities for a native calendar view:

![The per-type calendars](../../../assets/docs/calendars.png)

**Annuals' own `calendar.annuals_*` entities work exactly like any other Home Assistant calendar** - drop them into the native Calendar card, or into any other custom card that supports calendar entities. **Or flip it around:** use Annuals' own dashboard card, and pull in your *existing* calendars (Google, CalDAV, Local Calendar, ...) alongside Annuals' events in the same card - see [External calendars](../card-settings/#external-calendars).
