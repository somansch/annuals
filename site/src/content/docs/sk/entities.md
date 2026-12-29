---
title: "Entity"
description: "Senzor každej udalosti, kalendáre a všetky ich atribúty."
---

Každá udalosť, ktorú pridáte, je samostatná položka konfigurácie s názvom `<Type>: <Name>` (napr. „Birthday: Anna“), takže stránka integrácie sa dá zoskupovať a prehľadávať podľa typu. Jediná **centrálna položka „Nastavenia Annuals“**, vytvorená počas prvého nastavenia, vlastní zdieľané kalendáre podľa typu (a prípadné budúce entity pre viac udalostí). Okrem nástrojov uvedených v časti [Nastavenia Annuals](../settings/) nemá vlastné polia udalosti; neodstraňujte ju ručne, pokiaľ neodstraňujete celú integráciu.

| Entita | Popis |
|---|---|
| `sensor.annuals_<type>_<name>` | Jeden na udalosť. Stav je počet dní do jej najbližšieho výskytu (záporný pri jednorazovej udalosti [ponechanej po dátume](../one-time/#ponechanie-udalosti-po-dátume)); zobrazovaný názov je preložený názov udalosti s typom na začiatku (napr. „Narodeniny Anna“). Vďaka `<type>` v entity_id sa dve udalosti s rovnakým menom (napr. narodeniny a výročie svadby) nebijú; platí to pre každý typ vrátane vlastnej udalosti. |
| `calendar.annuals_<type>` | Jeden na *typ* udalosti (spolu jedenásť, so sviatkom a burzou), pomenovaný v množnom čísle (napr. „Výročia“), združuje všetky udalosti tohto typu zo všetkých vašich položiek - otvoríte ho zo vstavaného panela Kalendár. |

Atribúty senzora každej udalosti:

| Atribút | Popis |
|---|---|
| `state` | Dni do najbližšieho výskytu. |
| `type` | Jeden z `birthday`, `anniversary`, `name_day`, `wedding_anniversary`, `memorial`, `pet_birthday`, `work_anniversary`, `custom`, `one_time`, `holiday`, `market` (pozri [Burzové dni](../stock-exchange/)). |
| `type_label` | Typ vyššie preložený do nastaveného jazyka servera Home Assistant (napr. „Birthday“/„Narodeniny“) - hodí sa na skladanie viet bez vlastných pevne zapísaných označení typov. |
| `name` | Samotné meno tak, ako bolo zadané (napr. „Anna“), bez typu, ktorý je súčasťou zobrazovaného názvu entity - hodí sa na skladanie viet na paneli. |
| `last_name` | Pole **Priezvisko** tak, ako bolo zadané, alebo prázdny reťazec, ak nie je nastavené. Pri udalostiach `holiday` vždy prázdny reťazec. |
| `full_name` | `name` + `last_name` (napr. „Anna Miller“) alebo iba `name`, ak priezvisko nebolo zadané. Pri udalostiach `holiday` sa vždy rovná `name`. |
| `next_date` | Dátum (formát ISO) najbližšieho výskytu - pri udalostiach `one_time` ich pevný, neopakujúci sa dátum, ktorý sa hodí na vytvorenie odpočtu. |
| `previous_date` | Iba udalosti `holiday` a `market` - dátum (formát ISO) posledného výskytu pred dneškom, `null` pred prvým výskytom. Od neho sa na karte počíta okno **Dní do minulosti**, pretože pohyblivý sviatok nebol pred rokom v ten istý deň ako tento rok. |
| `occurrence_number` | Koľkým výskytom bude najbližší dátum (napr. `30` pri 30. narodeninách) - `null`, ak nebol zadaný rok. Pri udalostiach `holiday` a `one_time` vždy `null`, pretože ani jedna sa neopakuje tak, aby pre ňu „poradové číslo“ malo zmysel. |
| `reminder_message` | Hotová, preložená fráza odpočtu pre `state`, napr. „o 7 dní“, „Zajtra“ alebo „Dnes“ - v rovnakom jazyku ako `type_label`. |
| `day`, `month`, `year` | Dátum udalosti tak, ako bol zadaný (`year` je `null`, keď je neznámy - pri udalostiach `one_time` je nastavený vždy, pozri [Pridanie udalosti](../events/)). Netýka sa udalostí `holiday` - tam pozri `next_date`, pretože dátum štátneho sviatku sa každý rok mení. Pri udalosti `custom` s pravidlom opakovania je `day` dátum, na ktorý by sa vrátila, nie ten, na ktorom je - kam naozaj pripadne, hovorí `next_date`. |
| `weekday`, `nth` | Iba udalosti `custom` s pravidlom opakovania (pozri [Dátumy, ktoré sú pravidlom, nie dňom](../events/#dátumy-ktoré-sú-pravidlom-nie-dňom)) - `weekday` je `0` pre pondelok až `6` pre nedeľu, `nth` je `1` až `4` alebo `-1` pre posledný v mesiaci. Pri každej udalosti bez pravidla oba chýbajú, takže už samotná ich prítomnosť znamená „tento dátum je pravidlo“. |
| `interval`, `interval_unit` | Iba udalosti `custom` s intervalom opakovania (pozri [Dátumy, ktoré sa opakujú každých niekoľko mesiacov alebo rokov](../events/#dátumy-ktoré-sa-opakujú-každých-niekoľko-mesiacov-alebo-rokov)) - číslo a `months` alebo `years`. `occurrence_number` potom počíta kroky od uloženého dátumu. |
| `person`, `entity_picture` | Iba udalosti, ktoré majú zadanú **Osobu** - ID entity `person.*` a fotka tejto osoby ako vlastný obrázok senzora. |
| `time`, `end_time` | Iba udalosti `one_time` so zadaným časom - `HH:MM`, pozri [Čas dňa](../one-time/#čas-dňa). |
| `todo` | `true`, ak je k tejto udalosti práve priradená ešte otvorená položka z niektorého zoznamu úloh vybraného v časti [Nastavenia výročí](../settings/#nastavenia-výročí-automatické-míľniky), inak `false` (a vždy `false`, kým nie je vybraný žiadny zoznam). |
| `vip` | `true`, ak má táto udalosť nastavený príznak **VIP Annual**, inak `false`. |
| `deceased` | `true` pri narodeninách, meninách, narodeninách domáceho maznáčika alebo výročí svadby s príznakom **Zomrel(a)**, pri všetkom ostatnom `false` - pozri [Dni ľudí, ktorí zomreli](../special-days/#dni-ľudí-ktorí-zomreli). `reminder_message` potom znie *Bolo by to dnes*. |
| `important` | `true`, ak najbližšie poradové číslo zodpovedá niektorému z míľnikov daného typu v časti [Nastavenia výročí](../settings/#nastavenia-výročí-automatické-míľniky), inak `false` (vždy `false`, ak nebol zadaný rok, pretože niet poradového čísla, ktoré by sa dalo overiť - z toho istého dôvodu vždy `false` pri udalostiach `one_time`). |
| `category`, `country`, `subdivision`, `holiday_key` | Iba udalosti `holiday` a `market` - kategória importovaného sviatku (pozri [Import štátnych sviatkov](../holidays/)), kód krajiny (pri udalosti `market` kód trhu, napríklad `XNYS`), kód územnej jednotky (prázdny, ak nebola zvolená žiadna) a jeho stály identifikačný kľúč (napr. „New Year's Day“), ktorým sa priraďuje k svojmu skutočnému/náhradnému protikusu. Pri každom inom type `null`/chýba. |
| `observed` | Iba udalosti `holiday` - `true`, ak táto entita sleduje náhradný dátum sviatku (posunutý z víkendu), keď sa voľno naozaj drží, a nie ten skutočný, pozri [Import štátnych sviatkov](../holidays/). Pri každom inom type `false`/chýba. |
| `end_date`, `days_until_end`, `duration_days`, `in_progress`, `reminder_message_end` | Iba viacdňové jednorazové udalosti (pozri [Udalosti na viac dní](../one-time/#udalosti-na-viac-dní)) - posledný deň ako dátum ISO, odpočet k nemu, koľko dní udalosť pokrýva, či práve prebieha, a preložená fráza odpočtu pre koniec. Pri jednodňových udalostiach a pri každom inom type všetky chýbajú. |
| `days_since` | Iba jednorazové udalosti [ponechané po dátume](../one-time/#ponechanie-udalosti-po-dátume), a to až po ich skončení - dni od posledného dňa udalosti. Všade inde chýba. |
| `break_part` | Iba udalosti `holiday` - ktorou časťou viacdňových prázdnin táto entita je: `start`, `end` alebo `day` (pozri [Školské prázdniny](../holidays/#školské-prázdniny-a-iné-viacdňové-prázdniny)). Pri jednodňových sviatkoch a pri každom inom type `null`, a práve preto ich filter na tento atribút nechá na pokoji. |

Atribúty každého kalendára podľa typu (štandardné atribúty entity kalendára Home Assistant, ktoré odrážajú udalosť tohto typu, ktorá práve prebieha alebo príde ako ďalšia):

| Atribút | Popis |
|---|---|
| `state` | `on`, keď dnešok spadá do niektorej z udalostí tohto typu (po celý deň alebo pri jednorazovej udalosti s [časom](../one-time/#čas-dňa) iba počas jej vlastných hodín), inak `off`. |
| `message` | Zhrnutie udalosti zobrazené v kalendári, napr. „Anna - Birthday (26)“ (pri vlastných a jednorazových udalostiach iba meno, pretože opakovať typ alebo poradové číslo, ktoré je vždy `null`, by bolo nadbytočné). |
| `all_day` | `true`, okrem jednorazovej udalosti s časom. |
| `start_time`, `end_time` | Dátum udalosti vo formáte `YYYY-MM-DD HH:MM:SS` (začiatok o polnoci, koniec o nasledujúcej polnoci - alebo vlastné časy pri jednorazovej udalosti s časom). |
| `location`, `description` | Vždy prázdne - zatiaľ sa nevypĺňajú. |
