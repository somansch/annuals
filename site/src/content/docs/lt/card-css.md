---
title: "CSS kintamieji"
description: "Visų Annuals kortelių apipavidalinimas iš karto."
---

Kiekviena spalva, šrifto dydis ir šrifto stilius, kuriuos galima nustatyti kortelės redaktoriuje, yra ir CSS pasirinktinė savybė, kurios atsarginių reikšmių grandinė baigiasi pačios Home Assistant temos kintamaisiais. Taigi:

- Kortelės redaktoriuje palikus lauką **tuščią**, jis paveldimas iš jūsų **temos** (arba bet kokio savo CSS), o ne iš įrašytos nekintančios reikšmės.
- Nustačius jį redaktoriuje, tai vienai kortelei jis pakeičia temą, kaip ir bet kuris kitas vienos kortelės nustatymas.

Norėdami apipavidalinti visas Annuals korteles iš karto, nustatykite šiuos kintamuosius temos skiltyje `styles` arba globaliai per `card-mod` / savo CSS, taikomą `annuals-card`.

**Pavadinimai.** Kiekvienas kintamasis skaitomas `--annuals-<scope>-<element>-<property>`:

| Dalis | Reikšmės |
| --- | --- |
| **scope** (sritis) | `card` (visa kortelė), `row` (viskas sąrašo eilutėje), `timeline` (laiko juostos išdėstymo elementai), `status` (keturios abiem išdėstymams bendros spalvos) |
| **element** (elementas) | paties lauko pavadinimas, išrašytas visas – `full-name-type-name`, `day-separator-label`, `vip-badge` |
| **property** (savybė) | `color`, `background-color`, `size`, `weight`, `style`, `transform`, `decoration`, `spacing`, `width`, `image`, `opacity`, `repeat` |

## Sąrašas

Kai eilutėje šrifto savybės išvardytos kartu (`-size` / `-weight` / …), kiekviena yra atskiras kintamasis, pvz., `--annuals-row-name-size` ir `--annuals-row-name-weight`.

Stulpelis **Nuo** skaitomas taip: **3.0.0** – būtent šis pavadinimas veikia nuo 3.0.0; **3.0.0 · pervadinta** – kintamasis tada jau buvo, bet kitu pavadinimu, žr. lenteles skyriuje [Pereinant nuo 3.0.0](#pereinant-nuo-300); **3.1.0** – naujas, anksčiau nebuvo ko nustatyti. Eilutė, rodanti du leidimus, turi dvi skirtingu metu atsiradusias puses, ir atidžiausiai reikia skaityti ženklelių eilutes.

### Kortelė

| Kintamasis | Ką veikia | Grįžta prie | Nuo |
| --- | --- | --- | --- |
| `--annuals-card-title-color` | Kortelės pavadinimo teksto spalva | paveldima | 3.0.0 |
| `--annuals-card-title-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` | Kortelės pavadinimo šriftas | `1.2em` / įprastas | 3.0.0 · pervadinta |
| `--annuals-card-no-events-color` | [Eilutė, kai įvykių nėra](../card/) | `--secondary-text-color` | 3.1.0 |
| `--annuals-card-no-events-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` | Tos eilutės šriftas | paveldima / įprastas | 3.1.0 |
| `--annuals-card-background-color` / `-image` / `-size` / `-repeat` / `-opacity` | Kortelės fonas | permatoma / nėra | 3.0.0 · pervadinta |
| `--annuals-card-nav-label-color` | Laikotarpis [kalendoriaus naršymo](../card-navigation/#kalendoriaus-naršymas) juostoje | `--primary-text-color` | 3.3.0 |
| `--annuals-card-nav-label-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` | To laikotarpio šriftas | `12px` / `500` | 3.3.0 |
| `--annuals-card-nav-button-color` / `-background-color` | Juostos rodyklės, režimų mygtukai ir kalendoriaus mygtukas | `--secondary-text-color` / `--secondary-background-color` | 3.3.0 |
| `--annuals-card-nav-button-height` | Kiekvieno juostos mygtuko aukštis ir mažiausias plotis | `26px` | 3.3.0 |
| `--annuals-card-nav-button-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` | Raidė ant mygtukų Diena, Savaitė, Mėnuo ir Metai | `11px` / `500` | 3.3.0 |
| `--annuals-card-nav-active-color` / `-background-color` | Pasirinktas režimas ir kalendoriaus mygtukas, kol fokusas yra jo parinkiklyje | `--text-primary-color` / `--primary-color` | 3.3.0 |
| `--annuals-card-add-button-color` / `--annuals-card-edit-button-color` / `--annuals-card-delete-button-color` | **+** šalia pavadinimo ir eilutės pieštukas bei šiukšliadėžė ([Pridėjimas, redagavimas ir ištrynimas iš kortelės](../card-navigation/#pridėjimas-redagavimas-ir-ištrynimas-iš-kortelės)) | `--secondary-text-color` | 3.3.0 |
| `--annuals-card-add-button-hover-color` / `--annuals-card-edit-button-hover-color` / `--annuals-card-delete-button-hover-color` | Tie patys trys, kol virš jų yra žymeklis arba ant jų yra klaviatūros fokusas | `--primary-color`, šiukšliadėžei `--error-color` | 3.3.0 |
| `--annuals-card-add-button-size` / `--annuals-card-edit-button-size` / `--annuals-card-delete-button-size` | Šių trijų plotis ir aukštis; simbolis prisitaiko | `28px` mygtukui **+**, `26px` dviem eilutės mygtukams (`22px` kompaktiškoje ar minimalioje, `18px` laiko juostos sąraše) | 3.3.0 |
| `--annuals-card-search-color` / `-background-color` / `-size` | [Paieškos laukas](../card-navigation/#paieškos-laukas) | `--primary-text-color` / `--secondary-background-color` / `12px` | 3.3.0 |

### Būsena – bendra abiem išdėstymams

| Kintamasis | Ką veikia | Grįžta prie | Nuo |
| --- | --- | --- | --- |
| `--annuals-status-accent-color` | Įvykiai be ypatingos būsenos | `--primary-text-color` | 3.0.0 · pervadinta |
| `--annuals-status-today-color` | Šiandienos įvykiai | `--error-color` | 3.0.0 · pervadinta |
| `--annuals-status-soon-color` | Įvykiai „netrukus“ ribos viduje | `--warning-color` | 3.0.0 · pervadinta |
| `--annuals-status-past-color` | Praėję įvykiai | `--secondary-text-color` | 3.1.0 |

### Eilutė – sąrašo išdėstymas

| Kintamasis | Ką veikia | Grįžta prie | Nuo |
| --- | --- | --- | --- |
| `--annuals-row-icon-color` | Viena nekintanti spalva visoms eilučių piktogramoms | pačios eilutės būsenos spalva | 3.1.0 |
| `--annuals-row-name-color` + šriftas | [Vardo stulpelis](../card-list/#eilutės-stulpeliai) | paveldima / įprastas | 3.0.0 · pervadinta |
| `--annuals-row-last-name-color` + šriftas | Pavardės stulpelis | paveldima / įprastas | 3.0.0 · pervadinta |
| `--annuals-row-full-name-color` + šriftas | Viso vardo stulpelis | paveldima / įprastas | 3.0.0 · pervadinta |
| `--annuals-row-type-color` + šriftas | Tipo stulpelis | paveldima / įprastas | 3.0.0 · pervadinta |
| `--annuals-row-info-name-color` / `--annuals-row-info-type-color` + šriftai | Dvi eilutės stulpelyje **Vardas + tipas** | paveldima / įprastas | 3.1.0 |
| `--annuals-row-full-name-type-name-color` / `--annuals-row-full-name-type-type-color` + šriftai | Dvi eilutės stulpelyje **Visas vardas + tipas** | paveldima / įprastas | 3.1.0 |
| `--annuals-row-badge-color` / `--annuals-row-badge-background-color` + šriftas | Pasikartojimo ženklelis, tekstas ir kapsulė | paveldima / `rgba(128, 128, 128, 0.25)` | 3.0.0 · pervadinta |
| `--annuals-row-when-color` + šriftas | Atgalinės atskaitos stulpelis | paveldima / įprastas | 3.0.0 · pervadinta |
| `--annuals-row-date-color` + šriftas | [Datos stulpelis](../card-settings/#datos-formatas) | paveldima / įprastas | 3.0.0 · pervadinta |
| `--annuals-row-custom-text-color` + šriftas | [Savo teksto stulpelis](../card-list/#eilutės-stulpeliai) | paveldima / įprastas | 3.0.0 · pervadinta |
| `--annuals-row-date-block-weekday-color` / `-day-` / `-month-` + šriftai | Trys [datos bloko](../card-list/#eilutės-stulpeliai) eilutės | antrinė / pagrindinė / antrinė teksto spalva | 3.1.0 |
| `--annuals-row-accent-bar-color` / `-width` | Stulpelis [Akcento juosta](../card-list/#eilutės-stulpeliai) | pačios eilutės spalva / `3px` | 3.1.0 |
| `--annuals-row-calendar-color` + šriftas | Bendra atsarginė reikšmė [išorinio kalendoriaus įvykio](../card-settings/#išoriniai-kalendoriai) laukams | `--secondary-text-color` | 3.0.0 · pervadinta |
| `--annuals-row-calendar-time-color` / `-location-` / `-description-` + šriftai | Tie trys laukai, kiekvienas atskirai | `--annuals-row-calendar-color` | 3.1.0 |
| `--annuals-row-highlight-past-color` / `-today-` / `-soon-` | Eilutės atspalvis pagal būseną | `--secondary-text-color` / atitinkama būsenos spalva | 3.0.0 · pervadinta |
| `--annuals-row-vip-badge-color` / `-background-color` | VIP ženklelis – žvaigždė ir diskas už jos | balta / `--error-color` | 3.1.0 / 3.0.0 |
| `--annuals-row-important-badge-color` / `-background-color` | Svarbaus įvykio ženklelis – simbolis ir diskas | balta / `--annuals-status-soon-color` | 3.1.0 / 3.0.0 |
| `--annuals-row-todo-badge-color` / `-background-color` | [Užduoties](../card-settings/#užduotys) smeigtukas – simbolis ir diskas | `--error-color` / permatoma | 3.0.0 / 3.1.0 |
| `--annuals-row-day-separator-color` / `-width` / `-style` | [Dienų skirtuko](../card-list/#dienų-savaičių-ir-mėnesių-skirtukai) linija | `--primary-text-color` / `1px` / taškinė | 3.1.0 |
| `--annuals-row-week-separator-…` / `--annuals-row-month-separator-…` | Tie patys trys kiekvienam masteliui | brūkšninė / ištisinė | 3.1.0 |
| `--annuals-row-day-separator-label-color` / `-background-color` + šriftas | Tos linijos [užrašas](../card-list/#dienų-savaičių-ir-mėnesių-skirtukai) ir jo plokštelė | `--primary-text-color` / kortelės fonas / `0.75em` | 3.1.0 |
| `--annuals-row-week-separator-label-…` / `--annuals-row-month-separator-label-…` | Tas pats kiekvienam masteliui | kaip aukščiau | 3.1.0 |

Dar tris kintamuosius į kiekvieną eilutę įrašo pati kortelė, o ne skaito iš temos, ir jie čia išvardyti tik tam, kad juos galėtų perskaityti `card-mod` taisyklė: `--annuals-row-resolved-icon-color`, `--annuals-row-resolved-bar-color` ir `--annuals-row-resolved-text-color` laiko tai, ką eilutė galiausiai gavo po [visos grandinės](../card-design/#eilučių-spalvos). Nustatyti juos temoje neturi jokio poveikio.

### Laiko juosta

| Kintamasis | Ką veikia | Grįžta prie | Nuo |
| --- | --- | --- | --- |
| `--annuals-timeline-header-color` + šriftas | Antraštės sakinys | paveldima / įprastas | 3.0.0 |
| `--annuals-timeline-tooltip-color` + šriftas | Taško patarimas | `--secondary-text-color` / įprastas | 3.0.0 |
| `--annuals-timeline-list-color` + šriftas | Išskleidžiamas išsamus sąrašas | paveldima / įprastas | 3.0.0 |
| `--annuals-timeline-button-color` + šriftas | Mygtukai „Išsamiau“ / „Daugiau“ | `--secondary-text-color` / įprastas | 3.0.0 |
| `--annuals-timeline-line-color` / `-width` / `-style` | Horizontali ašis | `--divider-color` / `4px` / ištisinė | 3.0.0 |
| `--annuals-timeline-divider-color` / `-width` / `-style` | Vertikali praeities ir ateities skiriamoji linija | `--divider-color` / `4px` / ištisinė | 3.0.0 |
| `--annuals-timeline-vip-badge-color` / `--annuals-timeline-important-badge-color` / `--annuals-timeline-todo-badge-color` | VIP žvaigždė / svarbaus įvykio simbolis / [užduoties](../card-settings/#užduotys) smeigtukas ant taškų, antraštėje ir išsamiame sąraše | `--error-color` / `--annuals-status-soon-color` / `--error-color` | 3.0.0 · pervadinta |

## Pereinant nuo 3.0.0

Visi kintamieji perėjo prie šios pavadinimų sistemos, todėl temoje, parašytoje 3.0.0 versijai, reikia atnaujinti Annuals pavadinimus. Pačios kortelės konfigūracijoje niekas nepasikeitė, ir nė viena kortelė neatrodo kitaip – pasikeitė tik pavadinimai, kuriuos naudoja tema ar `card-mod` taisyklė. Štai kokia padėtis:

| | |
| --- | --- |
| **83 pavadinimai nepasikeitė** | visi `--annuals-row-<field>-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing`, taip pat `--annuals-card-title-color` ir keturi laiko juostos teksto bei linijos kintamieji. Nieko daryti nereikia. |
| **40 pavadinimų pasikeitė** | išvardyti žemiau. |
| **125 pavadinimai yra nauji** | pažymėti *3.1.0* [sąraše](#sąrašas). |

> **Dviejų pasikeitė reikšmė, o ne tik rašyba.** Versijoje 3.0.0 `--annuals-vip-badge-color` ir `--annuals-important-badge-color` nuspalvindavo **diską** už ženklelio, o simbolis ant jo visada būdavo baltas. Versijoje 3.1.0 abi pusės atskirtos, ir pavadinimas be `background` reiškia **simbolį**. Todėl šie du turi tapti `--annuals-row-vip-badge-background-color` ir `--annuals-row-important-badge-background-color` – atkreipkite dėmesį į **background** viduryje. Vien pridėję sritį `row`, nepastebimai nuspalvintumėte kitą pusę. Užduočių ženklelio tai neliečia: jo `-color` visada reiškė simbolį ir tebereiškia.

**Visi 40 pervadinimų**

**Būsenų spalvos gauna sritį `status`**

| 3.0.0 | 3.1.0 |
| --- | --- |
| `--annuals-accent-color` | `--annuals-status-accent-color` |
| `--annuals-soon-color` | `--annuals-status-soon-color` |
| `--annuals-today-color` | `--annuals-status-today-color` |

**Pačios kortelės pavadinimas ir fonas gauna sritį `card`**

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

**Eilutės laukai gauna sritį `row`, kurią jų šrifto savybės jau turėjo**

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

**Laiko juostos ženkleliai išdėstymą rašo priekyje, kaip ir visi kiti laiko juostos kintamieji**

| 3.0.0 | 3.1.0 |
| --- | --- |
| `--annuals-important-badge-timeline-color` | `--annuals-timeline-important-badge-color` |
| `--annuals-todo-badge-timeline-color` | `--annuals-timeline-todo-badge-color` |
| `--annuals-vip-badge-timeline-color` | `--annuals-timeline-vip-badge-color` |

**Dvi ženklelio pusės dabar pavadintos pagal tai, ką jos nuspalvina**

| 3.0.0 | 3.1.0 |
| --- | --- |
| `--annuals-important-badge-color` | `--annuals-row-important-badge-background-color` |
| `--annuals-todo-badge-color` | `--annuals-row-todo-badge-color` |
| `--annuals-vip-badge-color` | `--annuals-row-vip-badge-background-color` |
