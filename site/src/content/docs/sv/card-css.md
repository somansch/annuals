---
title: "CSS-variabler"
description: "Formge varje Annuals-kort på en gång."
---

Varje färg, teckenstorlek och teckenstil som kortets redigerare kan ställa in är också en anpassad CSS-egenskap, med en reservkedja som slutar vid Home Assistants egna temavariabler. Det betyder:

- Lämnas ett fält **tomt** i kortets redigerare ärver det från ditt **tema** (eller anpassad CSS) i stället för ett hårdkodat värde.
- Ställs det in i redigeraren ersätter det temat för just det kortet, som vilken annan inställning per kort som helst.

För att formge varje Annuals-kort på en gång ställer du in dem under ett temas `styles`, eller globalt via `card-mod`/anpassad CSS riktad mot `annuals-card`.

**Namngivning.** Varje variabel läses `--annuals-<scope>-<element>-<property>`:

| Del | Värden |
| --- | --- |
| **scope** (område) | `card` (kortet som helhet), `row` (allt i en rad i listan), `timeline` (Timeline-layoutens egna element), `status` (de fyra färger som båda layouterna delar) |
| **element** | fältets eget namn, utskrivet – `full-name-type-name`, `day-separator-label`, `vip-badge` |
| **property** (egenskap) | `color`, `background-color`, `size`, `weight`, `style`, `transform`, `decoration`, `spacing`, `width`, `image`, `opacity`, `repeat` |

## Referens

Där en rad listar ett typsnitts egenskaper tillsammans (`-size` / `-weight` / …) är var och en en egen variabel, t.ex. `--annuals-row-name-size` och `--annuals-row-name-weight`.

Kolumnen **Sedan** läses så här: **3.0.0** – exakt det här namnet har fungerat sedan 3.0.0; **3.0.0 · omdöpt** – variabeln fanns då under ett annat namn, se tabellerna under [Från 3.0.0](#från-300); **3.1.0** – ny, det fanns inget att ställa in före dess. En rad som visar två versioner har två halvor som kom vid olika tillfällen, och raderna för märken är de som ska läsas noga.

### Kort

| Variabel | Påverkar | Faller tillbaka på | Sedan |
| --- | --- | --- | --- |
| `--annuals-card-title-color` | Textfärg för kortets titel | ärvs | 3.0.0 |
| `--annuals-card-title-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` | Typsnitt för kortets titel | `1.2em` / normal | 3.0.0 · omdöpt |
| `--annuals-card-no-events-color` | [Texten när det inte finns några händelser](../card/) | `--secondary-text-color` | 3.1.0 |
| `--annuals-card-no-events-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` | Den textens typsnitt | ärvs / normal | 3.1.0 |
| `--annuals-card-background-color` / `-image` / `-size` / `-repeat` / `-opacity` | Kortets bakgrund | genomskinlig / ingen | 3.0.0 · omdöpt |
| `--annuals-card-nav-label-color` | Perioden i fältet för [kalendernavigering](../card-navigation/#kalendernavigering) | `--primary-text-color` | 3.3.0 |
| `--annuals-card-nav-label-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` | Den periodens typsnitt | `12px` / `500` | 3.3.0 |
| `--annuals-card-nav-button-color` / `-background-color` | Fältets pilar, lägesknappar och kalenderknapp | `--secondary-text-color` / `--secondary-background-color` | 3.3.0 |
| `--annuals-card-nav-button-height` | Höjd, och minsta bredd, för varje knapp i fältet | `26px` | 3.3.0 |
| `--annuals-card-nav-button-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` | Bokstaven på knapparna Dag, Vecka, Månad och År | `11px` / `500` | 3.3.0 |
| `--annuals-card-nav-active-color` / `-background-color` | Det valda läget, och kalenderknappen medan dess väljare har fokus | `--text-primary-color` / `--primary-color` | 3.3.0 |
| `--annuals-card-add-button-color` / `--annuals-card-edit-button-color` / `--annuals-card-delete-button-color` | **+** bredvid titeln och en rads penna och papperskorg ([Lägga till, redigera och ta bort från kortet](../card-navigation/#lägga-till-redigera-och-ta-bort-från-kortet)) | `--secondary-text-color` | 3.3.0 |
| `--annuals-card-add-button-hover-color` / `--annuals-card-edit-button-hover-color` / `--annuals-card-delete-button-hover-color` | Samma tre medan pekaren är över dem eller tangentbordet står på dem | `--primary-color`, `--error-color` för papperskorgen | 3.3.0 |
| `--annuals-card-add-button-size` / `--annuals-card-edit-button-size` / `--annuals-card-delete-button-size` | Hur breda och höga de tre är; tecknet följer med | `28px` för **+**, `26px` för en rads två (`22px` kompakt eller minimalt, `18px` i tidslinjens lista) | 3.3.0 |
| `--annuals-card-search-color` / `-background-color` / `-size` | [Sökfältet](../card-navigation/#sökfält) | `--primary-text-color` / `--secondary-background-color` / `12px` | 3.3.0 |

### Status – gemensam för båda layouterna

| Variabel | Påverkar | Faller tillbaka på | Sedan |
| --- | --- | --- | --- |
| `--annuals-status-accent-color` | Händelser utan särskild status | `--primary-text-color` | 3.0.0 · omdöpt |
| `--annuals-status-today-color` | Dagens händelser | `--error-color` | 3.0.0 · omdöpt |
| `--annuals-status-soon-color` | Händelser inom tröskeln för ”snart” | `--warning-color` | 3.0.0 · omdöpt |
| `--annuals-status-past-color` | Tidigare händelser | `--secondary-text-color` | 3.1.0 |

### Rad – listlayouten

| Variabel | Påverkar | Faller tillbaka på | Sedan |
| --- | --- | --- | --- |
| `--annuals-row-icon-color` | En fast färg för varje rads ikon | radens egen statusfärg | 3.1.0 |
| `--annuals-row-name-color` + typsnitt | [Kolumnen Namn](../card-list/#radkolumner) | ärvs / normal | 3.0.0 · omdöpt |
| `--annuals-row-last-name-color` + typsnitt | Kolumnen Efternamn | ärvs / normal | 3.0.0 · omdöpt |
| `--annuals-row-full-name-color` + typsnitt | Kolumnen Fullständigt namn | ärvs / normal | 3.0.0 · omdöpt |
| `--annuals-row-type-color` + typsnitt | Kolumnen Typ | ärvs / normal | 3.0.0 · omdöpt |
| `--annuals-row-info-name-color` / `--annuals-row-info-type-color` + typsnitt | De två raderna i **Namn + typ** | ärvs / normal | 3.1.0 |
| `--annuals-row-full-name-type-name-color` / `--annuals-row-full-name-type-type-color` + typsnitt | De två raderna i **Fullständigt namn + typ** | ärvs / normal | 3.1.0 |
| `--annuals-row-badge-color` / `--annuals-row-badge-background-color` + typsnitt | Märket med ordningsnumret, text och bakgrund | ärvs / `rgba(128, 128, 128, 0.25)` | 3.0.0 · omdöpt |
| `--annuals-row-when-color` + typsnitt | Kolumnen Nedräkning | ärvs / normal | 3.0.0 · omdöpt |
| `--annuals-row-date-color` + typsnitt | [Kolumnen Datum](../card-settings/#datumformat) | ärvs / normal | 3.0.0 · omdöpt |
| `--annuals-row-custom-text-color` + typsnitt | [Kolumnen Egen text](../card-list/#radkolumner) | ärvs / normal | 3.0.0 · omdöpt |
| `--annuals-row-date-block-weekday-color` / `-day-` / `-month-` + typsnitt | De tre raderna i [Datumblock](../card-list/#radkolumner) | sekundär / primär / sekundär textfärg | 3.1.0 |
| `--annuals-row-accent-bar-color` / `-width` | Kolumnen [Accentstapel](../card-list/#radkolumner) | radens egen färg / `3px` | 3.1.0 |
| `--annuals-row-calendar-color` + typsnitt | Gemensam reserv för de egna fälten hos en [händelse från en extern kalender](../card-settings/#externa-kalendrar) | `--secondary-text-color` | 3.0.0 · omdöpt |
| `--annuals-row-calendar-time-color` / `-location-` / `-description-` + typsnitt | De tre fälten, vart och ett för sig | `--annuals-row-calendar-color` | 3.1.0 |
| `--annuals-row-highlight-past-color` / `-today-` / `-soon-` | Radens ton per status | `--secondary-text-color` / motsvarande statusfärg | 3.0.0 · omdöpt |
| `--annuals-row-vip-badge-color` / `-background-color` | VIP-märket – stjärnan och skivan bakom den | vit / `--error-color` | 3.1.0 / 3.0.0 |
| `--annuals-row-important-badge-color` / `-background-color` | Important-märket – tecken och skiva | vit / `--annuals-status-soon-color` | 3.1.0 / 3.0.0 |
| `--annuals-row-todo-badge-color` / `-background-color` | Nålen för [uppgifter](../card-settings/#uppgifter) – tecken och skiva | `--error-color` / genomskinlig | 3.0.0 / 3.1.0 |
| `--annuals-row-day-separator-color` / `-width` / `-style` | Linjen för [dagavdelaren](../card-list/#dag--vecko--och-månadsavdelare) | `--primary-text-color` / `1px` / prickad | 3.1.0 |
| `--annuals-row-week-separator-…` / `--annuals-row-month-separator-…` | Samma tre, per skala | streckad / heldragen | 3.1.0 |
| `--annuals-row-day-separator-label-color` / `-background-color` + typsnitt | Den linjens [etikett](../card-list/#dag--vecko--och-månadsavdelare) och dess platta | `--primary-text-color` / kortets bakgrund / `0.75em` | 3.1.0 |
| `--annuals-row-week-separator-label-…` / `--annuals-row-month-separator-label-…` | Samma, per skala | som ovan | 3.1.0 |

Tre till skrivs av kortet på varje rad i stället för att läsas från ett tema, och listas bara för att en `card-mod`-regel ska kunna läsa dem: `--annuals-row-resolved-icon-color`, `--annuals-row-resolved-bar-color` och `--annuals-row-resolved-text-color` innehåller det som raden faktiskt kom fram till efter [hela kedjan](../card-design/#radfärger). Att ställa in dem från ett tema har ingen effekt.

### Timeline

| Variabel | Påverkar | Faller tillbaka på | Sedan |
| --- | --- | --- | --- |
| `--annuals-timeline-header-color` + typsnitt | Rubrikmeningen | ärvs / normal | 3.0.0 |
| `--annuals-timeline-tooltip-color` + typsnitt | En punkts verktygstips | `--secondary-text-color` / normal | 3.0.0 |
| `--annuals-timeline-list-color` + typsnitt | Den utfällbara listan Detaljer | ärvs / normal | 3.0.0 |
| `--annuals-timeline-button-color` + typsnitt | Knappen Detaljer / Mer | `--secondary-text-color` / normal | 3.0.0 |
| `--annuals-timeline-line-color` / `-width` / `-style` | Den vågräta axeln | `--divider-color` / `4px` / heldragen | 3.0.0 |
| `--annuals-timeline-divider-color` / `-width` / `-style` | Den lodräta avgränsaren mellan dåtid och framtid | `--divider-color` / `4px` / heldragen | 3.0.0 |
| `--annuals-timeline-vip-badge-color` / `--annuals-timeline-important-badge-color` / `--annuals-timeline-todo-badge-color` | VIP-stjärnan / Important-tecknet / nålen för [uppgifter](../card-settings/#uppgifter), på punkterna och i rubriken och listan Detaljer | `--error-color` / `--annuals-status-soon-color` / `--error-color` | 3.0.0 · omdöpt |

## Från 3.0.0

Varje variabel flyttades till namnschemat, så ett tema som skrevs för 3.0.0 behöver sina Annuals-namn uppdaterade. Inget i ett korts egen konfiguration ändrades och inget kort ser annorlunda ut – bara namnen som ett tema eller en `card-mod`-regel riktar sig mot. Så här ligger du till:

| | |
| --- | --- |
| **83 namn är oförändrade** | varje `--annuals-row-<field>-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing`, plus `--annuals-card-title-color` och de fyra Timeline-variablerna för text och linje. Inget att göra. |
| **40 namn har ändrats** | listade nedan. |
| **125 namn är nya** | markerade *3.1.0* i [referensen](#referens). |

> **Två av dem ändrade betydelse, inte bara stavning.** I 3.0.0 färgade `--annuals-vip-badge-color` och `--annuals-important-badge-color` **skivan** bakom märket, och symbolen på den var alltid vit. I 3.1.0 är de två halvorna separata, och namnet utan `background` är **symbolen**. De två måste därför bli `--annuals-row-vip-badge-background-color` och `--annuals-row-important-badge-background-color` – observera **background** i mitten. Lägger du bara till området `row` färgar du den andra halvan utan att märka det. Märket för uppgifter påverkas inte: dess `-color` har alltid betytt symbolen, och gör det fortfarande.

**Alla 40 namnbyten**

**Statusfärgerna får området `status`**

| 3.0.0 | 3.1.0 |
| --- | --- |
| `--annuals-accent-color` | `--annuals-status-accent-color` |
| `--annuals-soon-color` | `--annuals-status-soon-color` |
| `--annuals-today-color` | `--annuals-status-today-color` |

**Kortets egen titel och bakgrund får området `card`**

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

**Radfälten får området `row` som deras typsnittsegenskaper redan hade**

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

**Tidslinjens märken sätter layouten först, som alla andra tidslinjevariabler**

| 3.0.0 | 3.1.0 |
| --- | --- |
| `--annuals-important-badge-timeline-color` | `--annuals-timeline-important-badge-color` |
| `--annuals-todo-badge-timeline-color` | `--annuals-timeline-todo-badge-color` |
| `--annuals-vip-badge-timeline-color` | `--annuals-timeline-vip-badge-color` |

**De två halvorna av ett märke är nu namngivna efter vad de färgar**

| 3.0.0 | 3.1.0 |
| --- | --- |
| `--annuals-important-badge-color` | `--annuals-row-important-badge-background-color` |
| `--annuals-todo-badge-color` | `--annuals-row-todo-badge-color` |
| `--annuals-vip-badge-color` | `--annuals-row-vip-badge-background-color` |
