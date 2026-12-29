---
title: "Importere en CSV-fil"
description: "Kolonnene i filen, ny import av den, og import etter en tidsplan."
---

Finn **hub-oppføringen «Annuals-innstillinger»** under **Innstillinger → Enheter og tjenester → Annuals**, klikk på **Konfigurer**, og velg **«Importer hendelser» → «CSV»**. Importen er nyttig når du vil hente inn en hel kontaktliste på én gang i stedet for å legge til hendelser én for én.

Filen trenger en overskriftsrad med disse kolonnene:

| Kolonne | Påkrevd | Beskrivelse |
|---|---|---|
| `name` | Ja | Hvem hendelsen gjelder. |
| `type` | Ja | En av de interne engelske nøklene, uten hensyn til store og små bokstaver: `birthday`, `anniversary`, `name_day`, `wedding_anniversary`, `memorial`, `pet_birthday`, `work_anniversary`, `custom`, `one_time`. Alltid engelsk, uansett språkinnstilling – oversatte navn godtas ikke her. |
| `day`, `month` | Ja | Datoen som gjentas. |
| `year` | Nei, bortsett fra at det er påkrevd for `one_time` | La det stå tomt hvis det er ukjent – ikke tillatt for `one_time`-rader, se [Legge til en hendelse](../events/). |
| `icon` | Nei | Navnet på et MDI-ikon (f.eks. `mdi:cake-variant`) som overstyrer typens standardikon. |
| `vip` | Nei | Godtar `1`/`true`/`yes`/`y`/`x` (uten hensyn til store og små bokstaver) for å merke hendelsen som VIP. La det ellers stå tomt, eller utelat kolonnen. |
| `deceased` | Nei | Samme verdier som `vip`, for `birthday`, `name_day`, `pet_birthday` og `wedding_anniversary`: en dag for noen som er død – se [Dagene til mennesker som er døde](../special-days/#dagene-til-mennesker-som-er-døde). Ses bort fra på alle andre typer. |
| `last_name` | Nei | Holdes atskilt fra `name` – se [Legge til en hendelse](../events/). |
| `end_date` | Nei | Bare `one_time`-rader – en ISO-dato `YYYY-MM-DD` etter radens egen dato, som gjør den til en flerdagshendelse (se [Hendelser som strekker seg over flere dager](../one-time/#hendelser-som-strekker-seg-over-flere-dager)). |
| `nth`, `weekday` | Nei | Bare `custom`-rader, og bare begge sammen – gjentakelsesregelen som er beskrevet under [Datoer som er en regel, ikke en dag](../events/#datoer-som-er-en-regel-ikke-en-dag). `nth` er `1` til `4`, eller `-1` for den siste i måneden; `weekday` er `0` for mandag til `6` for søndag. Radens egen `month` er måneden regelen gjelder for, og `day` leses da ikke. |
| `person` | Nei | Bare de sju årlige typene – entitets-ID-en til en `person.*` som har bildet som står for hendelsen, se [Legge til en hendelse](../events/). |
| `interval`, `interval_unit` | Nei | Bare `custom`-rader, bare begge sammen, og bare med et `year` – gjentakelsesintervallet som er beskrevet under [Datoer som gjentas med noen måneders eller års mellomrom](../events/#datoer-som-gjentas-med-noen-måneders-eller-års-mellomrom). `interval` er et heltall, `interval_unit` er `months` eller `years`. |
| `time`, `end_time` | Nei | Bare `one_time`-rader – `HH:MM`, se [Et klokkeslett](../one-time/#et-klokkeslett). `end_time` trenger en `time`, og på en éndagsrad må den være etter den. |
| `keep_after`, `keep_days` | Nei | Bare `one_time`-rader – `keep_after`, med samme verdier som `vip`, beholder hendelsen etter at den er over, `keep_days` er antall dager den da blir stående (tom: til du sletter den), se [Beholde en hendelse etter datoen](../one-time/#beholde-en-hendelse-etter-datoen). |

Behold alle kolonnene selv når en verdi er tom – en rad som mangler et avsluttende komma, forskyver de neste verdiene mot venstre. En rad med én celle for mye leses uten den. Cellene kan være atskilt med komma, semikolon eller tabulator – det overskriftsraden bruker – så en fil lagret av et regneark som skriver semikolon, importeres som den er.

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

Importerer du den samme CSV-en på nytt senere – f.eks. en sentralt vedlikeholdt fil som synkroniseres etter en tidsplan – lages det ikke duplikater av hendelsene. Hver rad sammenlignes med eksisterende oppføringer på type + dag/måned + navn (ikke år eller last_name, så den samme personen gjenkjennes fortsatt når du retter et galt fødselsår eller fyller ut et etternavn som manglet); ved treff oppdateres dataene til den hendelsen på stedet i stedet for at det legges til en ny. Det ene unntaket er en rad der etternavnet er et annet enn det oppføringen allerede har: Anna Miller og Anna Smith, begge født 3. mai, er to mennesker og forblir to hendelser. Dette gjelder bare hendelser importert fra CSV – hendelser som er lagt til for hånd, blir aldri rørt eller sammenlignet ved en senere import.

For planlagte eller automatiserte importer (i stedet for å klikke seg gjennom grensesnittet hver gang) kaller du handlingen **`annuals.import_csv`** fra en automasjon, et skript eller Innstillinger → Verktøy → Handlinger. De samme kolonnene og den samme håndteringen av duplikater som ved import for hånd. Oppgi CSV-en enten som tekst eller som en filbane på HA-verten:

**Importere fra en filbane**

```yaml
action: annuals.import_csv
data:
  file_path: /config/annuals/contacts.csv
```

**Importere fra tekstinnhold**

```yaml
action: annuals.import_csv
data:
  content: |
    name,type,day,month,year,icon,vip,last_name
    Anna,birthday,12,4,1988,,,Miller
```

`file_path` må ligge i en mappe som står oppført under `homeassistant: allowlist_external_dirs` i `configuration.yaml`. Kombiner dette med en **tidsutløser** for å holde en sentralt vedlikeholdt CSV synkronisert etter en tidsplan, uten å laste den opp på nytt for hånd.
