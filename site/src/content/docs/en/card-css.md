---
title: "CSS variables"
description: "Theming every Annuals card at once."
---

Every color, font size and font style the card's editor can set is also a CSS custom property, with a fallback chain ending at Home Assistant's own theme variables. So:

- Leaving a field **empty** in the card's editor lets it inherit from your **theme** (or any custom CSS) instead of a hardcoded value.
- Setting it in the editor overrides the theme for that one card, like any other per-card setting.

To theme every Annuals card at once, set these under a theme's `styles`, or globally via `card-mod`/custom CSS targeting `annuals-card`.

**Naming.** Every variable reads `--annuals-<scope>-<element>-<property>`:

| Part | Values |
| --- | --- |
| **scope** | `card` (the card as a whole), `row` (anything in a List row), `timeline` (the Timeline layout's own elements), `status` (the four colors both layouts share) |
| **element** | the field's own name, spelled out - `full-name-type-name`, `day-separator-label`, `vip-badge` |
| **property** | `color`, `background-color`, `size`, `weight`, `style`, `transform`, `decoration`, `spacing`, `width`, `image`, `opacity`, `repeat` |

## Reference

Where a row lists a font's properties together (`-size` / `-weight` / …), each is a variable of its own, e.g. `--annuals-row-name-size` and `--annuals-row-name-weight`.

The **Since** column reads: **3.0.0** - this exact name has worked since 3.0.0; **3.0.0 · renamed** - the variable existed then under a different name, see the tables under [Coming from 3.0.0](#coming-from-300); **3.1.0** - new, there was nothing to set before. A row showing two releases has two halves that arrived at different times, and the badge rows are the ones to read carefully.

### Card

| Variable | Affects | Falls back to | Since |
| --- | --- | --- | --- |
| `--annuals-card-title-color` | Card title text color | inherit | 3.0.0 |
| `--annuals-card-title-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` | Card title font | `1.2em` / normal | 3.0.0 · renamed |
| `--annuals-card-no-events-color` | The ["no events" line](../card/) | `--secondary-text-color` | 3.1.0 |
| `--annuals-card-no-events-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` | That line's font | inherit / normal | 3.1.0 |
| `--annuals-card-background-color` / `-image` / `-size` / `-repeat` / `-opacity` | Card background | transparent / none | 3.0.0 · renamed |
| `--annuals-card-nav-label-color` | The period on the [calendar navigation](../card-navigation/#calendar-navigation) bar | `--primary-text-color` | 3.3.0 |
| `--annuals-card-nav-label-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` | That period's font | `12px` / `500` | 3.3.0 |
| `--annuals-card-nav-button-color` / `-background-color` | The bar's arrows, mode buttons and calendar button | `--secondary-text-color` / `--secondary-background-color` | 3.3.0 |
| `--annuals-card-nav-button-height` | Height, and least width, of every button on the bar | `26px` | 3.3.0 |
| `--annuals-card-nav-button-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` | The letter on the Day, Week, Month and Year buttons | `11px` / `500` | 3.3.0 |
| `--annuals-card-nav-active-color` / `-background-color` | The selected mode, and the calendar button while its picker has the focus | `--text-primary-color` / `--primary-color` | 3.3.0 |
| `--annuals-card-add-button-color` / `--annuals-card-edit-button-color` / `--annuals-card-delete-button-color` | The **+** beside the title and a row's pencil and trash can ([Adding, editing and deleting from the card](../card-navigation/#adding-editing-and-deleting-from-the-card)) | `--secondary-text-color` | 3.3.0 |
| `--annuals-card-add-button-hover-color` / `--annuals-card-edit-button-hover-color` / `--annuals-card-delete-button-hover-color` | The same three while the pointer is over them or the keyboard is on them | `--primary-color`, `--error-color` for the trash can | 3.3.0 |
| `--annuals-card-add-button-size` / `--annuals-card-edit-button-size` / `--annuals-card-delete-button-size` | How wide and high those three are; the glyph follows | `28px` for the **+**, `26px` for a row's two (`22px` compact or minimal, `18px` in the timeline's list) | 3.3.0 |
| `--annuals-card-search-color` / `-background-color` / `-size` | The [search field](../card-navigation/#search-field) | `--primary-text-color` / `--secondary-background-color` / `12px` | 3.3.0 |

### Status - shared by both layouts

| Variable | Affects | Falls back to | Since |
| --- | --- | --- | --- |
| `--annuals-status-accent-color` | Events with no special status | `--primary-text-color` | 3.0.0 · renamed |
| `--annuals-status-today-color` | Today's events | `--error-color` | 3.0.0 · renamed |
| `--annuals-status-soon-color` | Events within the "soon" threshold | `--warning-color` | 3.0.0 · renamed |
| `--annuals-status-past-color` | Past events | `--secondary-text-color` | 3.1.0 |

### Row - the List layout

| Variable | Affects | Falls back to | Since |
| --- | --- | --- | --- |
| `--annuals-row-icon-color` | One fixed color for every row icon | the row's own status color | 3.1.0 |
| `--annuals-row-name-color` + font | [Name column](../card-list/#row-columns) | inherit / normal | 3.0.0 · renamed |
| `--annuals-row-last-name-color` + font | Last name column | inherit / normal | 3.0.0 · renamed |
| `--annuals-row-full-name-color` + font | Full name column | inherit / normal | 3.0.0 · renamed |
| `--annuals-row-type-color` + font | Type column | inherit / normal | 3.0.0 · renamed |
| `--annuals-row-info-name-color` / `--annuals-row-info-type-color` + fonts | The two lines inside **Name + Type** | inherit / normal | 3.1.0 |
| `--annuals-row-full-name-type-name-color` / `--annuals-row-full-name-type-type-color` + fonts | The two lines inside **Full name + Type** | inherit / normal | 3.1.0 |
| `--annuals-row-badge-color` / `--annuals-row-badge-background-color` + font | Occurrence badge, text and pill | inherit / `rgba(128, 128, 128, 0.25)` | 3.0.0 · renamed |
| `--annuals-row-when-color` + font | Countdown column | inherit / normal | 3.0.0 · renamed |
| `--annuals-row-date-color` + font | [Date column](../card-settings/#date-format) | inherit / normal | 3.0.0 · renamed |
| `--annuals-row-custom-text-color` + font | [Custom text column](../card-list/#row-columns) | inherit / normal | 3.0.0 · renamed |
| `--annuals-row-date-block-weekday-color` / `-day-` / `-month-` + fonts | The [Date block](../card-list/#row-columns)'s three lines | secondary / primary / secondary text color | 3.1.0 |
| `--annuals-row-accent-bar-color` / `-width` | The [Accent bar](../card-list/#row-columns) column | the row's own color / `3px` | 3.1.0 |
| `--annuals-row-calendar-color` + font | Shared fallback for an [external calendar event](../card-settings/#external-calendars)'s own fields | `--secondary-text-color` | 3.0.0 · renamed |
| `--annuals-row-calendar-time-color` / `-location-` / `-description-` + fonts | Those three fields, each on its own | `--annuals-row-calendar-color` | 3.1.0 |
| `--annuals-row-highlight-past-color` / `-today-` / `-soon-` | Row tint per status | `--secondary-text-color` / the matching status color | 3.0.0 · renamed |
| `--annuals-row-vip-badge-color` / `-background-color` | VIP badge - the star, and the disc behind it | white / `--error-color` | 3.1.0 / 3.0.0 |
| `--annuals-row-important-badge-color` / `-background-color` | Important badge - glyph and disc | white / `--annuals-status-soon-color` | 3.1.0 / 3.0.0 |
| `--annuals-row-todo-badge-color` / `-background-color` | [To-do](../card-settings/#to-dos) pin - glyph and disc | `--error-color` / transparent | 3.0.0 / 3.1.0 |
| `--annuals-row-day-separator-color` / `-width` / `-style` | The [day separator](../card-list/#day-week-and-month-separators) line | `--primary-text-color` / `1px` / dotted | 3.1.0 |
| `--annuals-row-week-separator-…` / `--annuals-row-month-separator-…` | The same three, per scale | dashed / solid | 3.1.0 |
| `--annuals-row-day-separator-label-color` / `-background-color` + font | That line's [label](../card-list/#day-week-and-month-separators) and its plate | `--primary-text-color` / the card background / `0.75em` | 3.1.0 |
| `--annuals-row-week-separator-label-…` / `--annuals-row-month-separator-label-…` | The same, per scale | as above | 3.1.0 |

Three more are written by the card onto each row rather than read from a theme, and are listed only so a `card-mod` rule can read them: `--annuals-row-resolved-icon-color`, `--annuals-row-resolved-bar-color` and `--annuals-row-resolved-text-color` hold what that row actually resolved to after [the whole chain](../card-design/#row-colors). Setting them from a theme has no effect.

### Timeline

| Variable | Affects | Falls back to | Since |
| --- | --- | --- | --- |
| `--annuals-timeline-header-color` + font | Header sentence | inherit / normal | 3.0.0 |
| `--annuals-timeline-tooltip-color` + font | A dot's tooltip | `--secondary-text-color` / normal | 3.0.0 |
| `--annuals-timeline-list-color` + font | The expandable Details list | inherit / normal | 3.0.0 |
| `--annuals-timeline-button-color` + font | Details / More button | `--secondary-text-color` / normal | 3.0.0 |
| `--annuals-timeline-line-color` / `-width` / `-style` | The horizontal axis | `--divider-color` / `4px` / solid | 3.0.0 |
| `--annuals-timeline-divider-color` / `-width` / `-style` | The vertical past/future divider | `--divider-color` / `4px` / solid | 3.0.0 |
| `--annuals-timeline-vip-badge-color` / `--annuals-timeline-important-badge-color` / `--annuals-timeline-todo-badge-color` | VIP star / Important glyph / [to-do](../card-settings/#to-dos) pin, on the dots and in the header and Details list | `--error-color` / `--annuals-status-soon-color` / `--error-color` | 3.0.0 · renamed |

## Coming from 3.0.0

Every variable moved to the naming scheme, so a theme written against 3.0.0 needs its Annuals names updated. Nothing about a card's own configuration changed and no card looks different - only the names a theme or `card-mod` rule targets. Where you stand:

| | |
| --- | --- |
| **83 names are unchanged** | every `--annuals-row-<field>-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing`, plus `--annuals-card-title-color` and the four Timeline text and line variables. Nothing to do. |
| **40 names changed** | listed below. |
| **125 names are new** | marked *3.1.0* in the [reference](#reference). |

> **Two of them changed meaning, not just spelling.** In 3.0.0, `--annuals-vip-badge-color` and `--annuals-important-badge-color` painted the **disc** behind the badge, and the symbol on it was always white. In 3.1.0 both halves are separate, and the name without `background` is the **symbol**. So these two must become `--annuals-row-vip-badge-background-color` and `--annuals-row-important-badge-background-color` - note the **background** in the middle. Simply adding the `row` scope would leave you coloring the other half without noticing. The to-do badge is unaffected: its `-color` always meant the symbol, and still does.

**All 40 renames**

**The status colors gain a `status` scope**

| 3.0.0 | 3.1.0 |
| --- | --- |
| `--annuals-accent-color` | `--annuals-status-accent-color` |
| `--annuals-soon-color` | `--annuals-status-soon-color` |
| `--annuals-today-color` | `--annuals-status-today-color` |

**The card's own title and background gain a `card` scope**

| 3.0.0 | 3.1.0 |
| --- | --- |
| `--annuals-bg-color` | `--annuals-card-background-color` |
| `--annuals-bg-image` | `--annuals-card-background-image` |
| `--annuals-bg-opacity` | `--annuals-card-background-opacity` |
| `--annuals-bg-repeat` | `--annuals-card-background-repeat` |
| `--annuals-bg-size` | `--annuals-card-background-size` |
| `--annuals-title-decoration` | `--annuals-card-title-decoration` |
| `--annuals-title-size` | `--annuals-card-title-size` |
| `--annuals-title-spacing` | `--annuals-card-title-spacing` |
| `--annuals-title-style` | `--annuals-card-title-style` |
| `--annuals-title-transform` | `--annuals-card-title-transform` |
| `--annuals-title-weight` | `--annuals-card-title-weight` |

**Row fields gain the `row` scope their font properties already had**

| 3.0.0 | 3.1.0 |
| --- | --- |
| `--annuals-badge-bg-color` | `--annuals-row-badge-background-color` |
| `--annuals-badge-color` | `--annuals-row-badge-color` |
| `--annuals-calendar-color` | `--annuals-row-calendar-color` |
| `--annuals-date-color` | `--annuals-row-date-color` |
| `--annuals-full-name-color` | `--annuals-row-full-name-color` |
| `--annuals-highlight-past-color` | `--annuals-row-highlight-past-color` |
| `--annuals-highlight-soon-color` | `--annuals-row-highlight-soon-color` |
| `--annuals-highlight-today-color` | `--annuals-row-highlight-today-color` |
| `--annuals-last-name-color` | `--annuals-row-last-name-color` |
| `--annuals-name-color` | `--annuals-row-name-color` |
| `--annuals-row-template` | `--annuals-row-grid-template` |
| `--annuals-row-text-decoration` | `--annuals-row-custom-text-decoration` |
| `--annuals-row-text-size` | `--annuals-row-custom-text-size` |
| `--annuals-row-text-spacing` | `--annuals-row-custom-text-spacing` |
| `--annuals-row-text-style` | `--annuals-row-custom-text-style` |
| `--annuals-row-text-transform` | `--annuals-row-custom-text-transform` |
| `--annuals-row-text-weight` | `--annuals-row-custom-text-weight` |
| `--annuals-text-color` | `--annuals-row-custom-text-color` |
| `--annuals-type-color` | `--annuals-row-type-color` |
| `--annuals-when-color` | `--annuals-row-when-color` |

**The Timeline's badges put the layout in front, like every other timeline variable**

| 3.0.0 | 3.1.0 |
| --- | --- |
| `--annuals-important-badge-timeline-color` | `--annuals-timeline-important-badge-color` |
| `--annuals-todo-badge-timeline-color` | `--annuals-timeline-todo-badge-color` |
| `--annuals-vip-badge-timeline-color` | `--annuals-timeline-vip-badge-color` |

**The two halves of a badge are now named for what they paint**

| 3.0.0 | 3.1.0 |
| --- | --- |
| `--annuals-important-badge-color` | `--annuals-row-important-badge-background-color` |
| `--annuals-todo-badge-color` | `--annuals-row-todo-badge-color` |
| `--annuals-vip-badge-color` | `--annuals-row-vip-badge-background-color` |
