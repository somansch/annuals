---
title: "Importera en CSV-fil"
description: "Filens kolumner, att importera den igen och att importera enligt schema."
---

Leta upp **hubbposten ”Annuals-inställningar”** under **Inställningar → Enheter och tjänster → Annuals**, klicka på **Konfigurera** och välj **”Importera händelser” → ”CSV”**. Importen är praktisk för att ta in en hel kontaktlista på en gång i stället för att lägga till händelser en och en.

Filen behöver en rubrikrad med de här kolumnerna:

| Kolumn | Obligatorisk | Beskrivning |
|---|---|---|
| `name` | Ja | Vems händelse det är. |
| `type` | Ja | En av de interna engelska nycklarna, utan hänsyn till versaler och gemener: `birthday`, `anniversary`, `name_day`, `wedding_anniversary`, `memorial`, `pet_birthday`, `work_anniversary`, `custom`, `one_time`. Alltid på engelska, oavsett din språkinställning – översatta etiketter godtas inte här. |
| `day`, `month` | Ja | Det återkommande datumet. |
| `year` | Nej, men obligatorisk för `one_time` | Lämna tomt om det är okänt – inte tillåtet för rader med `one_time`, se [Lägga till en händelse](../events/). |
| `icon` | Nej | Namnet på en MDI-ikon (t.ex. `mdi:cake-variant`) som ersätter typens standardikon. |
| `vip` | Nej | Godtar `1`/`true`/`yes`/`y`/`x` (utan hänsyn till versaler och gemener) för att märka händelsen som VIP. Lämna annars tomt eller utelämna kolumnen. |
| `deceased` | Nej | Samma värden som `vip`, för `birthday`, `name_day`, `pet_birthday` och `wedding_anniversary`: en dag för någon som har avlidit – se [Dagar för personer som har avlidit](../special-days/#dagar-för-personer-som-har-avlidit). Utan verkan på alla andra typer. |
| `last_name` | Nej | Hålls åtskilt från `name` – se [Lägga till en händelse](../events/). |
| `end_date` | Nej | Bara rader med `one_time` – ett ISO-datum `YYYY-MM-DD` efter radens eget datum, vilket gör den till en flerdagshändelse (se [Händelser som sträcker sig över flera dagar](../one-time/#händelser-som-sträcker-sig-över-flera-dagar)). |
| `nth`, `weekday` | Nej | Bara rader med `custom`, och bara båda tillsammans – upprepningsregeln som beskrivs under [Datum som är en regel, inte en dag](../events/#datum-som-är-en-regel-inte-en-dag). `nth` är `1` till `4`, eller `-1` för den sista i månaden; `weekday` är `0` för måndag till `6` för söndag. Radens egen `month` är månaden som regeln gäller, och dess `day` läses då inte. |
| `person` | Nej | Bara de sju årliga typerna – entitets-ID:t för en `person.*` vars bild står för händelsen, se [Lägga till en händelse](../events/). |
| `interval`, `interval_unit` | Nej | Bara rader med `custom`, bara båda tillsammans och bara med ett `year` – upprepningsintervallet som beskrivs under [Datum som upprepas med några månaders eller års mellanrum](../events/#datum-som-upprepas-med-några-månaders-eller-års-mellanrum). `interval` är ett heltal, `interval_unit` är `months` eller `years`. |
| `time`, `end_time` | Nej | Bara rader med `one_time` – `HH:MM`, se [Ett klockslag](../one-time/#ett-klockslag). `end_time` behöver en `time`, och på en rad för en enda dag måste den ligga efter den. |
| `keep_after`, `keep_days` | Nej | Bara rader med `one_time` – `keep_after`, med samma värden som `vip`, behåller händelsen efter att den har passerat, `keep_days` är antalet dagar den då finns kvar (tomt: tills du tar bort den), se [Behålla en händelse efter dess datum](../one-time/#behålla-en-händelse-efter-dess-datum). |

Behåll alla kolumner även när ett värde är tomt – en rad där ett avslutande komma saknas förskjuter de följande värdena åt vänster. En rad med en cell för mycket läses utan den. Cellerna får skiljas åt med komman, semikolon eller tabbar – det som rubrikraden använder – så en fil som sparats av ett kalkylprogram som skriver semikolon importeras som den är.

```csv
name,type,day,month,year,icon,vip,last_name,end_date,nth,weekday,person,interval,interval_unit,time,end_time,deceased,keep_after,keep_days
Anna,birthday,12,4,1988,,,Miller,,,,person.anna,,,,,,,
Max,pet_birthday,3,9,2020,mdi:dog,,,,,,,,,,,,,
Acme Corp,work_anniversary,1,7,2015,,,,,,,,,,,,,,
Test Custom,custom,1,1,,mdi:test-tube,1,,,,,,,,,,,,
Family Vacation,one_time,15,7,2026,mdi:airplane,,,2026-07-29,,,,,,,,,,
Mothers Day,custom,1,5,,mdi:flower,,,,2,6,,,,,,,,
Dentist,custom,10,3,2026,mdi:tooth,,,,,,,6,months,,,,,
Concert,one_time,20,9,2026,mdi:music,,,,,,,,,20:00,22:30,,,
Moved In,one_time,1,3,2026,mdi:home,,,,,,,,,,,,1,
```

Att importera samma CSV igen senare – t.ex. en centralt underhållen fil som synkas enligt schema – skapar inga dubbletter. Varje rad matchas mot befintliga poster på typ + dag/månad + namn (inte år eller last_name, så att rätta ett felaktigt födelseår eller fylla i ett efternamn som saknades matchar fortfarande samma person); en träff uppdaterar den händelsens data på plats i stället för att lägga till en andra. Det enda undantaget är en rad vars efternamn skiljer sig från det som den matchande posten redan har: Anna Miller och Anna Smith, båda födda den 3 maj, är två personer och förblir två händelser. Det gäller bara händelser importerade från CSV – händelser som lagts till för hand berörs eller matchas aldrig av en senare import.

För schemalagda eller automatiska importer (i stället för att klicka sig igenom gränssnittet varje gång) anropar du åtgärden **`annuals.import_csv`** från en automation, ett skript eller Inställningar → Verktyg → Åtgärder. Samma kolumner och samma filbaserade hantering av dubbletter som vid import för hand. Ange CSV:n antingen som text direkt eller som en sökväg på HA-värden:

**Importera från en filsökväg**

```yaml
action: annuals.import_csv
data:
  file_path: /config/annuals/contacts.csv
```

**Importera från text direkt i åtgärden**

```yaml
action: annuals.import_csv
data:
  content: |
    name,type,day,month,year,icon,vip,last_name
    Anna,birthday,12,4,1988,,,Miller
```

`file_path` måste ligga i en katalog som är listad under `homeassistant: allowlist_external_dirs` i `configuration.yaml`. Kombinera det med en **tidsutlösare** för att hålla en centralt underhållen CSV synkad enligt schema, utan att ladda upp den på nytt för hand.
