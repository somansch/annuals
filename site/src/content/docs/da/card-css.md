---
title: "CSS-variabler"
description: "Giv alle Annuals-kort et tema på én gang."
---

Hver farve, skriftstørrelse og skriftstil, som kortets editor kan indstille, er også en brugerdefineret CSS-egenskab med en kæde af reserveværdier, der ender ved Home Assistants egne temavariabler. Altså:

- Lader du et felt stå **tomt** i kortets editor, arver det fra dit **tema** (eller din egen CSS) i stedet for en fast indbygget værdi.
- Sætter du det i editoren, tilsidesætter det temaet for netop det kort, som enhver anden indstilling pr. kort.

For at give alle Annuals-kort et tema på én gang sætter du disse under et temas `styles` eller globalt via `card-mod`/egen CSS rettet mod `annuals-card`.

**Navngivning.** Hver variabel er opbygget som `--annuals-<scope>-<element>-<property>`:

| Del | Værdier |
| --- | --- |
| **scope** | `card` (kortet som helhed), `row` (alt i en række i listen), `timeline` (Timeline-layoutets egne elementer), `status` (de fire farver, begge layouts deler) |
| **element** | feltets eget navn, skrevet helt ud – `full-name-type-name`, `day-separator-label`, `vip-badge` |
| **property** | `color`, `background-color`, `size`, `weight`, `style`, `transform`, `decoration`, `spacing`, `width`, `image`, `opacity`, `repeat` |

## Reference

Hvor en række angiver en skrifttypes egenskaber samlet (`-size` / `-weight` / …), er hver af dem en variabel for sig, f.eks. `--annuals-row-name-size` og `--annuals-row-name-weight`.

Kolonnen **Siden** læses sådan: **3.0.0** – præcis dette navn har virket siden 3.0.0; **3.0.0 · omdøbt** – variablen fandtes dengang under et andet navn, se tabellerne under [Hvis du kommer fra 3.0.0](#hvis-du-kommer-fra-300); **3.1.0** – ny, der var intet at sætte før. En række med to udgivelser har to halvdele, der kom på forskellige tidspunkter, og det er rækkerne med badges, der skal læses omhyggeligt.

### Kort

| Variabel | Påvirker | Falder tilbage til | Siden |
| --- | --- | --- | --- |
| `--annuals-card-title-color` | Korttitlens tekstfarve | arves | 3.0.0 |
| `--annuals-card-title-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` | Korttitlens skrifttype | `1.2em` / normal | 3.0.0 · omdøbt |
| `--annuals-card-no-events-color` | [Linjen "ingen begivenheder"](../card/) | `--secondary-text-color` | 3.1.0 |
| `--annuals-card-no-events-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` | Den linjes skrifttype | arves / normal | 3.1.0 |
| `--annuals-card-background-color` / `-image` / `-size` / `-repeat` / `-opacity` | Kortets baggrund | gennemsigtig / ingen | 3.0.0 · omdøbt |
| `--annuals-card-nav-label-color` | Perioden på linjen med [kalendernavigation](../card-navigation/#kalendernavigation) | `--primary-text-color` | 3.3.0 |
| `--annuals-card-nav-label-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` | Den periodes skrifttype | `12px` / `500` | 3.3.0 |
| `--annuals-card-nav-button-color` / `-background-color` | Linjens pile, tilstandsknapper og kalenderknap | `--secondary-text-color` / `--secondary-background-color` | 3.3.0 |
| `--annuals-card-nav-button-height` | Højde og mindste bredde på hver knap på linjen | `26px` | 3.3.0 |
| `--annuals-card-nav-button-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` | Bogstavet på knapperne Dag, Uge, Måned og År | `11px` / `500` | 3.3.0 |
| `--annuals-card-nav-active-color` / `-background-color` | Den valgte tilstand, og kalenderknappen mens dens vælger har fokus | `--text-primary-color` / `--primary-color` | 3.3.0 |
| `--annuals-card-add-button-color` / `--annuals-card-edit-button-color` / `--annuals-card-delete-button-color` | **+** ved siden af titlen og en rækkes blyant og papirkurv ([Tilføj, rediger og slet fra kortet](../card-navigation/#tilføj-rediger-og-slet-fra-kortet)) | `--secondary-text-color` | 3.3.0 |
| `--annuals-card-add-button-hover-color` / `--annuals-card-edit-button-hover-color` / `--annuals-card-delete-button-hover-color` | De samme tre, mens markøren er over dem eller tastaturet står på dem | `--primary-color`, `--error-color` for papirkurven | 3.3.0 |
| `--annuals-card-add-button-size` / `--annuals-card-edit-button-size` / `--annuals-card-delete-button-size` | Hvor brede og høje de tre er; tegnet følger med | `28px` for **+**, `26px` for rækkens to (`22px` kompakt eller minimal, `18px` i Timelines liste) | 3.3.0 |
| `--annuals-card-search-color` / `-background-color` / `-size` | [Søgefeltet](../card-navigation/#søgefelt) | `--primary-text-color` / `--secondary-background-color` / `12px` | 3.3.0 |

### Status – fælles for begge layouts

| Variabel | Påvirker | Falder tilbage til | Siden |
| --- | --- | --- | --- |
| `--annuals-status-accent-color` | Begivenheder uden særlig status | `--primary-text-color` | 3.0.0 · omdøbt |
| `--annuals-status-today-color` | Dagens begivenheder | `--error-color` | 3.0.0 · omdøbt |
| `--annuals-status-soon-color` | Begivenheder inden for tærsklen "snart" | `--warning-color` | 3.0.0 · omdøbt |
| `--annuals-status-past-color` | Tidligere begivenheder | `--secondary-text-color` | 3.1.0 |

### Række – listelayoutet

| Variabel | Påvirker | Falder tilbage til | Siden |
| --- | --- | --- | --- |
| `--annuals-row-icon-color` | Én fast farve til hver rækkes ikon | rækkens egen statusfarve | 3.1.0 |
| `--annuals-row-name-color` + skrifttype | [Kolonnen Navn](../card-list/#rækkekolonner) | arves / normal | 3.0.0 · omdøbt |
| `--annuals-row-last-name-color` + skrifttype | Kolonnen Efternavn | arves / normal | 3.0.0 · omdøbt |
| `--annuals-row-full-name-color` + skrifttype | Kolonnen Fuldt navn | arves / normal | 3.0.0 · omdøbt |
| `--annuals-row-type-color` + skrifttype | Kolonnen Type | arves / normal | 3.0.0 · omdøbt |
| `--annuals-row-info-name-color` / `--annuals-row-info-type-color` + skrifttyper | De to linjer i **Navn + type** | arves / normal | 3.1.0 |
| `--annuals-row-full-name-type-name-color` / `--annuals-row-full-name-type-type-color` + skrifttyper | De to linjer i **Fuldt navn + type** | arves / normal | 3.1.0 |
| `--annuals-row-badge-color` / `--annuals-row-badge-background-color` + skrifttype | Jubilæumsbadget, tekst og pille | arves / `rgba(128, 128, 128, 0.25)` | 3.0.0 · omdøbt |
| `--annuals-row-when-color` + skrifttype | Kolonnen Nedtælling | arves / normal | 3.0.0 · omdøbt |
| `--annuals-row-date-color` + skrifttype | [Kolonnen Dato](../card-settings/#datoformat) | arves / normal | 3.0.0 · omdøbt |
| `--annuals-row-custom-text-color` + skrifttype | [Kolonnen Brugerdefineret tekst](../card-list/#rækkekolonner) | arves / normal | 3.0.0 · omdøbt |
| `--annuals-row-date-block-weekday-color` / `-day-` / `-month-` + skrifttyper | De tre linjer i [Datoblok](../card-list/#rækkekolonner) | sekundær / primær / sekundær tekstfarve | 3.1.0 |
| `--annuals-row-accent-bar-color` / `-width` | Kolonnen [Accentbjælke](../card-list/#rækkekolonner) | rækkens egen farve / `3px` | 3.1.0 |
| `--annuals-row-calendar-color` + skrifttype | Fælles reserveværdi for en [ekstern kalenderbegivenheds](../card-settings/#eksterne-kalendere) egne felter | `--secondary-text-color` | 3.0.0 · omdøbt |
| `--annuals-row-calendar-time-color` / `-location-` / `-description-` + skrifttyper | De tre felter hver for sig | `--annuals-row-calendar-color` | 3.1.0 |
| `--annuals-row-highlight-past-color` / `-today-` / `-soon-` | Rækkens toning pr. status | `--secondary-text-color` / den tilsvarende statusfarve | 3.0.0 · omdøbt |
| `--annuals-row-vip-badge-color` / `-background-color` | VIP-badge – stjernen og skiven bag den | hvid / `--error-color` | 3.1.0 / 3.0.0 |
| `--annuals-row-important-badge-color` / `-background-color` | Important-badge – tegn og skive | hvid / `--annuals-status-soon-color` | 3.1.0 / 3.0.0 |
| `--annuals-row-todo-badge-color` / `-background-color` | [Opgavenålen](../card-settings/#opgaver) – tegn og skive | `--error-color` / gennemsigtig | 3.0.0 / 3.1.0 |
| `--annuals-row-day-separator-color` / `-width` / `-style` | [Dagskillelinjen](../card-list/#dags--uge--og-månedsskillelinjer) | `--primary-text-color` / `1px` / prikket | 3.1.0 |
| `--annuals-row-week-separator-…` / `--annuals-row-month-separator-…` | De samme tre pr. skala | stiplet / ubrudt | 3.1.0 |
| `--annuals-row-day-separator-label-color` / `-background-color` + skrifttype | Den linjes [etiket](../card-list/#dags--uge--og-månedsskillelinjer) og dens plade | `--primary-text-color` / kortets baggrund / `0.75em` | 3.1.0 |
| `--annuals-row-week-separator-label-…` / `--annuals-row-month-separator-label-…` | Det samme pr. skala | som ovenfor | 3.1.0 |

Tre mere skrives af kortet på hver række og læses ikke fra et tema; de er kun opført, så en `card-mod`-regel kan læse dem: `--annuals-row-resolved-icon-color`, `--annuals-row-resolved-bar-color` og `--annuals-row-resolved-text-color` indeholder det, rækken faktisk endte med efter [hele kæden](../card-design/#rækkefarver). At sætte dem fra et tema har ingen virkning.

### Timeline

| Variabel | Påvirker | Falder tilbage til | Siden |
| --- | --- | --- | --- |
| `--annuals-timeline-header-color` + skrifttype | Sætningen i overskriften | arves / normal | 3.0.0 |
| `--annuals-timeline-tooltip-color` + skrifttype | Et punkts værktøjstip | `--secondary-text-color` / normal | 3.0.0 |
| `--annuals-timeline-list-color` + skrifttype | Listen Detaljer, der kan foldes ud | arves / normal | 3.0.0 |
| `--annuals-timeline-button-color` + skrifttype | Detaljer-/Mere-knap | `--secondary-text-color` / normal | 3.0.0 |
| `--annuals-timeline-line-color` / `-width` / `-style` | Den vandrette akse | `--divider-color` / `4px` / ubrudt | 3.0.0 |
| `--annuals-timeline-divider-color` / `-width` / `-style` | Den lodrette skillelinje mellem fortid og fremtid | `--divider-color` / `4px` / ubrudt | 3.0.0 |
| `--annuals-timeline-vip-badge-color` / `--annuals-timeline-important-badge-color` / `--annuals-timeline-todo-badge-color` | VIP-stjerne / Important-tegn / [opgavenål](../card-settings/#opgaver), på punkterne og i overskriften og listen Detaljer | `--error-color` / `--annuals-status-soon-color` / `--error-color` | 3.0.0 · omdøbt |

## Hvis du kommer fra 3.0.0

Hver variabel er flyttet til navneskemaet, så et tema skrevet til 3.0.0 skal have sine Annuals-navne opdateret. Intet ved et korts egen konfiguration har ændret sig, og intet kort ser anderledes ud – kun de navne, som et tema eller en `card-mod`-regel retter sig mod. Sådan står du:

| | |
| --- | --- |
| **83 navne er uændrede** | hver `--annuals-row-<field>-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` plus `--annuals-card-title-color` og de fire tekst- og linjevariabler for Timeline. Intet at gøre. |
| **40 navne er ændret** | opført nedenfor. |
| **125 navne er nye** | markeret *3.1.0* i [referencen](#reference). |

> **To af dem har skiftet betydning, ikke kun stavemåde.** I 3.0.0 farvede `--annuals-vip-badge-color` og `--annuals-important-badge-color` **skiven** bag badget, og symbolet på den var altid hvidt. I 3.1.0 er de to halvdele adskilt, og navnet uden `background` er **symbolet**. Så disse to skal blive til `--annuals-row-vip-badge-background-color` og `--annuals-row-important-badge-background-color` – læg mærke til **background** i midten. Blot at tilføje scopet `row` ville få dig til at farve den anden halvdel uden at bemærke det. Opgavebadget er ikke berørt: dets `-color` har altid betydet symbolet og gør det stadig.

**Alle 40 omdøbninger**

**Statusfarverne får scopet `status`**

| 3.0.0 | 3.1.0 |
| --- | --- |
| `--annuals-accent-color` | `--annuals-status-accent-color` |
| `--annuals-soon-color` | `--annuals-status-soon-color` |
| `--annuals-today-color` | `--annuals-status-today-color` |

**Kortets egen titel og baggrund får scopet `card`**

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

**Rækkefelterne får det scope `row`, som deres skriftegenskaber allerede havde**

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

**Timelines badges sætter layoutet forrest, ligesom enhver anden variabel for Timeline**

| 3.0.0 | 3.1.0 |
| --- | --- |
| `--annuals-important-badge-timeline-color` | `--annuals-timeline-important-badge-color` |
| `--annuals-todo-badge-timeline-color` | `--annuals-timeline-todo-badge-color` |
| `--annuals-vip-badge-timeline-color` | `--annuals-timeline-vip-badge-color` |

**De to halvdele af et badge er nu navngivet efter, hvad de farver**

| 3.0.0 | 3.1.0 |
| --- | --- |
| `--annuals-important-badge-color` | `--annuals-row-important-badge-background-color` |
| `--annuals-todo-badge-color` | `--annuals-row-todo-badge-color` |
| `--annuals-vip-badge-color` | `--annuals-row-vip-badge-background-color` |
