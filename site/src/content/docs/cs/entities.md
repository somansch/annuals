---
title: "Entity"
description: "Senzor každé události, kalendáře a všechny jejich atributy."
---

Každá událost, kterou přidáte, je vlastní položkou konfigurace s názvem `<Type>: <Name>` (např. „Narozeniny: Anna“), takže stránka integrace seskupuje a vyhledává podle typu. Jediná **položka hubu „Nastavení Annuals“**, vytvořená při prvním nastavení, vlastní sdílené kalendáře jednotlivých typů (a případné budoucí entity společné pro více událostí). Kromě nástrojů uvedených v části [Nastavení Annuals](../settings/) nemá žádná vlastní pole události; nemažte ji ručně, pokud neodstraňujete celou integraci.

| Entita | Popis |
|---|---|
| `sensor.annuals_<type>_<name>` | Jeden na událost. Stav je počet dní do jejího příštího výskytu (záporný u jednorázové události [ponechané po datu](../one-time/#ponechání-události-po-jejím-datu)); zobrazovaný název je přeložený název události s typem na začátku (např. „Narozeniny: Anna“). `<type>` v entity_id brání kolizi dvou událostí se stejným jménem (např. narozenin a výročí svatby) a platí pro každý typ včetně „Vlastní“. |
| `calendar.annuals_<type>` | Jeden na *typ* události (celkem jedenáct, včetně Svátku a Burzy), pojmenovaný v množném čísle (např. „Narozeniny“), shrnuje všechny události daného typu ze všech vašich položek – otevřete ho ve vestavěném panelu Kalendář. |

Atributy senzoru každé události:

| Atribut | Popis |
|---|---|
| `state` | Počet dní do příštího výskytu. |
| `type` | Jeden z `birthday`, `anniversary`, `name_day`, `wedding_anniversary`, `memorial`, `pet_birthday`, `work_anniversary`, `custom`, `one_time`, `holiday`, `market` (viz [Burzovní dny](../stock-exchange/)). |
| `type_label` | Výše uvedený typ přeložený do jazyka serveru nastaveného v Home Assistantu (např. „Birthday“/„Geburtstag“) – hodí se k sestavování vět bez pevně zapsaných vlastních označení typů. |
| `name` | Prosté jméno tak, jak bylo zadáno (např. „Anna“), bez typu, který je součástí zobrazovaného názvu entity – hodí se k sestavování vět na ovládacím panelu. |
| `last_name` | Pole **Příjmení** tak, jak bylo zadáno, nebo prázdný řetězec, pokud není vyplněno. U událostí `holiday` vždy prázdný řetězec. |
| `full_name` | `name` + `last_name` (např. „Anna Miller“), nebo jen `name`, pokud příjmení nebylo zadáno. U událostí `holiday` se vždy rovná `name`. |
| `next_date` | Datum (formát ISO) příštího výskytu – u událostí `one_time` jejich pevné, neopakující se datum, což se hodí k sestavení odpočtu. |
| `previous_date` | Jen události `holiday` a `market` – datum (formát ISO) posledního výskytu před dneškem, `null` před prvním z nich. Od něj počítá zpět okno **Dní zpět** na kartě, protože svátek, který se posouvá, nebyl před rokem ve stejný den jako letos. |
| `occurrence_number` | Kolikátý výskyt bude příští datum (např. `30` pro 30. narozeniny) – `null`, pokud nebyl zadán rok. U událostí `holiday` a `one_time` vždy `null`, protože ani jedny se neopakují způsobem, na který by se „číslo výročí“ dalo použít. |
| `reminder_message` | Hotové, přeložené znění odpočtu pro `state`, např. „za 7 dní“, „Zítra“ nebo „Dnes“ – ve stejném jazyce jako `type_label`. |
| `day`, `month`, `year` | Datum události tak, jak bylo zadáno (`year` je `null`, není-li znám – u událostí `one_time` je vždy vyplněn, viz [Přidání události](../events/)). Nevztahuje se na události `holiday` – tam viz `next_date`, protože datum svátku se rok od roku posouvá. U události `custom` s opakovacím pravidlem je `day` datum, ke kterému by se vrátila, ne to, na kterém je – kam skutečně připadá, říká `next_date`. |
| `weekday`, `nth` | Jen události `custom` s opakovacím pravidlem (viz [Data, která jsou pravidlem, ne dnem](../events/#data-která-jsou-pravidlem-ne-dnem)) – `weekday` je `0` pro pondělí až `6` pro neděli, `nth` je `1` až `4` nebo `-1` pro poslední v měsíci. U každé události bez pravidla oba chybí, takže už jejich přítomnost znamená „toto datum je pravidlo“. |
| `interval`, `interval_unit` | Jen události `custom` s intervalem opakování (viz [Data, která se opakují po několika měsících nebo letech](../events/#data-která-se-opakují-po-několika-měsících-nebo-letech)) – číslo a `months` nebo `years`. `occurrence_number` pak počítá kroky od uloženého data. |
| `person`, `entity_picture` | Jen události, kterým byla přiřazena **Osoba** – ID entity `person.*` a fotka této osoby jako vlastní obrázek senzoru. |
| `time`, `end_time` | Jen události `one_time`, kterým byl zadán čas – `HH:MM`, viz [Čas v rámci dne](../one-time/#čas-v-rámci-dne). |
| `todo` | `true`, pokud je k této události právě přiřazena dosud otevřená položka na některém ze seznamů úkolů vybraných v [Nastavení Annual](../settings/#nastavení-annual-automatické-milníky), jinak `false` (a vždy `false`, dokud není vybrán žádný seznam). |
| `vip` | `true`, pokud má tato událost nastavený příznak **VIP Annual**, jinak `false`. |
| `deceased` | `true` u narozenin, jmenin, narozenin mazlíčka nebo výročí svatby s příznakem **Zemřel(a)**, `false` u všeho ostatního – viz [Dny lidí, kteří zemřeli](../special-days/#dny-lidí-kteří-zemřeli). Její `reminder_message` pak zní *Bylo by to dnes*. |
| `important` | `true`, pokud nadcházející číslo výročí odpovídá některému z milníků daného typu v [Nastavení Annual](../settings/#nastavení-annual-automatické-milníky), jinak `false` (vždy `false`, pokud nebyl zadán rok, protože není jaké číslo výročí ověřit – ze stejného důvodu vždy `false` u událostí `one_time`). |
| `category`, `country`, `subdivision`, `holiday_key` | Jen události `holiday` a `market` – kategorie importovaného svátku (viz [Import svátků](../holidays/)), kód země (u události `market` kód trhu jako `XNYS`), kód regionu (prázdný, pokud nebyl vybrán) a jeho stálý identifikační klíč (např. „New Year's Day“), podle kterého se páruje se svým skutečným/náhradním protějškem. U každého jiného typu `null`/chybí. |
| `observed` | Jen události `holiday` – `true`, pokud tato entita sleduje prakticky dodržované (kvůli víkendu posunuté) datum svátku, ne jeho doslovné datum, viz [Import svátků](../holidays/). U každého jiného typu `false`/chybí. |
| `end_date`, `days_until_end`, `duration_days`, `in_progress`, `reminder_message_end` | Jen vícedenní jednorázové události (viz [Události, které trvají několik dní](../one-time/#události-které-trvají-několik-dní)) – poslední den jako datum ISO, odpočet k němu, kolik dní událost pokrývá, zda právě probíhá, a přeložené znění odpočtu ke konci. U jednodenních událostí a u každého jiného typu všechny chybí. |
| `days_since` | Jen jednorázové události [ponechané po datu](../one-time/#ponechání-události-po-jejím-datu), a to až po jejich skončení – počet dní od posledního dne události. Všude jinde chybí. |
| `break_part` | Jen události `holiday` – která část vícedenních prázdnin tato entita je: `start`, `end` nebo `day` (viz [Školní prázdniny](../holidays/#školní-prázdniny-a-další-vícedenní-prázdniny)). U jednodenních svátků a u každého jiného typu `null`, díky čemuž je filtr na tento atribut nechá být. |

Atributy kalendáře každého typu (standardní atributy entity kalendáře v Home Assistantu, podle toho, která událost daného typu právě probíhá nebo přijde příště):

| Atribut | Popis |
|---|---|
| `state` | `on`, když dnešek spadá do některé z událostí tohoto typu (po celý den, nebo u jednorázové události s [časem](../one-time/#čas-v-rámci-dne) jen v jejích vlastních hodinách), jinak `off`. |
| `message` | Souhrn události zobrazený v kalendáři, např. „Anna - Narozeniny (26)“ (u událostí typu Vlastní a jednorázových událostí jen název, protože opakovat typ nebo číslo výročí, které je vždy `null`, by bylo zbytečné). |
| `all_day` | `true`, kromě jednorázové události s časem. |
| `start_time`, `end_time` | Datum události ve formátu `YYYY-MM-DD HH:MM:SS` (začátek o půlnoci, konec o následující půlnoci – nebo vlastní časy u jednorázové události s časem). |
| `location`, `description` | Vždy prázdné – zatím se nevyplňují. |
