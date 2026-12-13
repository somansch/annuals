---
title: "CSS-Variablen"
description: "Alle Annuals-Karten auf einmal gestalten."
---

Jede Farbe, Schriftgröße und jeder Schriftstil, den der Editor der Karte einstellen kann, ist auch eine CSS-Variable (Custom Property), mit einer Kette von Rückfallwerten, die bei den Theme-Variablen von Home Assistant endet. Also:

- Ein im Editor der Karte **leer** gelassenes Feld erbt von deinem **Theme** (oder von eigenem CSS) statt von einem fest eingebauten Wert.
- Setzt du es im Editor, übersteuert das das Theme für diese eine Karte, wie jede andere Einstellung je Karte.

Um alle Annuals-Karten auf einmal zu gestalten, setze diese Variablen unter `styles` eines Themes oder global über `card-mod`/eigenes CSS, das auf `annuals-card` zielt.

**Benennung.** Jede Variable heißt `--annuals-<scope>-<element>-<property>`:

| Teil | Werte |
| --- | --- |
| **scope** | `card` (die Karte als Ganzes), `row` (alles in einer Listenzeile), `timeline` (die eigenen Elemente des Timeline-Layouts), `status` (die vier Farben, die sich beide Layouts teilen) |
| **element** | der eigene Name des Feldes, ausgeschrieben – `full-name-type-name`, `day-separator-label`, `vip-badge` |
| **property** | `color`, `background-color`, `size`, `weight`, `style`, `transform`, `decoration`, `spacing`, `width`, `image`, `opacity`, `repeat` |

## Referenz

Wo eine Zeile die Eigenschaften einer Schrift zusammen aufführt (`-size` / `-weight` / …), ist jede eine eigene Variable, z. B. `--annuals-row-name-size` und `--annuals-row-name-weight`.

Die Spalte **Seit** liest sich so: **3.0.0** – genau dieser Name funktioniert seit 3.0.0; **3.0.0 · umbenannt** – die Variable gab es damals schon unter einem anderen Namen, siehe die Tabellen unter [Umstieg von 3.0.0](#umstieg-von-300); **3.1.0** – neu, vorher gab es nichts einzustellen. Eine Zeile mit zwei Versionen hat zwei Hälften, die zu verschiedenen Zeiten dazukamen; die Badge-Zeilen solltest du genau lesen.

### Karte

| Variable | Betrifft | Rückfallwert | Seit |
| --- | --- | --- | --- |
| `--annuals-card-title-color` | Textfarbe des Kartentitels | geerbt | 3.0.0 |
| `--annuals-card-title-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` | Schrift des Kartentitels | `1.2em` / normal | 3.0.0 · umbenannt |
| `--annuals-card-no-events-color` | Die [Zeile „keine Ereignisse“](../card/) | `--secondary-text-color` | 3.1.0 |
| `--annuals-card-no-events-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` | Schrift dieser Zeile | geerbt / normal | 3.1.0 |
| `--annuals-card-background-color` / `-image` / `-size` / `-repeat` / `-opacity` | Hintergrund der Karte | transparent / keiner | 3.0.0 · umbenannt |
| `--annuals-card-nav-label-color` | Der Zeitraum auf der Leiste der [Kalendernavigation](../card-navigation/#kalendernavigation) | `--primary-text-color` | 3.3.0 |
| `--annuals-card-nav-label-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` | Schrift dieses Zeitraums | `12px` / `500` | 3.3.0 |
| `--annuals-card-nav-button-color` / `-background-color` | Pfeile, Modus-Schaltflächen und Kalender-Schaltfläche der Leiste | `--secondary-text-color` / `--secondary-background-color` | 3.3.0 |
| `--annuals-card-nav-button-height` | Höhe und Mindestbreite jeder Schaltfläche der Leiste | `26px` | 3.3.0 |
| `--annuals-card-nav-button-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` | Der Buchstabe auf den Schaltflächen Tag, Woche, Monat und Jahr | `11px` / `500` | 3.3.0 |
| `--annuals-card-nav-active-color` / `-background-color` | Der gewählte Modus und die Kalender-Schaltfläche, solange ihre Datumsauswahl den Fokus hat | `--text-primary-color` / `--primary-color` | 3.3.0 |
| `--annuals-card-add-button-color` / `--annuals-card-edit-button-color` / `--annuals-card-delete-button-color` | Das **+** neben dem Titel sowie Stift und Papierkorb einer Zeile ([Ereignisse über die Karte hinzufügen, bearbeiten und löschen](../card-navigation/#ereignisse-über-die-karte-hinzufügen-bearbeiten-und-löschen)) | `--secondary-text-color` | 3.3.0 |
| `--annuals-card-add-button-hover-color` / `--annuals-card-edit-button-hover-color` / `--annuals-card-delete-button-hover-color` | Dieselben drei, während der Mauszeiger darüber oder die Tastatur darauf ist | `--primary-color`, `--error-color` beim Papierkorb | 3.3.0 |
| `--annuals-card-add-button-size` / `--annuals-card-edit-button-size` / `--annuals-card-delete-button-size` | Wie breit und hoch diese drei sind; das Zeichen wächst mit | `28px` beim **+**, `26px` bei den beiden einer Zeile (`22px` bei Kompakt oder Minimal, `18px` in der Liste der Timeline) | 3.3.0 |
| `--annuals-card-search-color` / `-background-color` / `-size` | Das [Suchfeld](../card-navigation/#suchfeld) | `--primary-text-color` / `--secondary-background-color` / `12px` | 3.3.0 |

### Status – für beide Layouts gemeinsam

| Variable | Betrifft | Rückfallwert | Seit |
| --- | --- | --- | --- |
| `--annuals-status-accent-color` | Ereignisse ohne besonderen Status | `--primary-text-color` | 3.0.0 · umbenannt |
| `--annuals-status-today-color` | Ereignisse von heute | `--error-color` | 3.0.0 · umbenannt |
| `--annuals-status-soon-color` | Ereignisse innerhalb der Schwelle für „Bald“ | `--warning-color` | 3.0.0 · umbenannt |
| `--annuals-status-past-color` | Vergangene Ereignisse | `--secondary-text-color` | 3.1.0 |

### Zeile – das Listenlayout

| Variable | Betrifft | Rückfallwert | Seit |
| --- | --- | --- | --- |
| `--annuals-row-icon-color` | Eine feste Farbe für jedes Zeilen-Icon | die eigene Statusfarbe der Zeile | 3.1.0 |
| `--annuals-row-name-color` + Schrift | [Spalte Name](../card-list/#zeilenspalten) | geerbt / normal | 3.0.0 · umbenannt |
| `--annuals-row-last-name-color` + Schrift | Spalte Nachname | geerbt / normal | 3.0.0 · umbenannt |
| `--annuals-row-full-name-color` + Schrift | Spalte Vollständiger Name | geerbt / normal | 3.0.0 · umbenannt |
| `--annuals-row-type-color` + Schrift | Spalte Typ | geerbt / normal | 3.0.0 · umbenannt |
| `--annuals-row-info-name-color` / `--annuals-row-info-type-color` + Schriften | Die beiden Zeilen in **Name + Typ** | geerbt / normal | 3.1.0 |
| `--annuals-row-full-name-type-name-color` / `--annuals-row-full-name-type-type-color` + Schriften | Die beiden Zeilen in **Vollständiger Name + Typ** | geerbt / normal | 3.1.0 |
| `--annuals-row-badge-color` / `--annuals-row-badge-background-color` + Schrift | Jubiläums-Badge, Text und Pille | geerbt / `rgba(128, 128, 128, 0.25)` | 3.0.0 · umbenannt |
| `--annuals-row-when-color` + Schrift | Spalte Countdown | geerbt / normal | 3.0.0 · umbenannt |
| `--annuals-row-date-color` + Schrift | [Spalte Datum](../card-settings/#datumsformat) | geerbt / normal | 3.0.0 · umbenannt |
| `--annuals-row-custom-text-color` + Schrift | [Spalte „Freier Text“](../card-list/#zeilenspalten) | geerbt / normal | 3.0.0 · umbenannt |
| `--annuals-row-date-block-weekday-color` / `-day-` / `-month-` + Schriften | Die drei Zeilen des [Datumsblocks](../card-list/#zeilenspalten) | sekundäre / primäre / sekundäre Textfarbe | 3.1.0 |
| `--annuals-row-accent-bar-color` / `-width` | Die Spalte [Akzentbalken](../card-list/#zeilenspalten) | die eigene Farbe der Zeile / `3px` | 3.1.0 |
| `--annuals-row-calendar-color` + Schrift | Gemeinsamer Rückfallwert für die eigenen Felder eines [Ereignisses aus einem externen Kalender](../card-settings/#externe-kalender) | `--secondary-text-color` | 3.0.0 · umbenannt |
| `--annuals-row-calendar-time-color` / `-location-` / `-description-` + Schriften | Diese drei Felder, jedes für sich | `--annuals-row-calendar-color` | 3.1.0 |
| `--annuals-row-highlight-past-color` / `-today-` / `-soon-` | Tönung der Zeile je Status | `--secondary-text-color` / die passende Statusfarbe | 3.0.0 · umbenannt |
| `--annuals-row-vip-badge-color` / `-background-color` | VIP-Badge – der Stern und die Scheibe dahinter | weiß / `--error-color` | 3.1.0 / 3.0.0 |
| `--annuals-row-important-badge-color` / `-background-color` | Important-Badge – Zeichen und Scheibe | weiß / `--annuals-status-soon-color` | 3.1.0 / 3.0.0 |
| `--annuals-row-todo-badge-color` / `-background-color` | [To-do](../card-settings/#to-dos)-Pin – Zeichen und Scheibe | `--error-color` / transparent | 3.0.0 / 3.1.0 |
| `--annuals-row-day-separator-color` / `-width` / `-style` | Die Linie des [Tagestrenners](../card-list/#tages--wochen--und-monatstrenner) | `--primary-text-color` / `1px` / gepunktet | 3.1.0 |
| `--annuals-row-week-separator-…` / `--annuals-row-month-separator-…` | Dieselben drei, je Stufe | gestrichelt / durchgängig | 3.1.0 |
| `--annuals-row-day-separator-label-color` / `-background-color` + Schrift | Die [Beschriftung](../card-list/#tages--wochen--und-monatstrenner) dieser Linie und ihr Schild | `--primary-text-color` / der Hintergrund der Karte / `0.75em` | 3.1.0 |
| `--annuals-row-week-separator-label-…` / `--annuals-row-month-separator-label-…` | Dasselbe, je Stufe | wie oben | 3.1.0 |

Drei weitere schreibt die Karte selbst an jede Zeile, statt sie aus einem Theme zu lesen; sie sind nur aufgeführt, damit eine Regel in `card-mod` sie lesen kann: `--annuals-row-resolved-icon-color`, `--annuals-row-resolved-bar-color` und `--annuals-row-resolved-text-color` enthalten, was sich für diese Zeile nach [der ganzen Kette](../card-design/#zeilenfarben) tatsächlich ergeben hat. Sie in einem Theme zu setzen bewirkt nichts.

### Timeline

| Variable | Betrifft | Rückfallwert | Seit |
| --- | --- | --- | --- |
| `--annuals-timeline-header-color` + Schrift | Satz in der Kopfzeile | geerbt / normal | 3.0.0 |
| `--annuals-timeline-tooltip-color` + Schrift | Tooltip eines Punkts | `--secondary-text-color` / normal | 3.0.0 |
| `--annuals-timeline-list-color` + Schrift | Die aufklappbare Details-Liste | geerbt / normal | 3.0.0 |
| `--annuals-timeline-button-color` + Schrift | Details-/Mehr-Schaltfläche | `--secondary-text-color` / normal | 3.0.0 |
| `--annuals-timeline-line-color` / `-width` / `-style` | Die horizontale Achse | `--divider-color` / `4px` / durchgängig | 3.0.0 |
| `--annuals-timeline-divider-color` / `-width` / `-style` | Die senkrechte Trennlinie zwischen Vergangenheit und Zukunft | `--divider-color` / `4px` / durchgängig | 3.0.0 |
| `--annuals-timeline-vip-badge-color` / `--annuals-timeline-important-badge-color` / `--annuals-timeline-todo-badge-color` | VIP-Stern / Important-Zeichen / [To-do](../card-settings/#to-dos)-Pin, an den Punkten sowie in Kopfzeile und Details-Liste | `--error-color` / `--annuals-status-soon-color` / `--error-color` | 3.0.0 · umbenannt |

## Umstieg von 3.0.0

Alle Variablen folgen jetzt dem Benennungsschema; in einem Theme, das für 3.0.0 geschrieben wurde, musst du die Annuals-Namen also anpassen. An der eigenen Konfiguration einer Karte hat sich nichts geändert, und keine Karte sieht anders aus – nur die Namen, auf die ein Theme oder eine Regel in `card-mod` zielt. Das ist der Stand:

| | |
| --- | --- |
| **83 Namen sind unverändert** | alle `--annuals-row-<field>-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing`, dazu `--annuals-card-title-color` und die vier Text- und Linienvariablen der Timeline. Nichts zu tun. |
| **40 Namen haben sich geändert** | unten aufgeführt. |
| **125 Namen sind neu** | in der [Referenz](#referenz) mit *3.1.0* gekennzeichnet. |

> **Bei zweien hat sich die Bedeutung geändert, nicht nur die Schreibweise.** In 3.0.0 färbten `--annuals-vip-badge-color` und `--annuals-important-badge-color` die **Scheibe** hinter dem Badge, und das Symbol darauf war immer weiß. In 3.1.0 sind beide Hälften getrennt, und der Name ohne `background` ist das **Symbol**. Aus diesen beiden müssen also `--annuals-row-vip-badge-background-color` und `--annuals-row-important-badge-background-color` werden – achte auf das **background** in der Mitte. Ergänzt du nur den Bereich `row`, färbst du unbemerkt die andere Hälfte. Das To-do-Badge ist nicht betroffen: Sein `-color` meinte schon immer das Symbol und tut das weiterhin.

**Alle 40 Umbenennungen**

**Die Statusfarben bekommen den Bereich `status`**

| 3.0.0 | 3.1.0 |
| --- | --- |
| `--annuals-accent-color` | `--annuals-status-accent-color` |
| `--annuals-soon-color` | `--annuals-status-soon-color` |
| `--annuals-today-color` | `--annuals-status-today-color` |

**Titel und Hintergrund der Karte bekommen den Bereich `card`**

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

**Zeilenfelder bekommen den Bereich `row`, den ihre Schrifteigenschaften schon hatten**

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

**Die Badges der Timeline stellen das Layout voran, wie jede andere Timeline-Variable**

| 3.0.0 | 3.1.0 |
| --- | --- |
| `--annuals-important-badge-timeline-color` | `--annuals-timeline-important-badge-color` |
| `--annuals-todo-badge-timeline-color` | `--annuals-timeline-todo-badge-color` |
| `--annuals-vip-badge-timeline-color` | `--annuals-timeline-vip-badge-color` |

**Die beiden Hälften eines Badges heißen jetzt nach dem, was sie färben**

| 3.0.0 | 3.1.0 |
| --- | --- |
| `--annuals-important-badge-color` | `--annuals-row-important-badge-background-color` |
| `--annuals-todo-badge-color` | `--annuals-row-todo-badge-color` |
| `--annuals-vip-badge-color` | `--annuals-row-vip-badge-background-color` |
