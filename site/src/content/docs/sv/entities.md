---
title: "Entiteter"
description: "Varje händelses sensor, kalendrarna och alla deras attribut."
---

Varje händelse du lägger till är en egen konfigurationspost med titeln `<Type>: <Name>` (t.ex. ”Födelsedag: Anna”), så att integrationens sida grupperar och söker efter typ. Den enda **hubbposten ”Annuals-inställningar”**, som skapas under den första konfigurationen, äger de gemensamma kalendrarna per typ (och eventuella framtida entiteter som gäller flera händelser). Den har inga egna händelsefält utöver verktygen under [Annuals-inställningar](../settings/); ta inte bort den för hand om du inte tar bort hela integrationen.

| Entitet | Beskrivning |
|---|---|
| `sensor.annuals_<type>_<name>` | En per händelse. Tillståndet är antalet dagar till nästa gång (negativt på en engångshändelse som [behålls efter sitt datum](../one-time/#behålla-en-händelse-efter-dess-datum)); visningsnamnet är händelsens namn med den översatta typen framför (t.ex. ”Födelsedag Anna”). `<type>` i entity_id hindrar två händelser med samma namn (t.ex. en födelsedag och en bröllopsdag) från att krocka, och gäller varje typ, även ”Anpassad”. |
| `calendar.annuals_<type>` | En per händelse*typ* (elva totalt, med Helgdag och Börs), med namnet i plural (t.ex. ”Födelsedagar”), som samlar varje händelse av den typen från alla dina poster – öppna den från den inbyggda kalenderpanelen. |

Attribut på varje händelses sensor:

| Attribut | Beskrivning |
|---|---|
| `state` | Dagar till nästa gång. |
| `type` | Ett av `birthday`, `anniversary`, `name_day`, `wedding_anniversary`, `memorial`, `pet_birthday`, `work_anniversary`, `custom`, `one_time`, `holiday`, `market` (se [Börsdagar](../stock-exchange/)). |
| `type_label` | Typen ovan, översatt till det serverspråk som är inställt i Home Assistant (t.ex. ”Birthday”/”Födelsedag”) – praktiskt för att bygga meningar utan att hårdkoda egna etiketter per typ. |
| `name` | Det rena namnet som det skrevs in (t.ex. ”Anna”), utan typen som är inbakad i entitetens visningsnamn – praktiskt för att bygga meningar på en dashboard. |
| `last_name` | Fältet **Efternamn** som det skrevs in, eller en tom sträng om det inte är angivet. Alltid en tom sträng för `holiday`-händelser. |
| `full_name` | `name` + `last_name` (t.ex. ”Anna Miller”), eller bara `name` om inget efternamn angavs. Alltid lika med `name` för `holiday`-händelser. |
| `next_date` | Datum (ISO-format) för nästa gång – för `one_time`-händelser deras fasta, icke återkommande datum, praktiskt för att bygga en nedräkning. |
| `previous_date` | Bara `holiday`- och `market`-händelser – datum (ISO-format) för den senaste gången före idag, `null` före den första. Det är detta som kortets fönster **Dagar bakåt** räknar tillbaka från, eftersom en helgdag som flyttar sig inte låg på årets dag för ett år sedan. |
| `occurrence_number` | Vilken gång i ordningen nästa datum blir (t.ex. `30` för en 30:e födelsedag) – `null` när inget år angavs. Alltid `null` för `holiday`- och `one_time`-händelser, eftersom ingen av dem återkommer på ett sätt där ”ordningsnummer” är tillämpligt. |
| `reminder_message` | En färdig, översatt nedräkningsfras för `state`, t.ex. ”om 7 dagar”, ”Imorgon” eller ”Idag” – på samma språk som `type_label`. |
| `day`, `month`, `year` | Händelsens datum som det skrevs in (`year` är `null` när det är okänt – alltid angivet för `one_time`-händelser, se [Lägga till en händelse](../events/)). Gäller inte `holiday`-händelser – se `next_date` i stället, eftersom en allmän helgdags datum skiljer sig från år till år. På en `custom`-händelse med en upprepningsregel är `day` datumet den skulle falla tillbaka till, inte det den infaller på – `next_date` är där den faktiskt hamnar. |
| `weekday`, `nth` | Bara `custom`-händelser med en upprepningsregel (se [Datum som är en regel, inte en dag](../events/#datum-som-är-en-regel-inte-en-dag)) – `weekday` är `0` för måndag till `6` för söndag, `nth` är `1` till `4` eller `-1` för den sista i månaden. Båda saknas på varje händelse utan regel, så bara deras närvaro betyder ”det här datumet är en regel”. |
| `interval`, `interval_unit` | Bara `custom`-händelser med ett upprepningsintervall (se [Datum som upprepas med några månaders eller års mellanrum](../events/#datum-som-upprepas-med-några-månaders-eller-års-mellanrum)) – talet och `months` eller `years`. `occurrence_number` räknar då steg från det sparade datumet. |
| `person`, `entity_picture` | Bara händelser som har fått en **Person** – entitets-ID:t för `person.*`, och den personens bild som sensorns egen bild. |
| `time`, `end_time` | Bara `one_time`-händelser som har fått en tid – `HH:MM`, se [Ett klockslag](../one-time/#ett-klockslag). |
| `todo` | `true` om en ännu öppen uppgift på någon av att-göra-listorna som valts under [Annual-inställningar](../settings/#annual-inställningar-automatiska-milstolpar) just nu är matchad mot händelsen, annars `false` (och alltid `false` när ingen lista är vald). |
| `vip` | `true` om flaggan **VIP Annual** är satt på händelsen, annars `false`. |
| `deceased` | `true` på en födelsedag, namnsdag, husdjursfödelsedag eller bröllopsdag som är märkt **Avliden**, `false` på allt annat – se [Dagar för personer som har avlidit](../special-days/#dagar-för-personer-som-har-avlidit). Dess `reminder_message` lyder då *Skulle ha varit idag*. |
| `important` | `true` om det kommande ordningsnumret motsvarar en av den typens milstolpar i [Annual-inställningar](../settings/#annual-inställningar-automatiska-milstolpar), annars `false` (alltid `false` när inget år angavs, eftersom det då inte finns något ordningsnummer att kontrollera – av samma skäl alltid `false` för `one_time`-händelser). |
| `category`, `country`, `subdivision`, `holiday_key` | Bara `holiday`- och `market`-händelser – den importerade helgdagens kategori (se [importen av helgdagar](../holidays/)), landskod (en marknadskod som `XNYS` för en `market`-händelse), delregionens kod (tom om ingen valdes) och dess oföränderliga identitetsnyckel (t.ex. ”New Year's Day”) som används för att matcha dess faktiska/flyttade motsvarighet. `null`/saknas på alla andra typer. |
| `observed` | Bara `holiday`-händelser – `true` om entiteten följer helgdagens i praktiken flyttade datum (flyttat från en helg) i stället för det faktiska, se [importen av helgdagar](../holidays/). `false`/saknas på alla andra typer. |
| `end_date`, `days_until_end`, `duration_days`, `in_progress`, `reminder_message_end` | Bara engångshändelser på flera dagar (se [Händelser som sträcker sig över flera dagar](../one-time/#händelser-som-sträcker-sig-över-flera-dagar)) – den sista dagen som ISO-datum, nedräkningen till den, hur många dagar händelsen omfattar, om den pågår just nu, och den översatta nedräkningsfrasen för slutet. Alla saknas på händelser på en dag och på alla andra typer. |
| `days_since` | Bara engångshändelser som [behålls efter sitt datum](../one-time/#behålla-en-händelse-efter-dess-datum), och bara när de har passerat – dagarna sedan händelsens sista dag. Saknas överallt annars. |
| `break_part` | Bara `holiday`-händelser – vilken del av ett lov på flera dagar entiteten är: `start`, `end` eller `day` (se [Skollov](../holidays/#skollov-och-andra-lov-på-flera-dagar)). `null` på helgdagar på en dag och på alla andra typer, och det är det som låter ett filter på attributet lämna dem i fred. |

Attribut på varje kalender per typ (Home Assistants vanliga attribut för kalenderentiteter, som visar den händelse som pågår eller kommer härnäst för den typen):

| Attribut | Beskrivning |
|---|---|
| `state` | `on` när idag ligger inom en av den typens händelser (hela dagen, eller under sina egna timmar för en engångshändelse med ett [klockslag](../one-time/#ett-klockslag)), annars `off`. |
| `message` | Händelsens sammanfattning som den visas i kalendern, t.ex. ”Anna - Födelsedag (26)” (bara namnet för Anpassad och Engångshändelse, eftersom det vore överflödigt att upprepa typen eller ett ordningsnummer som alltid är `null`). |
| `all_day` | `true`, utom för en engångshändelse med ett klockslag. |
| `start_time`, `end_time` | Händelsens datum i formatet `YYYY-MM-DD HH:MM:SS` (start vid midnatt, slut vid nästa midnatt – eller sina egna tider för en engångshändelse med ett klockslag). |
| `location`, `description` | Alltid tomma – fylls för närvarande inte i. |
