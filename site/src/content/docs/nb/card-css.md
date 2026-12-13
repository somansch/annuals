---
title: "CSS-variabler"
description: "Gi alle Annuals-kort et tema på én gang."
---

Hver farge, skriftstørrelse og skriftstil kortets editor kan sette, er også en egendefinert CSS-egenskap, med en reservekjede som ender i Home Assistants egne temavariabler. Altså:

- Lar du et felt stå **tomt** i kortets editor, arver det fra **temaet** ditt (eller egen CSS) i stedet for en fast innebygd verdi.
- Setter du det i editoren, overstyrer det temaet for det ene kortet, som enhver annen innstilling per kort.

For å gi alle Annuals-kort et tema på én gang setter du disse under `styles` i et tema, eller globalt med `card-mod`/egen CSS rettet mot `annuals-card`.

**Navngivning.** Alle variablene er bygd opp som `--annuals-<scope>-<element>-<property>`:

| Del | Verdier |
| --- | --- |
| **scope** | `card` (kortet som helhet), `row` (alt i en listerad), `timeline` (Timeline-oppsettets egne elementer), `status` (de fire fargene begge oppsettene deler) |
| **element** | feltets eget navn, skrevet helt ut – `full-name-type-name`, `day-separator-label`, `vip-badge` |
| **property** | `color`, `background-color`, `size`, `weight`, `style`, `transform`, `decoration`, `spacing`, `width`, `image`, `opacity`, `repeat` |

## Referanse

Der en rad fører opp egenskapene til en skrift sammen (`-size` / `-weight` / …), er hver av dem en egen variabel, f.eks. `--annuals-row-name-size` og `--annuals-row-name-weight`.

Kolonnen **Siden** leses slik: **3.0.0** – akkurat dette navnet har virket siden 3.0.0; **3.0.0 · nytt navn** – variabelen fantes da under et annet navn, se tabellene under [Hvis du kommer fra 3.0.0](#hvis-du-kommer-fra-300); **3.1.0** – ny, det var ingenting å sette før. En rad med to utgivelser har to halvdeler som kom til ulik tid, og det er merkeradene du bør lese nøye.

### Kort

| Variabel | Påvirker | Faller tilbake til | Siden |
| --- | --- | --- | --- |
| `--annuals-card-title-color` | Tekstfargen på korttittelen | arves | 3.0.0 |
| `--annuals-card-title-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` | Skriften på korttittelen | `1.2em` / normal | 3.0.0 · nytt navn |
| `--annuals-card-no-events-color` | [Linjen når det ikke er noen hendelser](../card/) | `--secondary-text-color` | 3.1.0 |
| `--annuals-card-no-events-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` | Skriften på den linjen | arves / normal | 3.1.0 |
| `--annuals-card-background-color` / `-image` / `-size` / `-repeat` / `-opacity` | Kortbakgrunnen | gjennomsiktig / ingen | 3.0.0 · nytt navn |
| `--annuals-card-nav-label-color` | Perioden på navigasjonsraden ([Kalendernavigering](../card-navigation/#kalendernavigering)) | `--primary-text-color` | 3.3.0 |
| `--annuals-card-nav-label-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` | Skriften på den perioden | `12px` / `500` | 3.3.0 |
| `--annuals-card-nav-button-color` / `-background-color` | Navigasjonsradens piler, modusknapper og kalenderknapp | `--secondary-text-color` / `--secondary-background-color` | 3.3.0 |
| `--annuals-card-nav-button-height` | Høyden, og minste bredde, på alle knappene i navigasjonsraden | `26px` | 3.3.0 |
| `--annuals-card-nav-button-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` | Bokstaven på knappene Dag, Uke, Måned og År | `11px` / `500` | 3.3.0 |
| `--annuals-card-nav-active-color` / `-background-color` | Den valgte modusen, og kalenderknappen mens velgeren dens har fokus | `--text-primary-color` / `--primary-color` | 3.3.0 |
| `--annuals-card-add-button-color` / `--annuals-card-edit-button-color` / `--annuals-card-delete-button-color` | **+** ved siden av tittelen og blyanten og søppelkurven i en rad ([Legge til, redigere og slette fra kortet](../card-navigation/#legge-til-redigere-og-slette-fra-kortet)) | `--secondary-text-color` | 3.3.0 |
| `--annuals-card-add-button-hover-color` / `--annuals-card-edit-button-hover-color` / `--annuals-card-delete-button-hover-color` | De samme tre mens pekeren er over dem eller tastaturet står på dem | `--primary-color`, `--error-color` for søppelkurven | 3.3.0 |
| `--annuals-card-add-button-size` / `--annuals-card-edit-button-size` / `--annuals-card-delete-button-size` | Hvor brede og høye de tre er; tegnet følger med | `28px` for **+**, `26px` for de to i en rad (`22px` kompakt eller minimal, `18px` i tidslinjens liste) | 3.3.0 |
| `--annuals-card-search-color` / `-background-color` / `-size` | [Søkefeltet](../card-navigation/#søkefelt) | `--primary-text-color` / `--secondary-background-color` / `12px` | 3.3.0 |

### Status – felles for begge oppsettene

| Variabel | Påvirker | Faller tilbake til | Siden |
| --- | --- | --- | --- |
| `--annuals-status-accent-color` | Hendelser uten noen spesiell status | `--primary-text-color` | 3.0.0 · nytt navn |
| `--annuals-status-today-color` | Dagens hendelser | `--error-color` | 3.0.0 · nytt navn |
| `--annuals-status-soon-color` | Hendelser innenfor «snart»-terskelen | `--warning-color` | 3.0.0 · nytt navn |
| `--annuals-status-past-color` | Tidligere hendelser | `--secondary-text-color` | 3.1.0 |

### Rad – listeoppsettet

| Variabel | Påvirker | Faller tilbake til | Siden |
| --- | --- | --- | --- |
| `--annuals-row-icon-color` | Én fast farge for alle radikonene | radens egen statusfarge | 3.1.0 |
| `--annuals-row-name-color` + skrift | [Navn-kolonnen](../card-list/#radkolonner) | arves / normal | 3.0.0 · nytt navn |
| `--annuals-row-last-name-color` + skrift | Etternavn-kolonnen | arves / normal | 3.0.0 · nytt navn |
| `--annuals-row-full-name-color` + skrift | Fullt navn-kolonnen | arves / normal | 3.0.0 · nytt navn |
| `--annuals-row-type-color` + skrift | Type-kolonnen | arves / normal | 3.0.0 · nytt navn |
| `--annuals-row-info-name-color` / `--annuals-row-info-type-color` + skrifter | De to linjene i **Navn + type** | arves / normal | 3.1.0 |
| `--annuals-row-full-name-type-name-color` / `--annuals-row-full-name-type-type-color` + skrifter | De to linjene i **Fullt navn + type** | arves / normal | 3.1.0 |
| `--annuals-row-badge-color` / `--annuals-row-badge-background-color` + skrift | Jubileumsmerket, tekst og pille | arves / `rgba(128, 128, 128, 0.25)` | 3.0.0 · nytt navn |
| `--annuals-row-when-color` + skrift | Nedtelling-kolonnen | arves / normal | 3.0.0 · nytt navn |
| `--annuals-row-date-color` + skrift | [Dato-kolonnen](../card-settings/#datoformat) | arves / normal | 3.0.0 · nytt navn |
| `--annuals-row-custom-text-color` + skrift | [Kolonnen med egendefinert tekst](../card-list/#radkolonner) | arves / normal | 3.0.0 · nytt navn |
| `--annuals-row-date-block-weekday-color` / `-day-` / `-month-` + skrifter | De tre linjene i [Datoblokk](../card-list/#radkolonner) | sekundær / primær / sekundær tekstfarge | 3.1.0 |
| `--annuals-row-accent-bar-color` / `-width` | Kolonnen [Aksentstripe](../card-list/#radkolonner) | radens egen farge / `3px` | 3.1.0 |
| `--annuals-row-calendar-color` + skrift | Felles reserveverdi for feltene til en [hendelse fra en ekstern kalender](../card-settings/#eksterne-kalendere) | `--secondary-text-color` | 3.0.0 · nytt navn |
| `--annuals-row-calendar-time-color` / `-location-` / `-description-` + skrifter | De tre feltene, hvert for seg | `--annuals-row-calendar-color` | 3.1.0 |
| `--annuals-row-highlight-past-color` / `-today-` / `-soon-` | Toningen av raden per status | `--secondary-text-color` / den tilsvarende statusfargen | 3.0.0 · nytt navn |
| `--annuals-row-vip-badge-color` / `-background-color` | VIP-merket – stjernen, og skiven bak den | hvit / `--error-color` | 3.1.0 / 3.0.0 |
| `--annuals-row-important-badge-color` / `-background-color` | Important-merket – tegn og skive | hvit / `--annuals-status-soon-color` | 3.1.0 / 3.0.0 |
| `--annuals-row-todo-badge-color` / `-background-color` | Nålen for [gjøremål](../card-settings/#gjøremål) – tegn og skive | `--error-color` / gjennomsiktig | 3.0.0 / 3.1.0 |
| `--annuals-row-day-separator-color` / `-width` / `-style` | Linjen til [dagskillet](../card-list/#dag--uke--og-månedsskiller) | `--primary-text-color` / `1px` / prikket | 3.1.0 |
| `--annuals-row-week-separator-…` / `--annuals-row-month-separator-…` | De samme tre, per nivå | stiplet / heltrukket | 3.1.0 |
| `--annuals-row-day-separator-label-color` / `-background-color` + skrift | [Teksten](../card-list/#dag--uke--og-månedsskiller) på den linjen og platen dens | `--primary-text-color` / kortbakgrunnen / `0.75em` | 3.1.0 |
| `--annuals-row-week-separator-label-…` / `--annuals-row-month-separator-label-…` | Det samme, per nivå | som over | 3.1.0 |

Tre til skrives av kortet på hver rad i stedet for å leses fra et tema, og er bare ført opp så en `card-mod`-regel kan lese dem: `--annuals-row-resolved-icon-color`, `--annuals-row-resolved-bar-color` og `--annuals-row-resolved-text-color` har det den raden faktisk endte med etter [hele kjeden](../card-design/#radfarger). Det har ingen virkning å sette dem fra et tema.

### Timeline

| Variabel | Påvirker | Faller tilbake til | Siden |
| --- | --- | --- | --- |
| `--annuals-timeline-header-color` + skrift | Overskriftssetningen | arves / normal | 3.0.0 |
| `--annuals-timeline-tooltip-color` + skrift | Verktøytipset til et punkt | `--secondary-text-color` / normal | 3.0.0 |
| `--annuals-timeline-list-color` + skrift | Den utvidbare Detaljer-listen | arves / normal | 3.0.0 |
| `--annuals-timeline-button-color` + skrift | Detaljer-/Mer-knappen | `--secondary-text-color` / normal | 3.0.0 |
| `--annuals-timeline-line-color` / `-width` / `-style` | Den vannrette aksen | `--divider-color` / `4px` / heltrukket | 3.0.0 |
| `--annuals-timeline-divider-color` / `-width` / `-style` | Den loddrette skillelinjen mellom fortid og fremtid | `--divider-color` / `4px` / heltrukket | 3.0.0 |
| `--annuals-timeline-vip-badge-color` / `--annuals-timeline-important-badge-color` / `--annuals-timeline-todo-badge-color` | VIP-stjernen / Important-tegnet / nålen for [gjøremål](../card-settings/#gjøremål), på punktene og i overskriften og Detaljer-listen | `--error-color` / `--annuals-status-soon-color` / `--error-color` | 3.0.0 · nytt navn |

## Hvis du kommer fra 3.0.0

Alle variablene ble flyttet til navneskjemaet, så i et tema skrevet for 3.0.0 må Annuals-navnene oppdateres. Ingenting i konfigurasjonen av et kort er endret, og ingen kort ser annerledes ut – bare navnene som et tema eller en `card-mod`-regel retter seg mot. Slik ligger du an:

| | |
| --- | --- |
| **83 navn er uendret** | alle `--annuals-row-<field>-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing`, pluss `--annuals-card-title-color` og de fire tekst- og linjevariablene for Timeline. Ingenting å gjøre. |
| **40 navn er endret** | ført opp nedenfor. |
| **125 navn er nye** | merket *3.1.0* i [referansen](#referanse). |

> **To av dem endret betydning, ikke bare skrivemåte.** I 3.0.0 farget `--annuals-vip-badge-color` og `--annuals-important-badge-color` **skiven** bak merket, og symbolet på den var alltid hvitt. I 3.1.0 er de to halvdelene atskilt, og navnet uten `background` er **symbolet**. Disse to må derfor bli til `--annuals-row-vip-badge-background-color` og `--annuals-row-important-badge-background-color` – legg merke til **background** i midten. Legger du bare til `row`, farger du den andre halvdelen uten å merke det. Merket for gjøremål er ikke berørt: `-color` har alltid betydd symbolet der, og gjør det fortsatt.

**Alle de 40 nye navnene**

**Statusfargene får `status` foran**

| 3.0.0 | 3.1.0 |
| --- | --- |
| `--annuals-accent-color` | `--annuals-status-accent-color` |
| `--annuals-soon-color` | `--annuals-status-soon-color` |
| `--annuals-today-color` | `--annuals-status-today-color` |

**Kortets egen tittel og bakgrunn får `card` foran**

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

**Radfeltene får `row` foran, som skriftegenskapene deres allerede hadde**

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

**Merkene i Timeline setter oppsettet først, som alle andre Timeline-variabler**

| 3.0.0 | 3.1.0 |
| --- | --- |
| `--annuals-important-badge-timeline-color` | `--annuals-timeline-important-badge-color` |
| `--annuals-todo-badge-timeline-color` | `--annuals-timeline-todo-badge-color` |
| `--annuals-vip-badge-timeline-color` | `--annuals-timeline-vip-badge-color` |

**De to halvdelene av et merke har nå navn etter det de farger**

| 3.0.0 | 3.1.0 |
| --- | --- |
| `--annuals-important-badge-color` | `--annuals-row-important-badge-background-color` |
| `--annuals-todo-badge-color` | `--annuals-row-todo-badge-color` |
| `--annuals-vip-badge-color` | `--annuals-row-vip-badge-background-color` |
