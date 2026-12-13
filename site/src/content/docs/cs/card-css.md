---
title: "Proměnné CSS"
description: "Motiv pro všechny karty Annuals najednou."
---

Každá barva, velikost písma a styl písma, které lze nastavit v editoru karty, je také uživatelskou vlastností CSS s řetězem náhradních hodnot, který končí u vlastních proměnných motivu Home Assistantu. Takže:

- Necháte-li pole v editoru karty **prázdné**, převezme hodnotu z vašeho **motivu** (nebo z jakéhokoli vlastního CSS) místo pevně zapsané hodnoty.
- Nastavení v editoru přepíše motiv pro tuto jednu kartu, jako každé jiné nastavení jednotlivé karty.

Chcete-li dát motiv všem kartám Annuals najednou, nastavte tyto proměnné v části `styles` motivu, nebo globálně přes `card-mod`/vlastní CSS cílené na `annuals-card`.

**Názvy.** Každá proměnná má tvar `--annuals-<scope>-<element>-<property>`:

| Část | Hodnoty |
| --- | --- |
| **scope** (oblast) | `card` (karta jako celek), `row` (cokoli v řádku Seznamu), `timeline` (vlastní prvky rozvržení Timeline), `status` (čtyři barvy, které obě rozvržení sdílejí) |
| **element** (prvek) | vlastní název pole, vypsaný celý – `full-name-type-name`, `day-separator-label`, `vip-badge` |
| **property** (vlastnost) | `color`, `background-color`, `size`, `weight`, `style`, `transform`, `decoration`, `spacing`, `width`, `image`, `opacity`, `repeat` |

## Přehled proměnných

Kde řádek uvádí vlastnosti písma společně (`-size` / `-weight` / …), je každá samostatnou proměnnou, např. `--annuals-row-name-size` a `--annuals-row-name-weight`.

Sloupec **Od verze** se čte takto: **3.0.0** – přesně tento název funguje od 3.0.0; **3.0.0 · přejmenováno** – proměnná tehdy existovala pod jiným názvem, viz tabulky v části [Přechod z verze 3.0.0](#přechod-z-verze-300); **3.1.0** – nová, předtím nebylo co nastavit. Řádek se dvěma vydáními má dvě poloviny, které přišly v různou dobu; pozorně čtěte hlavně řádky s odznaky.

### Karta

| Proměnná | Ovlivňuje | Náhradní hodnota | Od verze |
| --- | --- | --- | --- |
| `--annuals-card-title-color` | Barva textu názvu karty | zděděno | 3.0.0 |
| `--annuals-card-title-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` | Písmo názvu karty | `1.2em` / normální | 3.0.0 · přejmenováno |
| `--annuals-card-no-events-color` | [Řádek „žádné události“](../card/) | `--secondary-text-color` | 3.1.0 |
| `--annuals-card-no-events-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` | Písmo tohoto řádku | zděděno / normální | 3.1.0 |
| `--annuals-card-background-color` / `-image` / `-size` / `-repeat` / `-opacity` | Pozadí karty | průhledné / žádné | 3.0.0 · přejmenováno |
| `--annuals-card-nav-label-color` | Období na liště [navigace v kalendáři](../card-navigation/#navigace-v-kalendáři) | `--primary-text-color` | 3.3.0 |
| `--annuals-card-nav-label-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` | Písmo tohoto období | `12px` / `500` | 3.3.0 |
| `--annuals-card-nav-button-color` / `-background-color` | Šipky, tlačítka režimů a tlačítko kalendáře na liště | `--secondary-text-color` / `--secondary-background-color` | 3.3.0 |
| `--annuals-card-nav-button-height` | Výška a nejmenší šířka každého tlačítka na liště | `26px` | 3.3.0 |
| `--annuals-card-nav-button-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` | Písmeno na tlačítkách Den, Týden, Měsíc a Rok | `11px` / `500` | 3.3.0 |
| `--annuals-card-nav-active-color` / `-background-color` | Vybraný režim a tlačítko kalendáře, dokud je aktivní jeho výběr data | `--text-primary-color` / `--primary-color` | 3.3.0 |
| `--annuals-card-add-button-color` / `--annuals-card-edit-button-color` / `--annuals-card-delete-button-color` | **+** vedle názvu a tužka a koš v řádku ([Přidávání, úpravy a mazání z karty](../card-navigation/#přidávání-úpravy-a-mazání-z-karty)) | `--secondary-text-color` | 3.3.0 |
| `--annuals-card-add-button-hover-color` / `--annuals-card-edit-button-hover-color` / `--annuals-card-delete-button-hover-color` | Tatáž tři tlačítka, dokud je nad nimi ukazatel nebo je na nich klávesnice | `--primary-color`, u koše `--error-color` | 3.3.0 |
| `--annuals-card-add-button-size` / `--annuals-card-edit-button-size` / `--annuals-card-delete-button-size` | Šířka a výška těchto tří; znak se jim přizpůsobí | `28px` pro **+**, `26px` pro dvě v řádku (`22px` na kompaktní nebo minimální kartě, `18px` v seznamu Timeline) | 3.3.0 |
| `--annuals-card-search-color` / `-background-color` / `-size` | [Vyhledávací pole](../card-navigation/#vyhledávací-pole) | `--primary-text-color` / `--secondary-background-color` / `12px` | 3.3.0 |

### Stav – společný pro obě rozvržení

| Proměnná | Ovlivňuje | Náhradní hodnota | Od verze |
| --- | --- | --- | --- |
| `--annuals-status-accent-color` | Události bez zvláštního stavu | `--primary-text-color` | 3.0.0 · přejmenováno |
| `--annuals-status-today-color` | Dnešní události | `--error-color` | 3.0.0 · přejmenováno |
| `--annuals-status-soon-color` | Události v rámci prahu „brzy“ | `--warning-color` | 3.0.0 · přejmenováno |
| `--annuals-status-past-color` | Minulé události | `--secondary-text-color` | 3.1.0 |

### Řádek – rozvržení Seznam

| Proměnná | Ovlivňuje | Náhradní hodnota | Od verze |
| --- | --- | --- | --- |
| `--annuals-row-icon-color` | Jedna pevná barva pro ikony všech řádků | vlastní barva stavu řádku | 3.1.0 |
| `--annuals-row-name-color` + písmo | [Sloupec Jméno](../card-list/#sloupce-řádku) | zděděno / normální | 3.0.0 · přejmenováno |
| `--annuals-row-last-name-color` + písmo | Sloupec Příjmení | zděděno / normální | 3.0.0 · přejmenováno |
| `--annuals-row-full-name-color` + písmo | Sloupec Celé jméno | zděděno / normální | 3.0.0 · přejmenováno |
| `--annuals-row-type-color` + písmo | Sloupec Typ | zděděno / normální | 3.0.0 · přejmenováno |
| `--annuals-row-info-name-color` / `--annuals-row-info-type-color` + písma | Dva řádky uvnitř **Jméno + typ** | zděděno / normální | 3.1.0 |
| `--annuals-row-full-name-type-name-color` / `--annuals-row-full-name-type-type-color` + písma | Dva řádky uvnitř **Celé jméno + typ** | zděděno / normální | 3.1.0 |
| `--annuals-row-badge-color` / `--annuals-row-badge-background-color` + písmo | Odznak výročí, text a pilulka | zděděno / `rgba(128, 128, 128, 0.25)` | 3.0.0 · přejmenováno |
| `--annuals-row-when-color` + písmo | Sloupec Odpočet | zděděno / normální | 3.0.0 · přejmenováno |
| `--annuals-row-date-color` + písmo | [Sloupec Datum](../card-settings/#formát-data) | zděděno / normální | 3.0.0 · přejmenováno |
| `--annuals-row-custom-text-color` + písmo | [Sloupec Vlastní text](../card-list/#sloupce-řádku) | zděděno / normální | 3.0.0 · přejmenováno |
| `--annuals-row-date-block-weekday-color` / `-day-` / `-month-` + písma | Tři řádky [bloku data](../card-list/#sloupce-řádku) | sekundární / primární / sekundární barva textu | 3.1.0 |
| `--annuals-row-accent-bar-color` / `-width` | Sloupec [Barevný proužek](../card-list/#sloupce-řádku) | vlastní barva řádku / `3px` | 3.1.0 |
| `--annuals-row-calendar-color` + písmo | Společná náhradní hodnota pro vlastní pole [události externího kalendáře](../card-settings/#externí-kalendáře) | `--secondary-text-color` | 3.0.0 · přejmenováno |
| `--annuals-row-calendar-time-color` / `-location-` / `-description-` + písma | Tato tři pole, každé zvlášť | `--annuals-row-calendar-color` | 3.1.0 |
| `--annuals-row-highlight-past-color` / `-today-` / `-soon-` | Podbarvení řádku podle stavu | `--secondary-text-color` / odpovídající barva stavu | 3.0.0 · přejmenováno |
| `--annuals-row-vip-badge-color` / `-background-color` | Odznak VIP – hvězda a kolečko za ní | bílá / `--error-color` | 3.1.0 / 3.0.0 |
| `--annuals-row-important-badge-color` / `-background-color` | Odznak Important – znak a kolečko | bílá / `--annuals-status-soon-color` | 3.1.0 / 3.0.0 |
| `--annuals-row-todo-badge-color` / `-background-color` | Špendlík [úkolu](../card-settings/#úkoly) – znak a kolečko | `--error-color` / průhledné | 3.0.0 / 3.1.0 |
| `--annuals-row-day-separator-color` / `-width` / `-style` | Čára [oddělovače dnů](../card-list/#oddělovače-dnů-týdnů-a-měsíců) | `--primary-text-color` / `1px` / tečkovaná | 3.1.0 |
| `--annuals-row-week-separator-…` / `--annuals-row-month-separator-…` | Totéž trojí, pro každou úroveň | čárkovaná / plná | 3.1.0 |
| `--annuals-row-day-separator-label-color` / `-background-color` + písmo | [Popisek](../card-list/#oddělovače-dnů-týdnů-a-měsíců) této čáry a jeho plocha | `--primary-text-color` / pozadí karty / `0.75em` | 3.1.0 |
| `--annuals-row-week-separator-label-…` / `--annuals-row-month-separator-label-…` | Totéž, pro každou úroveň | jako výše | 3.1.0 |

Další tři zapisuje karta na každý řádek, místo aby je četla z motivu, a jsou uvedeny jen proto, aby je mohlo číst pravidlo `card-mod`: `--annuals-row-resolved-icon-color`, `--annuals-row-resolved-bar-color` a `--annuals-row-resolved-text-color` obsahují to, k čemu daný řádek skutečně dospěl po [celém řetězu](../card-design/#barvy-řádků). Nastavit je z motivu nemá žádný účinek.

### Timeline

| Proměnná | Ovlivňuje | Náhradní hodnota | Od verze |
| --- | --- | --- | --- |
| `--annuals-timeline-header-color` + písmo | Věta v záhlaví | zděděno / normální | 3.0.0 |
| `--annuals-timeline-tooltip-color` + písmo | Bublina nápovědy bodu | `--secondary-text-color` / normální | 3.0.0 |
| `--annuals-timeline-list-color` + písmo | Rozbalovací seznam Podrobnosti | zděděno / normální | 3.0.0 |
| `--annuals-timeline-button-color` + písmo | Tlačítko Podrobnosti / Více | `--secondary-text-color` / normální | 3.0.0 |
| `--annuals-timeline-line-color` / `-width` / `-style` | Vodorovná osa | `--divider-color` / `4px` / plná | 3.0.0 |
| `--annuals-timeline-divider-color` / `-width` / `-style` | Svislá čára mezi minulostí a budoucností | `--divider-color` / `4px` / plná | 3.0.0 |
| `--annuals-timeline-vip-badge-color` / `--annuals-timeline-important-badge-color` / `--annuals-timeline-todo-badge-color` | Hvězda VIP / znak Important / špendlík [úkolu](../card-settings/#úkoly), na bodech, v záhlaví a v seznamu Podrobnosti | `--error-color` / `--annuals-status-soon-color` / `--error-color` | 3.0.0 · přejmenováno |

## Přechod z verze 3.0.0

Každá proměnná přešla na nové schéma názvů, takže motiv napsaný pro 3.0.0 potřebuje názvy Annuals aktualizovat. Na konfiguraci samotné karty se nic nezměnilo a žádná karta nevypadá jinak – mění se jen názvy, na které cílí motiv nebo pravidlo `card-mod`. Jak na tom jste:

| | |
| --- | --- |
| **83 názvů se nemění** | každé `--annuals-row-<field>-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing`, k tomu `--annuals-card-title-color` a čtyři proměnné textu a čar pro Timeline. Není co dělat. |
| **40 názvů se změnilo** | uvedeny níže. |
| **125 názvů je nových** | v [přehledu](#přehled-proměnných) označeny *3.1.0*. |

> **Dva z nich změnily význam, ne jen zápis.** Ve verzi 3.0.0 obarvovaly `--annuals-vip-badge-color` a `--annuals-important-badge-color` **kolečko** za odznakem a symbol na něm byl vždy bílý. Ve verzi 3.1.0 jsou obě poloviny oddělené a název bez `background` je **symbol**. Z těchto dvou se tedy musí stát `--annuals-row-vip-badge-background-color` a `--annuals-row-important-badge-background-color` – všimněte si **background** uprostřed. Kdybyste jen doplnili oblast `row`, obarvovali byste druhou polovinu, aniž byste si toho všimli. Odznaku úkolu se to netýká: jeho `-color` vždy znamenalo symbol a znamená ho dál.

**Všech 40 přejmenování**

**Barvy stavů získávají oblast `status`**

| 3.0.0 | 3.1.0 |
| --- | --- |
| `--annuals-accent-color` | `--annuals-status-accent-color` |
| `--annuals-soon-color` | `--annuals-status-soon-color` |
| `--annuals-today-color` | `--annuals-status-today-color` |

**Vlastní název a pozadí karty získávají oblast `card`**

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

**Pole řádku získávají oblast `row`, kterou jejich vlastnosti písma už měly**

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

**Odznaky Timeline mají rozvržení na začátku, jako každá jiná proměnná timeline**

| 3.0.0 | 3.1.0 |
| --- | --- |
| `--annuals-important-badge-timeline-color` | `--annuals-timeline-important-badge-color` |
| `--annuals-todo-badge-timeline-color` | `--annuals-timeline-todo-badge-color` |
| `--annuals-vip-badge-timeline-color` | `--annuals-timeline-vip-badge-color` |

**Obě poloviny odznaku se nyní jmenují podle toho, co obarvují**

| 3.0.0 | 3.1.0 |
| --- | --- |
| `--annuals-important-badge-color` | `--annuals-row-important-badge-background-color` |
| `--annuals-todo-badge-color` | `--annuals-row-todo-badge-color` |
| `--annuals-vip-badge-color` | `--annuals-row-vip-badge-background-color` |
