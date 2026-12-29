---
title: "Import af en CSV-fil"
description: "Filens kolonner, import igen og import efter en tidsplan."
---

Find **hub-posten "Annuals Indstillinger"** under **Indstillinger → Enheder & tjenester → Annuals**, klik på **Konfigurér**, og vælg **"Importer begivenheder" → "CSV"**. Import er nyttig, når en hel kontaktliste skal ind på én gang i stedet for at tilføje begivenheder én for én.

Filen skal have en overskriftsrække med disse kolonner:

| Kolonne | Påkrævet | Beskrivelse |
|---|---|---|
| `name` | Ja | Hvis begivenhed det er. |
| `type` | Ja | En af de interne engelske nøgler, uden skelnen mellem store og små bogstaver: `birthday`, `anniversary`, `name_day`, `wedding_anniversary`, `memorial`, `pet_birthday`, `work_anniversary`, `custom`, `one_time`. Altid på engelsk, uanset din sprogindstilling – oversatte betegnelser accepteres ikke her. |
| `day`, `month` | Ja | Den dato, der gentages. |
| `year` | Nej, men påkrævet for `one_time` | Lad det stå tomt, hvis det er ukendt – ikke tilladt for `one_time`-rækker, se [Tilføj en begivenhed](../events/). |
| `icon` | Nej | Navnet på et MDI-ikon (f.eks. `mdi:cake-variant`), der tilsidesætter typens standard. |
| `vip` | Nej | Accepterer `1`/`true`/`yes`/`y`/`x` (uden skelnen mellem store og små bogstaver) for at markere begivenheden som VIP. Lad det ellers stå tomt, eller udelad kolonnen. |
| `deceased` | Nej | Samme værdier som `vip`, for `birthday`, `name_day`, `pet_birthday` og `wedding_anniversary`: en dag for en person, der er død – se [Dage for mennesker, der er døde](../special-days/#dage-for-mennesker-der-er-døde). Ignoreres for alle andre typer. |
| `last_name` | Nej | Holdes adskilt fra `name` – se [Tilføj en begivenhed](../events/). |
| `end_date` | Nej | Kun `one_time`-rækker – en ISO-dato `YYYY-MM-DD` efter rækkens egen dato, som gør den til en begivenhed over flere dage (se [Begivenheder, der strækker sig over flere dage](../one-time/#begivenheder-der-strækker-sig-over-flere-dage)). |
| `nth`, `weekday` | Nej | Kun `custom`-rækker, og kun begge sammen – gentagelsesreglen beskrevet under [Datoer, der er en regel, ikke en dag](../events/#datoer-der-er-en-regel-ikke-en-dag). `nth` er `1` til `4` eller `-1` for den sidste i måneden; `weekday` er `0` for mandag til `6` for søndag. Rækkens egen `month` er den måned, reglen gælder for, og dens `day` læses så ikke. |
| `person` | Nej | Kun de syv årlige typer – et `person.*`-entitets-id, hvis billede står for begivenheden, se [Tilføj en begivenhed](../events/). |
| `interval`, `interval_unit` | Nej | Kun `custom`-rækker, og kun begge sammen, og kun med et `year` – gentagelsesintervallet beskrevet under [Datoer, der gentages med få måneders eller års mellemrum](../events/#datoer-der-gentages-med-få-måneders-eller-års-mellemrum). `interval` er et helt tal, `interval_unit` er `months` eller `years`. |
| `time`, `end_time` | Nej | Kun `one_time`-rækker – `HH:MM`, se [Et tidspunkt på dagen](../one-time/#et-tidspunkt-på-dagen). `end_time` kræver et `time` og skal i en række på én dag ligge efter det. |
| `keep_after`, `keep_days` | Nej | Kun `one_time`-rækker – `keep_after`, med samme værdier som `vip`, beholder begivenheden, efter at den er forbi, `keep_days` er antallet af dage, den så bliver (tom: indtil du sletter den), se [Behold en begivenhed efter dens dato](../one-time/#behold-en-begivenhed-efter-dens-dato). |

Behold hver kolonne, også når en værdi er tom – en række, der mangler et afsluttende komma, forskyder de følgende værdier mod venstre. En række med én celle for meget læses uden den. Cellerne kan være adskilt af kommaer, semikoloner eller tabulatorer – alt efter hvad overskriftsrækken bruger – så en fil gemt af et regneark, der skriver semikoloner, kan importeres, som den er.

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

At importere den samme CSV igen senere – f.eks. en centralt vedligeholdt fil, der synkroniseres efter en tidsplan – opretter ikke dubletter. Hver række sammenlignes med eksisterende poster ud fra type + dag/måned + navn (ikke år eller last_name, så rettelsen af et forkert fødselsår eller udfyldningen af et tidligere manglende efternavn stadig finder den samme person); findes der et match, opdateres den begivenheds data på stedet i stedet for at tilføje en ny. Den ene undtagelse er en række, hvis efternavn er et andet end det, den matchende post allerede har: Anna Miller og Anna Smith, begge født den 3. maj, er to mennesker og forbliver to begivenheder. Det gælder kun for CSV-importerede begivenheder – manuelt tilføjede begivenheder røres eller matches aldrig af en senere import.

Til planlagte eller automatiserede importer (i stedet for at klikke sig gennem brugerfladen hver gang) kalder du handlingen **`annuals.import_csv`** fra en automatisering, et script eller Indstillinger → Værktøjer → Handlinger. De samme kolonner og den samme undgåelse af dubletter som ved import i hånden. Angiv CSV'en enten som tekst direkte eller som en sti på den maskine, Home Assistant kører på:

**Importer fra en filsti**

```yaml
action: annuals.import_csv
data:
  file_path: /config/annuals/contacts.csv
```

**Importer fra indhold angivet direkte**

```yaml
action: annuals.import_csv
data:
  content: |
    name,type,day,month,year,icon,vip,last_name
    Anna,birthday,12,4,1988,,,Miller
```

`file_path` skal ligge i en mappe, der er angivet under `homeassistant: allowlist_external_dirs` i `configuration.yaml`. Kombinér det med en **tidsudløser** for at holde en centralt vedligeholdt CSV synkroniseret efter en tidsplan, uden at den skal uploades igen manuelt.
