---
title: "CSS-variabelen"
description: "Alle Annuals-kaarten in één keer vormgeven."
---

Elke kleur, lettergrootte en lettertypestijl die de editor van de kaart kan instellen, is ook een eigen CSS-eigenschap, met een terugvalketen die eindigt bij de eigen themavariabelen van Home Assistant. Dus:

- Laat je een veld in de editor van de kaart **leeg**, dan neemt het de waarde van je **thema** (of eigen CSS) over in plaats van een vaste waarde.
- Stel je het in de editor in, dan gaat dat voor die ene kaart boven het thema, zoals elke andere instelling per kaart.

Om alle Annuals-kaarten in één keer vorm te geven, stel je deze in onder de `styles` van een thema, of globaal via `card-mod`/eigen CSS gericht op `annuals-card`.

**Naamgeving.** Elke variabele heeft de vorm `--annuals-<scope>-<element>-<property>`:

| Deel | Waarden |
| --- | --- |
| **scope** | `card` (de kaart als geheel), `row` (alles in een rij van de lijst), `timeline` (de eigen elementen van de Timeline-layout), `status` (de vier kleuren die beide layouts delen) |
| **element** | de eigen naam van het veld, voluit geschreven - `full-name-type-name`, `day-separator-label`, `vip-badge` |
| **property** | `color`, `background-color`, `size`, `weight`, `style`, `transform`, `decoration`, `spacing`, `width`, `image`, `opacity`, `repeat` |

## Referentie

Waar een rij de eigenschappen van een lettertype samen noemt (`-size` / `-weight` / …), is elk een eigen variabele, bijv. `--annuals-row-name-size` en `--annuals-row-name-weight`.

De kolom **Sinds** lees je zo: **3.0.0** - precies deze naam werkt sinds 3.0.0; **3.0.0 · hernoemd** - de variabele bestond toen onder een andere naam, zie de tabellen onder [Overstappen vanaf 3.0.0](#overstappen-vanaf-300); **3.1.0** - nieuw, daarvoor was er niets in te stellen. Een rij met twee releases heeft twee helften die op verschillende momenten kwamen, en vooral de badgerijen moet je aandachtig lezen.

### Kaart

| Variabele | Geldt voor | Valt terug op | Sinds |
| --- | --- | --- | --- |
| `--annuals-card-title-color` | Tekstkleur van de kaarttitel | overgenomen | 3.0.0 |
| `--annuals-card-title-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` | Lettertype van de kaarttitel | `1.2em` / normaal | 3.0.0 · hernoemd |
| `--annuals-card-no-events-color` | De [regel "geen evenementen"](../card/) | `--secondary-text-color` | 3.1.0 |
| `--annuals-card-no-events-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` | Lettertype van die regel | overgenomen / normaal | 3.1.0 |
| `--annuals-card-background-color` / `-image` / `-size` / `-repeat` / `-opacity` | Kaartachtergrond | transparant / geen | 3.0.0 · hernoemd |
| `--annuals-card-nav-label-color` | De periode op de balk van de [kalendernavigatie](../card-navigation/#kalendernavigatie) | `--primary-text-color` | 3.3.0 |
| `--annuals-card-nav-label-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` | Lettertype van die periode | `12px` / `500` | 3.3.0 |
| `--annuals-card-nav-button-color` / `-background-color` | De pijlen, modusknoppen en kalenderknop van de balk | `--secondary-text-color` / `--secondary-background-color` | 3.3.0 |
| `--annuals-card-nav-button-height` | Hoogte, en minimale breedte, van elke knop op de balk | `26px` | 3.3.0 |
| `--annuals-card-nav-button-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` | De letter op de knoppen Dag, Week, Maand en Jaar | `11px` / `500` | 3.3.0 |
| `--annuals-card-nav-active-color` / `-background-color` | De geselecteerde modus, en de kalenderknop zolang de kiezer ervan de focus heeft | `--text-primary-color` / `--primary-color` | 3.3.0 |
| `--annuals-card-add-button-color` / `--annuals-card-edit-button-color` / `--annuals-card-delete-button-color` | De **+** naast de titel en het potlood en de prullenbak van een rij ([Toevoegen, bewerken en verwijderen vanaf de kaart](../card-navigation/#toevoegen-bewerken-en-verwijderen-vanaf-de-kaart)) | `--secondary-text-color` | 3.3.0 |
| `--annuals-card-add-button-hover-color` / `--annuals-card-edit-button-hover-color` / `--annuals-card-delete-button-hover-color` | Dezelfde drie zolang de aanwijzer of het toetsenbord erop staat | `--primary-color`, `--error-color` voor de prullenbak | 3.3.0 |
| `--annuals-card-add-button-size` / `--annuals-card-edit-button-size` / `--annuals-card-delete-button-size` | Hoe breed en hoog die drie zijn; het teken volgt | `28px` voor de **+**, `26px` voor de twee van een rij (`22px` compact of minimaal, `18px` in de lijst van de Timeline) | 3.3.0 |
| `--annuals-card-search-color` / `-background-color` / `-size` | Het [zoekveld](../card-navigation/#zoekveld) | `--primary-text-color` / `--secondary-background-color` / `12px` | 3.3.0 |

### Status - gedeeld door beide layouts

| Variabele | Geldt voor | Valt terug op | Sinds |
| --- | --- | --- | --- |
| `--annuals-status-accent-color` | Evenementen zonder bijzondere status | `--primary-text-color` | 3.0.0 · hernoemd |
| `--annuals-status-today-color` | Evenementen van vandaag | `--error-color` | 3.0.0 · hernoemd |
| `--annuals-status-soon-color` | Evenementen binnen de drempel voor "binnenkort" | `--warning-color` | 3.0.0 · hernoemd |
| `--annuals-status-past-color` | Voorbije evenementen | `--secondary-text-color` | 3.1.0 |

### Rij - de lijstlayout

| Variabele | Geldt voor | Valt terug op | Sinds |
| --- | --- | --- | --- |
| `--annuals-row-icon-color` | Eén vaste kleur voor elk rij-icoon | de eigen statuskleur van de rij | 3.1.0 |
| `--annuals-row-name-color` + lettertype | [Kolom Naam](../card-list/#rijkolommen) | overgenomen / normaal | 3.0.0 · hernoemd |
| `--annuals-row-last-name-color` + lettertype | Kolom Achternaam | overgenomen / normaal | 3.0.0 · hernoemd |
| `--annuals-row-full-name-color` + lettertype | Kolom Volledige naam | overgenomen / normaal | 3.0.0 · hernoemd |
| `--annuals-row-type-color` + lettertype | Kolom Type | overgenomen / normaal | 3.0.0 · hernoemd |
| `--annuals-row-info-name-color` / `--annuals-row-info-type-color` + lettertypen | De twee regels in **Naam + type** | overgenomen / normaal | 3.1.0 |
| `--annuals-row-full-name-type-name-color` / `--annuals-row-full-name-type-type-color` + lettertypen | De twee regels in **Volledige naam + type** | overgenomen / normaal | 3.1.0 |
| `--annuals-row-badge-color` / `--annuals-row-badge-background-color` + lettertype | Jubileum-badge, tekst en pil | overgenomen / `rgba(128, 128, 128, 0.25)` | 3.0.0 · hernoemd |
| `--annuals-row-when-color` + lettertype | Kolom Aftellen | overgenomen / normaal | 3.0.0 · hernoemd |
| `--annuals-row-date-color` + lettertype | [Kolom Datum](../card-settings/#datumnotatie) | overgenomen / normaal | 3.0.0 · hernoemd |
| `--annuals-row-custom-text-color` + lettertype | [Kolom Eigen tekst](../card-list/#rijkolommen) | overgenomen / normaal | 3.0.0 · hernoemd |
| `--annuals-row-date-block-weekday-color` / `-day-` / `-month-` + lettertypen | De drie regels van het [Datumblok](../card-list/#rijkolommen) | secundaire / primaire / secundaire tekstkleur | 3.1.0 |
| `--annuals-row-accent-bar-color` / `-width` | De kolom [Accentbalk](../card-list/#rijkolommen) | de eigen kleur van de rij / `3px` | 3.1.0 |
| `--annuals-row-calendar-color` + lettertype | Gedeelde terugvalwaarde voor de eigen velden van een [extern kalenderevenement](../card-settings/#externe-kalenders) | `--secondary-text-color` | 3.0.0 · hernoemd |
| `--annuals-row-calendar-time-color` / `-location-` / `-description-` + lettertypen | Die drie velden, elk apart | `--annuals-row-calendar-color` | 3.1.0 |
| `--annuals-row-highlight-past-color` / `-today-` / `-soon-` | Tint van de rij per status | `--secondary-text-color` / de bijbehorende statuskleur | 3.0.0 · hernoemd |
| `--annuals-row-vip-badge-color` / `-background-color` | VIP-badge - de ster, en de schijf erachter | wit / `--error-color` | 3.1.0 / 3.0.0 |
| `--annuals-row-important-badge-color` / `-background-color` | Important-badge - teken en schijf | wit / `--annuals-status-soon-color` | 3.1.0 / 3.0.0 |
| `--annuals-row-todo-badge-color` / `-background-color` | Pin voor [taken](../card-settings/#taken) - teken en schijf | `--error-color` / transparant | 3.0.0 / 3.1.0 |
| `--annuals-row-day-separator-color` / `-width` / `-style` | De lijn van de [dagscheiding](../card-list/#dag--week--en-maandscheidingen) | `--primary-text-color` / `1px` / gestippeld | 3.1.0 |
| `--annuals-row-week-separator-…` / `--annuals-row-month-separator-…` | Dezelfde drie, per schaal | gestreept / doorlopend | 3.1.0 |
| `--annuals-row-day-separator-label-color` / `-background-color` + lettertype | Het [label](../card-list/#dag--week--en-maandscheidingen) van die lijn en het vlak erachter | `--primary-text-color` / de kaartachtergrond / `0.75em` | 3.1.0 |
| `--annuals-row-week-separator-label-…` / `--annuals-row-month-separator-label-…` | Hetzelfde, per schaal | zoals hierboven | 3.1.0 |

Nog drie worden door de kaart op elke rij geschreven in plaats van uit een thema gelezen, en staan hier alleen zodat een `card-mod`-regel ze kan lezen: `--annuals-row-resolved-icon-color`, `--annuals-row-resolved-bar-color` en `--annuals-row-resolved-text-color` bevatten wat die rij na [de hele keten](../card-design/#rijkleuren) werkelijk kreeg. Ze vanuit een thema instellen heeft geen effect.

### Timeline

| Variabele | Geldt voor | Valt terug op | Sinds |
| --- | --- | --- | --- |
| `--annuals-timeline-header-color` + lettertype | Kopzin | overgenomen / normaal | 3.0.0 |
| `--annuals-timeline-tooltip-color` + lettertype | Tooltip van een punt | `--secondary-text-color` / normaal | 3.0.0 |
| `--annuals-timeline-list-color` + lettertype | De uitklapbare Details-lijst | overgenomen / normaal | 3.0.0 |
| `--annuals-timeline-button-color` + lettertype | Details-/Meer-knop | `--secondary-text-color` / normaal | 3.0.0 |
| `--annuals-timeline-line-color` / `-width` / `-style` | De horizontale as | `--divider-color` / `4px` / doorlopend | 3.0.0 |
| `--annuals-timeline-divider-color` / `-width` / `-style` | De verticale scheidingslijn tussen verleden en toekomst | `--divider-color` / `4px` / doorlopend | 3.0.0 |
| `--annuals-timeline-vip-badge-color` / `--annuals-timeline-important-badge-color` / `--annuals-timeline-todo-badge-color` | VIP-ster / Important-teken / pin voor [taken](../card-settings/#taken), op de punten en in de kop en de Details-lijst | `--error-color` / `--annuals-status-soon-color` / `--error-color` | 3.0.0 · hernoemd |

## Overstappen vanaf 3.0.0

Elke variabele is overgegaan op het naamgevingsschema, dus in een thema dat voor 3.0.0 is geschreven, moeten de Annuals-namen worden bijgewerkt. Aan de eigen configuratie van een kaart is niets veranderd en geen kaart ziet er anders uit - alleen de namen waarop een thema of `card-mod`-regel zich richt. Waar je staat:

| | |
| --- | --- |
| **83 namen zijn ongewijzigd** | elke `--annuals-row-<field>-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing`, plus `--annuals-card-title-color` en de vier tekst- en lijnvariabelen van de Timeline. Niets te doen. |
| **40 namen zijn veranderd** | hieronder vermeld. |
| **125 namen zijn nieuw** | gemarkeerd met *3.1.0* in de [referentie](#referentie). |

> **Bij twee ervan is de betekenis veranderd, niet alleen de schrijfwijze.** In 3.0.0 kleurden `--annuals-vip-badge-color` en `--annuals-important-badge-color` de **schijf** achter de badge, en het symbool erop was altijd wit. In 3.1.0 zijn beide helften gescheiden, en de naam zonder `background` is het **symbool**. Deze twee moeten dus `--annuals-row-vip-badge-background-color` en `--annuals-row-important-badge-background-color` worden - let op **background** in het midden. Voeg je alleen de scope `row` toe, dan kleur je ongemerkt de andere helft. De taakbadge valt hierbuiten: haar `-color` betekende altijd al het symbool, en dat is nog steeds zo.

**Alle 40 hernoemingen**

**De statuskleuren krijgen een scope `status`**

| 3.0.0 | 3.1.0 |
| --- | --- |
| `--annuals-accent-color` | `--annuals-status-accent-color` |
| `--annuals-soon-color` | `--annuals-status-soon-color` |
| `--annuals-today-color` | `--annuals-status-today-color` |

**De eigen titel en achtergrond van de kaart krijgen een scope `card`**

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

**Rijvelden krijgen de scope `row` die hun lettertype-eigenschappen al hadden**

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

**De badges van de Timeline zetten de layout voorop, zoals elke andere Timeline-variabele**

| 3.0.0 | 3.1.0 |
| --- | --- |
| `--annuals-important-badge-timeline-color` | `--annuals-timeline-important-badge-color` |
| `--annuals-todo-badge-timeline-color` | `--annuals-timeline-todo-badge-color` |
| `--annuals-vip-badge-timeline-color` | `--annuals-timeline-vip-badge-color` |

**De twee helften van een badge heten nu naar wat ze kleuren**

| 3.0.0 | 3.1.0 |
| --- | --- |
| `--annuals-important-badge-color` | `--annuals-row-important-badge-background-color` |
| `--annuals-todo-badge-color` | `--annuals-row-todo-badge-color` |
| `--annuals-vip-badge-color` | `--annuals-row-vip-badge-background-color` |
