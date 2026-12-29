---
title: "Entiteter"
description: "Sensoren til hver hendelse, kalenderne, og alle attributtene deres."
---

Hver hendelse du legger til, er sin egen konfigurasjonsoppføring med tittelen `<Type>: <Name>` (f.eks. «Bursdag: Anna»), så integrasjonssiden grupperer og søker etter type. Den ene **hub-oppføringen «Annuals-innstillinger»**, som opprettes under det første oppsettet, eier de delte kalenderne per type (og eventuelle fremtidige entiteter på tvers av hendelser). Den har ingen egne hendelsesfelt utover verktøyene som er oppført under [Annuals-innstillinger](../settings/); ikke slett den for hånd med mindre du fjerner hele integrasjonen.

| Entitet | Beskrivelse |
|---|---|
| `sensor.annuals_<type>_<name>` | Én per hendelse. Tilstanden er antall dager til neste gang (negativt for en engangshendelse som [beholdes etter datoen](../one-time/#beholde-en-hendelse-etter-datoen)); visningsnavnet er det oversatte hendelsesnavnet med typen først (f.eks. «Bursdag Anna»). `<type>` i entitets-ID-en hindrer at to hendelser med samme navn (f.eks. en bursdag og en bryllupsdag) kolliderer, og gjelder alle typer, også «Egendefinert». |
| `calendar.annuals_<type>` | Én per *hendelsestype* (elleve i alt, med Helligdag og Børs), med navn i flertall (f.eks. «Bursdager»), som samler alle hendelser av den typen på tvers av alle oppføringene dine – åpne den fra det innebygde kalenderdashbordet. |

Attributter på sensoren til hver hendelse:

| Attributt | Beskrivelse |
|---|---|
| `state` | Dager til neste gang. |
| `type` | En av `birthday`, `anniversary`, `name_day`, `wedding_anniversary`, `memorial`, `pet_birthday`, `work_anniversary`, `custom`, `one_time`, `holiday`, `market` (se [Børsdager](../stock-exchange/)). |
| `type_label` | Typen over, oversatt til serverspråket som er satt i Home Assistant (f.eks. «Birthday»/«Geburtstag») – praktisk når du vil bygge setninger uten å skrive inn egne navn for hver type. |
| `name` | Det rene navnet slik det ble skrevet inn (f.eks. «Anna»), uten typen foran som står i entitetens visningsnavn – praktisk når du vil bygge setninger på et dashbord. |
| `last_name` | Feltet **Etternavn** slik det ble skrevet inn, eller en tom streng hvis det ikke er satt. Alltid en tom streng for `holiday`-hendelser. |
| `full_name` | `name` + `last_name` (f.eks. «Anna Miller»), eller bare `name` hvis etternavn ikke er satt. Alltid lik `name` for `holiday`-hendelser. |
| `next_date` | Dato (ISO-format) for neste gang – for `one_time`-hendelser den faste datoen som ikke gjentas, praktisk for å bygge en nedtelling. |
| `previous_date` | Bare `holiday`- og `market`-hendelser – dato (ISO-format) for siste gang før i dag, `null` før den første. Det er denne kortets vindu **Dager tilbake** teller tilbake fra, siden en helligdag som flytter seg, ikke falt på årets dag for et år siden. |
| `occurrence_number` | Hvilket nummer i rekken den neste datoen blir (f.eks. `30` for en 30. bursdag) – `null` når det ikke er skrevet inn noe år. Alltid `null` for `holiday`- og `one_time`-hendelser, siden ingen av dem gjentas på en måte der et nummer i rekken gir mening. |
| `reminder_message` | En ferdig, oversatt nedtellingsfrase for `state`, f.eks. «om 7 dager», «I morgen» eller «I dag» – samme språk som `type_label`. |
| `day`, `month`, `year` | Datoen til hendelsen slik den ble skrevet inn (`year` er `null` når det er ukjent – alltid satt for `one_time`-hendelser, se [Legge til en hendelse](../events/)). Gjelder ikke `holiday`-hendelser – se `next_date` i stedet, siden datoen til en helligdag varierer fra år til år. På en `custom`-hendelse med en gjentakelsesregel er `day` datoen den ville falt tilbake til, ikke den den er på – `next_date` er der den faktisk havner. |
| `weekday`, `nth` | Bare `custom`-hendelser med en gjentakelsesregel (se [Datoer som er en regel, ikke en dag](../events/#datoer-som-er-en-regel-ikke-en-dag)) – `weekday` er `0` for mandag til `6` for søndag, `nth` er `1` til `4` eller `-1` for den siste i måneden. Begge mangler på alle hendelser uten regel, så bare det at de finnes, betyr «denne datoen er en regel». |
| `interval`, `interval_unit` | Bare `custom`-hendelser med et gjentakelsesintervall (se [Datoer som gjentas med noen måneders eller års mellomrom](../events/#datoer-som-gjentas-med-noen-måneders-eller-års-mellomrom)) – tallet og `months` eller `years`. `occurrence_number` teller da steg fra den lagrede datoen. |
| `person`, `entity_picture` | Bare hendelser som har fått en **Person** – entitets-ID-en til `person.*`, og personens bilde som sensorens eget bilde. |
| `time`, `end_time` | Bare `one_time`-hendelser som har fått et klokkeslett – `HH:MM`, se [Et klokkeslett](../one-time/#et-klokkeslett). |
| `todo` | `true` hvis et åpent gjøremål på en av gjøremålslistene som er valgt under [Annual-innstillinger](../settings/#annual-innstillinger-automatiske-milepæler), for øyeblikket er koblet til denne hendelsen, ellers `false` (og alltid `false` så lenge ingen liste er valgt). |
| `vip` | `true` hvis merket **VIP Annual** er satt på denne hendelsen, ellers `false`. |
| `deceased` | `true` på en bursdag, navnedag, kjæledyrbursdag eller bryllupsdag merket **Avdød**, `false` på alt annet – se [Dagene til mennesker som er døde](../special-days/#dagene-til-mennesker-som-er-døde). `reminder_message` lyder da *Ville ha vært i dag*. |
| `important` | `true` hvis det kommende jubileumsnummeret er en av typens milepæler i [Annual-innstillinger](../settings/#annual-innstillinger-automatiske-milepæler), ellers `false` (alltid `false` når det ikke er skrevet inn noe år, siden det da ikke finnes noe jubileumsnummer å sjekke – og av samme grunn alltid `false` for `one_time`-hendelser). |
| `category`, `country`, `subdivision`, `holiday_key` | Bare `holiday`- og `market`-hendelser – kategorien til den importerte helligdagen (se [Importere helligdager](../holidays/)), landskoden (en markedskode som `XNYS` for en `market`-hendelse), koden for delregionen (tom hvis ingen er valgt) og den stabile identitetsnøkkelen (f.eks. «New Year's Day») som brukes til å koble den faktiske og den flyttede utgaven. `null`/mangler på alle andre typer. |
| `observed` | Bare `holiday`-hendelser – `true` hvis denne entiteten følger den flyttede datoen helligdagen i praksis markeres på (flyttet fra helgen), og ikke den bokstavelige, se [Importere helligdager](../holidays/). `false`/mangler på alle andre typer. |
| `end_date`, `days_until_end`, `duration_days`, `in_progress`, `reminder_message_end` | Bare engangshendelser over flere dager (se [Hendelser som strekker seg over flere dager](../one-time/#hendelser-som-strekker-seg-over-flere-dager)) – den siste dagen som ISO-dato, nedtellingen til den, hvor mange dager hendelsen dekker, om den pågår akkurat nå, og den oversatte nedtellingsfrasen for slutten. Alle mangler på éndagshendelser og på alle andre typer. |
| `days_since` | Bare engangshendelser som [beholdes etter datoen](../one-time/#beholde-en-hendelse-etter-datoen), og bare når de er over – dagene siden hendelsens siste dag. Mangler alle andre steder. |
| `break_part` | Bare `holiday`-hendelser – hvilken del av en flerdagers ferie denne entiteten er: `start`, `end` eller `day` (se [Skoleferier](../holidays/#skoleferier-og-andre-flerdagers-ferier)). `null` på éndags helligdager og på alle andre typer, og det er det som gjør at et filter på den lar dem være i fred. |

Attributter på hver kalender per type (standardattributtene til en kalenderentitet i Home Assistant, som gjenspeiler hendelsen som pågår eller kommer neste gang for den typen):

| Attributt | Beskrivelse |
|---|---|
| `state` | `on` når i dag faller innenfor en av hendelsene av denne typen (hele dagen, eller i sitt eget tidsrom for en engangshendelse med et [klokkeslett](../one-time/#et-klokkeslett)), ellers `off`. |
| `message` | Sammendraget av hendelsen som vises i kalenderen, f.eks. «Anna - Bursdag (26)» (bare navnet for egendefinerte hendelser og engangshendelser, siden det ville vært overflødig å gjenta typen eller et jubileumsnummer som alltid er `null`). |
| `all_day` | `true`, unntatt for en engangshendelse med et klokkeslett. |
| `start_time`, `end_time` | Datoen til hendelsen, i formatet `YYYY-MM-DD HH:MM:SS` (start ved midnatt, slutt ved neste midnatt – eller sine egne tider for en engangshendelse med et klokkeslett). |
| `location`, `description` | Alltid tomme – fylles ikke ut foreløpig. |
