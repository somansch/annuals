---
title: "Premenné CSS"
description: "Téma pre všetky karty Annuals naraz."
---

Každá farba, veľkosť písma a štýl písma, ktoré dokáže nastaviť editor karty, je aj vlastnou vlastnosťou CSS s reťazou náhradných hodnôt, ktorá sa končí pri vlastných premenných témy Home Assistant. Takže:

- Ak pole v editore karty necháte **prázdne**, preberie hodnotu z vašej **témy** (alebo z akéhokoľvek vlastného CSS) namiesto pevne zapísanej hodnoty.
- Jeho nastavenie v editore prebije tému pre túto jednu kartu, ako každé iné nastavenie karty.

Ak chcete nastaviť tému pre všetky karty Annuals naraz, zadajte tieto premenné pod `styles` témy alebo globálne cez `card-mod`/vlastné CSS zamerané na `annuals-card`.

**Pomenovanie.** Každá premenná má tvar `--annuals-<scope>-<element>-<property>`:

| Časť | Hodnoty |
| --- | --- |
| **scope** | `card` (karta ako celok), `row` (čokoľvek v riadku rozloženia Zoznam), `timeline` (vlastné prvky rozloženia Časová os), `status` (štyri farby spoločné pre obe rozloženia) |
| **element** | vlastný názov poľa, vypísaný celý - `full-name-type-name`, `day-separator-label`, `vip-badge` |
| **property** | `color`, `background-color`, `size`, `weight`, `style`, `transform`, `decoration`, `spacing`, `width`, `image`, `opacity`, `repeat` |

## Referencia

Ak riadok uvádza vlastnosti písma spolu (`-size` / `-weight` / …), každá je samostatnou premennou, napr. `--annuals-row-name-size` a `--annuals-row-name-weight`.

Stĺpec **Od verzie** sa číta takto: **3.0.0** - presne tento názov funguje od 3.0.0; **3.0.0 · premenovaná** - premenná vtedy existovala pod iným názvom, pozri tabuľky v časti [Prechod z 3.0.0](#prechod-z-300); **3.1.0** - nová, predtým nebolo čo nastaviť. Riadok s dvoma vydaniami má dve polovice, ktoré pribudli v rôznom čase, a pozorne treba čítať najmä riadky odznakov.

### Karta

| Premenná | Ovplyvňuje | Náhradná hodnota | Od verzie |
| --- | --- | --- | --- |
| `--annuals-card-title-color` | Farba textu názvu karty | dedí sa | 3.0.0 |
| `--annuals-card-title-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` | Písmo názvu karty | `1.2em` / normálne | 3.0.0 · premenovaná |
| `--annuals-card-no-events-color` | Riadok [„žiadne udalosti“](../card/) | `--secondary-text-color` | 3.1.0 |
| `--annuals-card-no-events-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` | Písmo tohto riadka | dedí sa / normálne | 3.1.0 |
| `--annuals-card-background-color` / `-image` / `-size` / `-repeat` / `-opacity` | Pozadie karty | priehľadné / žiadne | 3.0.0 · premenovaná |
| `--annuals-card-nav-label-color` | Obdobie na lište [navigácie v kalendári](../card-navigation/#navigácia-v-kalendári) | `--primary-text-color` | 3.3.0 |
| `--annuals-card-nav-label-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` | Písmo tohto obdobia | `12px` / `500` | 3.3.0 |
| `--annuals-card-nav-button-color` / `-background-color` | Šípky lišty, tlačidlá režimu a tlačidlo kalendára | `--secondary-text-color` / `--secondary-background-color` | 3.3.0 |
| `--annuals-card-nav-button-height` | Výška a najmenšia šírka každého tlačidla na lište | `26px` | 3.3.0 |
| `--annuals-card-nav-button-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` | Písmeno na tlačidlách Deň, Týždeň, Mesiac a Rok | `11px` / `500` | 3.3.0 |
| `--annuals-card-nav-active-color` / `-background-color` | Vybraný režim a tlačidlo kalendára, kým má jeho výber dátumu fokus | `--text-primary-color` / `--primary-color` | 3.3.0 |
| `--annuals-card-add-button-color` / `--annuals-card-edit-button-color` / `--annuals-card-delete-button-color` | **+** vedľa názvu a ceruzka a kôš v riadku ([Pridávanie, úprava a odstraňovanie z karty](../card-navigation/#pridávanie-úprava-a-odstraňovanie-z-karty)) | `--secondary-text-color` | 3.3.0 |
| `--annuals-card-add-button-hover-color` / `--annuals-card-edit-button-hover-color` / `--annuals-card-delete-button-hover-color` | Tie isté tri, kým je nad nimi ukazovateľ alebo je na nich klávesnica | `--primary-color`, pri koši `--error-color` | 3.3.0 |
| `--annuals-card-add-button-size` / `--annuals-card-edit-button-size` / `--annuals-card-delete-button-size` | Aké široké a vysoké sú tieto tri; znak sa prispôsobí | `28px` pre **+**, `26px` pre dve v riadku (`22px` kompaktne alebo minimálne, `18px` v zozname Časovej osi) | 3.3.0 |
| `--annuals-card-search-color` / `-background-color` / `-size` | [Vyhľadávacie pole](../card-navigation/#vyhľadávacie-pole) | `--primary-text-color` / `--secondary-background-color` / `12px` | 3.3.0 |

### Stav - spoločný pre obe rozloženia

| Premenná | Ovplyvňuje | Náhradná hodnota | Od verzie |
| --- | --- | --- | --- |
| `--annuals-status-accent-color` | Udalosti bez osobitného stavu | `--primary-text-color` | 3.0.0 · premenovaná |
| `--annuals-status-today-color` | Dnešné udalosti | `--error-color` | 3.0.0 · premenovaná |
| `--annuals-status-soon-color` | Udalosti v rámci prahu „čoskoro“ | `--warning-color` | 3.0.0 · premenovaná |
| `--annuals-status-past-color` | Minulé udalosti | `--secondary-text-color` | 3.1.0 |

### Riadok - rozloženie Zoznam

| Premenná | Ovplyvňuje | Náhradná hodnota | Od verzie |
| --- | --- | --- | --- |
| `--annuals-row-icon-color` | Jedna pevná farba pre ikonu každého riadka | vlastná farba stavu riadka | 3.1.0 |
| `--annuals-row-name-color` + písmo | [Stĺpec Meno](../card-list/#stĺpce-riadku) | dedí sa / normálne | 3.0.0 · premenovaná |
| `--annuals-row-last-name-color` + písmo | Stĺpec Priezvisko | dedí sa / normálne | 3.0.0 · premenovaná |
| `--annuals-row-full-name-color` + písmo | Stĺpec Celé meno | dedí sa / normálne | 3.0.0 · premenovaná |
| `--annuals-row-type-color` + písmo | Stĺpec Typ | dedí sa / normálne | 3.0.0 · premenovaná |
| `--annuals-row-info-name-color` / `--annuals-row-info-type-color` + písma | Dva riadky v stĺpci **Meno + typ** | dedí sa / normálne | 3.1.0 |
| `--annuals-row-full-name-type-name-color` / `--annuals-row-full-name-type-type-color` + písma | Dva riadky v stĺpci **Celé meno + typ** | dedí sa / normálne | 3.1.0 |
| `--annuals-row-badge-color` / `--annuals-row-badge-background-color` + písmo | Odznak Poradie, text a pilulka | dedí sa / `rgba(128, 128, 128, 0.25)` | 3.0.0 · premenovaná |
| `--annuals-row-when-color` + písmo | Stĺpec Odpočet | dedí sa / normálne | 3.0.0 · premenovaná |
| `--annuals-row-date-color` + písmo | [Stĺpec Dátum](../card-settings/#formát-dátumu) | dedí sa / normálne | 3.0.0 · premenovaná |
| `--annuals-row-custom-text-color` + písmo | [Stĺpec Vlastný text](../card-list/#stĺpce-riadku) | dedí sa / normálne | 3.0.0 · premenovaná |
| `--annuals-row-date-block-weekday-color` / `-day-` / `-month-` + písma | Tri riadky [Bloku s dátumom](../card-list/#stĺpce-riadku) | sekundárna / primárna / sekundárna farba textu | 3.1.0 |
| `--annuals-row-accent-bar-color` / `-width` | Stĺpec [Farebný prúžok](../card-list/#stĺpce-riadku) | vlastná farba riadka / `3px` | 3.1.0 |
| `--annuals-row-calendar-color` + písmo | Spoločná náhradná hodnota pre vlastné polia [udalosti z externého kalendára](../card-settings/#externé-kalendáre) | `--secondary-text-color` | 3.0.0 · premenovaná |
| `--annuals-row-calendar-time-color` / `-location-` / `-description-` + písma | Tieto tri polia, každé samostatne | `--annuals-row-calendar-color` | 3.1.0 |
| `--annuals-row-highlight-past-color` / `-today-` / `-soon-` | Podfarbenie riadka podľa stavu | `--secondary-text-color` / zodpovedajúca farba stavu | 3.0.0 · premenovaná |
| `--annuals-row-vip-badge-color` / `-background-color` | Odznak VIP - hviezda a kruh za ňou | biela / `--error-color` | 3.1.0 / 3.0.0 |
| `--annuals-row-important-badge-color` / `-background-color` | Odznak Dôležité - znak a kruh | biela / `--annuals-status-soon-color` | 3.1.0 / 3.0.0 |
| `--annuals-row-todo-badge-color` / `-background-color` | Špendlík [úlohy](../card-settings/#úlohy) - znak a kruh | `--error-color` / priehľadné | 3.0.0 / 3.1.0 |
| `--annuals-row-day-separator-color` / `-width` / `-style` | Čiara [oddeľovača dní](../card-list/#oddeľovače-dní-týždňov-a-mesiacov) | `--primary-text-color` / `1px` / bodkovaná | 3.1.0 |
| `--annuals-row-week-separator-…` / `--annuals-row-month-separator-…` | Tie isté tri, podľa mierky | čiarkovaná / plná | 3.1.0 |
| `--annuals-row-day-separator-label-color` / `-background-color` + písmo | [Popis](../card-list/#oddeľovače-dní-týždňov-a-mesiacov) tejto čiary a jeho plocha | `--primary-text-color` / pozadie karty / `0.75em` | 3.1.0 |
| `--annuals-row-week-separator-label-…` / `--annuals-row-month-separator-label-…` | To isté, podľa mierky | ako vyššie | 3.1.0 |

Ďalšie tri karta na každý riadok sama zapisuje, nečíta ich z témy, a sú tu uvedené iba preto, aby ich mohlo prečítať pravidlo `card-mod`: `--annuals-row-resolved-icon-color`, `--annuals-row-resolved-bar-color` a `--annuals-row-resolved-text-color` obsahujú to, k čomu daný riadok po [celej reťazi](../card-design/#farby-riadkov) naozaj dospel. Ich nastavenie z témy nemá žiadny účinok.

### Časová os

| Premenná | Ovplyvňuje | Náhradná hodnota | Od verzie |
| --- | --- | --- | --- |
| `--annuals-timeline-header-color` + písmo | Veta v hlavičke | dedí sa / normálne | 3.0.0 |
| `--annuals-timeline-tooltip-color` + písmo | Bublina bodu | `--secondary-text-color` / normálne | 3.0.0 |
| `--annuals-timeline-list-color` + písmo | Rozbaliteľný zoznam Podrobnosti | dedí sa / normálne | 3.0.0 |
| `--annuals-timeline-button-color` + písmo | Tlačidlo Podrobnosti / Viac | `--secondary-text-color` / normálne | 3.0.0 |
| `--annuals-timeline-line-color` / `-width` / `-style` | Vodorovná os | `--divider-color` / `4px` / plná | 3.0.0 |
| `--annuals-timeline-divider-color` / `-width` / `-style` | Zvislá deliaca čiara medzi minulosťou a budúcnosťou | `--divider-color` / `4px` / plná | 3.0.0 |
| `--annuals-timeline-vip-badge-color` / `--annuals-timeline-important-badge-color` / `--annuals-timeline-todo-badge-color` | Hviezda VIP / znak Dôležité / špendlík [úlohy](../card-settings/#úlohy), na bodoch a v hlavičke a zozname Podrobnosti | `--error-color` / `--annuals-status-soon-color` / `--error-color` | 3.0.0 · premenovaná |

## Prechod z 3.0.0

Každá premenná prešla na túto schému pomenovania, takže téma napísaná pre 3.0.0 potrebuje aktualizovať názvy Annuals. Na vlastnej konfigurácii karty sa nič nezmenilo a žiadna karta nevyzerá inak - iba názvy, na ktoré sa odvoláva téma alebo pravidlo `card-mod`. Ako na tom ste:

| | |
| --- | --- |
| **83 názvov zostalo bez zmeny** | každé `--annuals-row-<field>-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing`, plus `--annuals-card-title-color` a štyri premenné textu a čiar Časovej osi. Netreba robiť nič. |
| **40 názvov sa zmenilo** | uvedené nižšie. |
| **125 názvov je nových** | v [referencii](#referencia) označené *3.1.0*. |

> **Dva z nich zmenili význam, nielen zápis.** Vo verzii 3.0.0 farbili `--annuals-vip-badge-color` a `--annuals-important-badge-color` **kruh** za odznakom a symbol na ňom bol vždy biely. Vo verzii 3.1.0 sú obe polovice oddelené a názov bez `background` je **symbol**. Tieto dva sa preto musia zmeniť na `--annuals-row-vip-badge-background-color` a `--annuals-row-important-badge-background-color` - všimnite si **background** uprostred. Keby ste iba doplnili rozsah `row`, nepozorovane by ste farbili druhú polovicu. Odznaku úlohy sa to netýka: jeho `-color` vždy znamenal symbol a stále znamená.

**Všetkých 40 premenovaní**

**Farby stavu dostávajú rozsah `status`**

| 3.0.0 | 3.1.0 |
| --- | --- |
| `--annuals-accent-color` | `--annuals-status-accent-color` |
| `--annuals-soon-color` | `--annuals-status-soon-color` |
| `--annuals-today-color` | `--annuals-status-today-color` |

**Vlastný názov a pozadie karty dostávajú rozsah `card`**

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

**Polia riadka dostávajú rozsah `row`, ktorý ich vlastnosti písma už mali**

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

**Odznaky Časovej osi kladú rozloženie na začiatok ako každá iná premenná časovej osi**

| 3.0.0 | 3.1.0 |
| --- | --- |
| `--annuals-important-badge-timeline-color` | `--annuals-timeline-important-badge-color` |
| `--annuals-todo-badge-timeline-color` | `--annuals-timeline-todo-badge-color` |
| `--annuals-vip-badge-timeline-color` | `--annuals-timeline-vip-badge-color` |

**Obe polovice odznaku sú teraz pomenované podľa toho, čo farbia**

| 3.0.0 | 3.1.0 |
| --- | --- |
| `--annuals-important-badge-color` | `--annuals-row-important-badge-background-color` |
| `--annuals-todo-badge-color` | `--annuals-row-todo-badge-color` |
| `--annuals-vip-badge-color` | `--annuals-row-vip-badge-background-color` |
