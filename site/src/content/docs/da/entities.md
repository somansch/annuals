---
title: "Entiteter"
description: "Sensoren for hver begivenhed, kalenderne og alle deres attributter."
---

Hver begivenhed, du tilføjer, er sin egen konfigurationspost med titlen `<Type>: <Name>` (f.eks. "Fødselsdag: Anna"), så integrationssiden grupperer og søger efter type. Den ene **hub-post "Annuals Indstillinger"**, der oprettes ved den første opsætning, ejer de delte kalendere pr. type (og eventuelle fremtidige entiteter på tværs af begivenheder). Den har ingen egne begivenhedsfelter ud over de værktøjer, der er opført under [Annuals Indstillinger](../settings/); slet den ikke manuelt, medmindre du fjerner hele integrationen.

| Entitet | Beskrivelse |
|---|---|
| `sensor.annuals_<type>_<name>` | Én pr. begivenhed. Tilstanden er antallet af dage til næste gang (negativt for en engangsbegivenhed, der [beholdes efter sin dato](../one-time/#behold-en-begivenhed-efter-dens-dato)); visningsnavnet er begivenhedens oversatte navn med typen foran (f.eks. "Fødselsdag Anna"). `<type>` i entity_id forhindrer, at to begivenheder med samme navn (f.eks. en fødselsdag og en bryllupsdag) støder sammen, og gælder for alle typer inklusive "Tilpasset". |
| `calendar.annuals_<type>` | Én pr. begivenheds*type* (elleve i alt med Helligdag og Børs), navngivet i flertal (f.eks. "Fødselsdage"), som samler hver begivenhed af den type på tværs af alle dine poster – åbn den fra det indbyggede betjeningspanel Kalender. |

Attributter på hver begivenheds sensor:

| Attribut | Beskrivelse |
|---|---|
| `state` | Dage til næste gang. |
| `type` | En af `birthday`, `anniversary`, `name_day`, `wedding_anniversary`, `memorial`, `pet_birthday`, `work_anniversary`, `custom`, `one_time`, `holiday`, `market` (se [Børsdage](../stock-exchange/)). |
| `type_label` | Typen ovenfor, oversat til det serversprog, der er indstillet i Home Assistant (f.eks. "Birthday"/"Geburtstag") – praktisk til at bygge sætninger uden selv at hardcode etiketter for hver type. |
| `name` | Det rene navn, som det er indtastet (f.eks. "Anna"), uden det typepræfiks, der er bagt ind i entitetens visningsnavn – praktisk til at bygge sætninger på et betjeningspanel. |
| `last_name` | Feltet **Efternavn**, som det er indtastet, eller en tom streng, hvis det ikke er angivet. Altid en tom streng for `holiday`-begivenheder. |
| `full_name` | `name` + `last_name` (f.eks. "Anna Miller") eller kun `name`, hvis intet efternavn er angivet. Altid lig med `name` for `holiday`-begivenheder. |
| `next_date` | Dato (ISO-format) for næste gang – for `one_time`-begivenheder deres faste dato, der ikke gentages, praktisk til at bygge en nedtælling. |
| `previous_date` | Kun `holiday`- og `market`-begivenheder – dato (ISO-format) for den seneste gang før i dag, `null` før den første. Det er den, kortets vindue **Dage bagud** tæller tilbage fra, da en helligdag, der flytter sig, ikke lå på dette års dag for et år siden. |
| `occurrence_number` | Hvilken gang den næste dato bliver (f.eks. `30` for en 30. fødselsdag) – `null`, når intet år er indtastet. Altid `null` for `holiday`- og `one_time`-begivenheder, da ingen af dem gentages på en måde, hvor et "jubilæumsnummer" giver mening. |
| `reminder_message` | En færdig, oversat nedtællingstekst for `state`, f.eks. "om 7 dage", "I morgen" eller "I dag" – samme sprog som `type_label`. |
| `day`, `month`, `year` | Begivenhedens dato, som den er indtastet (`year` er `null`, når det er ukendt – altid angivet for `one_time`-begivenheder, se [Tilføj en begivenhed](../events/)). Gælder ikke for `holiday`-begivenheder – se i stedet `next_date`, da en helligdags dato skifter fra år til år. For en `custom`-begivenhed med en gentagelsesregel er `day` den dato, den ville falde tilbage til, ikke den, den ligger på – `next_date` er dér, den faktisk lander. |
| `weekday`, `nth` | Kun `custom`-begivenheder med en gentagelsesregel (se [Datoer, der er en regel, ikke en dag](../events/#datoer-der-er-en-regel-ikke-en-dag)) – `weekday` er `0` for mandag til `6` for søndag, `nth` er `1` til `4` eller `-1` for den sidste i måneden. Begge mangler på hver begivenhed uden regel, så alene deres tilstedeværelse betyder "denne dato er en regel". |
| `interval`, `interval_unit` | Kun `custom`-begivenheder med et gentagelsesinterval (se [Datoer, der gentages med få måneders eller års mellemrum](../events/#datoer-der-gentages-med-få-måneders-eller-års-mellemrum)) – tallet og `months` eller `years`. `occurrence_number` tæller så trin fra den gemte dato. |
| `person`, `entity_picture` | Kun begivenheder med en **Person** – entitets-id'et for `person.*` og den persons billede som sensorens eget billede. |
| `time`, `end_time` | Kun `one_time`-begivenheder med et tidspunkt – `HH:MM`, se [Et tidspunkt på dagen](../one-time/#et-tidspunkt-på-dagen). |
| `todo` | `true`, hvis et stadig åbent punkt på en af de huskelister, der er valgt under [Annual Indstillinger](../settings/#annual-indstillinger-automatiske-milepæle), i øjeblikket er knyttet til denne begivenhed, ellers `false` (og altid `false`, så længe ingen liste er valgt). |
| `vip` | `true`, hvis markeringen **VIP Annual** er sat på denne begivenhed, ellers `false`. |
| `deceased` | `true` for en fødselsdag, navnedag, kæledyrs fødselsdag eller bryllupsdag, der er markeret **Afdød**, `false` for alt andet – se [Dage for mennesker, der er døde](../special-days/#dage-for-mennesker-der-er-døde). Dens `reminder_message` lyder så *Ville have været i dag*. |
| `important` | `true`, hvis det kommende jubilæumsnummer svarer til en af den types milepæle i [Annual Indstillinger](../settings/#annual-indstillinger-automatiske-milepæle), ellers `false` (altid `false`, når intet år er indtastet, da der ikke er noget jubilæumsnummer at kontrollere – af samme grund altid `false` for `one_time`-begivenheder). |
| `category`, `country`, `subdivision`, `holiday_key` | Kun `holiday`- og `market`-begivenheder – den importerede helligdags kategori (se [Import af helligdage](../holidays/)), landekode (en markedskode som `XNYS` for en `market`-begivenhed), kode for delregionen (tom, hvis ingen er valgt) og dens stabile identitetsnøgle (f.eks. "New Year's Day"), der bruges til at finde dens faktiske/flyttede modstykke. `null`/mangler på alle andre typer. |
| `observed` | Kun `holiday`-begivenheder – `true`, hvis denne entitet følger den dato, helligdagen i praksis holdes på (flyttet fra en weekend), og ikke den bogstavelige, se [Import af helligdage](../holidays/). `false`/mangler på alle andre typer. |
| `end_date`, `days_until_end`, `duration_days`, `in_progress`, `reminder_message_end` | Kun engangsbegivenheder over flere dage (se [Begivenheder, der strækker sig over flere dage](../one-time/#begivenheder-der-strækker-sig-over-flere-dage)) – den sidste dag som ISO-dato, nedtællingen til den, hvor mange dage begivenheden dækker, om den er i gang lige nu, og den oversatte nedtællingstekst for slutningen. Alle mangler på endagsbegivenheder og på alle andre typer. |
| `days_since` | Kun engangsbegivenheder, der [beholdes efter deres dato](../one-time/#behold-en-begivenhed-efter-dens-dato), og kun når de er forbi – dagene siden begivenhedens sidste dag. Mangler alle andre steder. |
| `break_part` | Kun `holiday`-begivenheder – hvilken del af en ferie over flere dage denne entitet er: `start`, `end` eller `day` (se [Skoleferier](../holidays/#skoleferier-og-andre-ferier-over-flere-dage)). `null` for helligdage på én dag og for alle andre typer, så et filter på den lader dem være i fred. |

Attributter på kalenderen for hver type (standardattributter for en kalenderentitet i Home Assistant, som afspejler den begivenhed af den type, der er i gang eller kommer næst):

| Attribut | Beskrivelse |
|---|---|
| `state` | `on`, når i dag ligger inden for en af denne types begivenheder (hele dagen, eller i sit eget tidsrum for en engangsbegivenhed med et [klokkeslæt](../one-time/#et-tidspunkt-på-dagen)), ellers `off`. |
| `message` | Begivenhedens resumé, som det vises i kalenderen, f.eks. "Anna - Fødselsdag (26)" (kun navnet for tilpassede begivenheder og engangsbegivenheder, da det ville være overflødigt at gentage typen eller et jubilæumsnummer, der altid er `null`). |
| `all_day` | `true`, undtagen for en engangsbegivenhed med et klokkeslæt. |
| `start_time`, `end_time` | Begivenhedens dato i formatet `YYYY-MM-DD HH:MM:SS` (starter ved midnat og slutter ved næste midnat – eller sine egne tider for en engangsbegivenhed med et klokkeslæt). |
| `location`, `description` | Altid tomme – udfyldes ikke i øjeblikket. |
