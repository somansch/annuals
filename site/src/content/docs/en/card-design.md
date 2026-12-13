---
title: "Colors and animations"
description: "Colors per element, event type and status, and icon animations."
---

## Row colors

Out of the box a row's color says how near its event is: ordinary rows take the **Accent** color, today's rows **Today**, and the next few days **Soon**. Everything below is a chain, each step overriding the one before it, so you can go as far as you want and stop:

1. **The card's own defaults** - what an untouched card renders in.
2. **Design** - the color of each element in a row (Layout → Design): the Icon block, the Accent bar, the name, the type, the countdown, and so on. Set here, it applies to every row.
3. **Event types** - switch on **Design rows by event type** (Layout → Design) and each type overrides Design for its own rows.
4. **Event status** - the **Past events**, **Today** and **Soon** blocks (Layout → Highlight) override both, for the rows in that state.

**Design rows by event type** gives every event type - and every [embedded calendar](../card-settings/#external-calendars), which belongs to its calendar rather than to a shared type - a block of its own, folded to the line that names it. In the List layout each block carries four settings, every one behind its own switch - **Icon**, **Accent bar** and **Whole row**, which lead the block, each with an **i** saying what it paints and each bringing its own colour row up directly beneath it - so the block stays as short as what you actually use:

| Setting | Paints |
| --- | --- |
| **Whole row color** | the row's text, its icon and its accent bar together |
| **Accent bar color** | the [Accent bar](../card-list/#row-columns) column only - listed while that column is in use |
| **Icon color** | the row's leading icon only |
| **Icon animation** | that type's icons - Pulse, Bounce, Shake, Spin or Flash |

The Timeline layout has no row to tint and no bar to color, so its blocks carry **Entry text color** (the header sentence and the event's line in the Details list), **Icon color** (the dot, and the glyphs in the header and Details list) and the same **Icon animation**.

Each color field is empty by default, meaning "this type's own color" - the one the Timeline draws its dots in - and each field's swatch previews that color, so an untouched row already shows what it will render as. Every embedded calendar starts on the color Home Assistant itself stores for that calendar entity, so two calendars are told apart before anything is configured.

**Event status** (Layout → Highlight) is the last word. Three blocks - **Past events**, **Today**, **Soon** - each with a **Background color** (a tint across the whole row), a **Whole text color**, an **Accent bar color**, an **Icon color** and an **Icon animation**. Each of the last four carries a plain on/off switch: off, the setting folds away and the row takes whatever applied before it - the event type's color where *Design rows by event type* is on, the Design default where it is not. Today and Soon start with their colors overridden, which is what makes them stand out; Past overrides nothing, and no status starts with an animation, since every animation starts at *None* and an open field that changes nothing is just a row in the way. The Timeline gets the same blocks, minus *Background color* and *Accent bar color* - it has neither.

## Icon animations

An icon can carry a looping animation - **Pulse**, **Bounce**, **Shake**, **Spin** or **Flash** - and it follows the same chain the colors do, so you can set one for the whole card and then override it where it matters:

1. **Layout → Design → Icon → Animation** sets one animation for every icon on the card.
2. Each **event type** can override it, on its own *Icon animation* row under [Design rows by event type](#row-colors) - as can each [embedded calendar](../card-settings/#external-calendars), under the same row.
3. Each **event status** can override both, on its own *Icon animation* row under Layout → Highlight.

All three apply in the List and Timeline layouts alike. Every step starts at *None*, so nothing animates until you ask for it - handy for making today's or upcoming events stand out at a glance:

![Pulsing icon animation on an upcoming holiday](/annuals/docs/holiday_small_animated.gif)

## Example

Everything the card draws can be set in its editor, element by element: the colors of a row's name, type, badge, date and icon, their font sizes and their bold/italic/underlined/uppercase styles, the tints for past, today and soon, the card's own background, which columns a row is made of and in which order, and the same again for the Timeline, the Agenda and the minimal line. No YAML, no card-mod, no CSS - and what a card does not set follows your Home Assistant theme, so an untouched card fits in by itself.

![Five readings restyled entirely in the editor - a list, an agenda, a minimal row, a Timeline and a Compact line, each with its own colors, fonts, badges and highlights - with the event icons animating](/annuals/docs/annuals-card-presets-custom.gif)

Five readings, the same events, nothing in common but the data. For dressing a whole dashboard at once rather than card by card, every one of those settings is also a [CSS variable](../card-css/).
