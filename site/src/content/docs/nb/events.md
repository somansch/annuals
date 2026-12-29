---
title: "Legge til en hendelse"
description: "Hendelsestypene, feltene deres, og datoer som følger en regel eller et intervall."
---

Under **Innstillinger → Enheter og tjenester** klikker du på integrasjonsflisen **«Annuals»** for å åpne listen over eksisterende oppføringer, og så på **Legg til oppføring** – én gang per hendelse. (Du går bare gjennom **Legg til integrasjon** én gang, under [oppsettet](../setup/); alle hendelser etter det legges til inne i «Annuals»-flisen.)

Det første bildet spør **hva slags hendelse dette er**, fordi svaret avgjør hva skjemaet etterpå må spørre om:

| | Slag | Dekker |
|---|---|---|
| 🎂 | **En årlig dato for noen** | Bursdag, Jubileum, Navnedag, Bryllupsdag, Minnedag, Kjæledyrbursdag, Arbeidsjubileum |
| ⏳ | **En engangshendelse** | Engangshendelse – én enkelt dato, som slettes automatisk når den er over, med mindre du beholder den |
| 🗓️ | **En egendefinert hendelse** | Egendefinert – din egen årlige dato, på en dag eller etter en [regel](#datoer-som-er-en-regel-ikke-en-dag) |

Hvert slag får deretter et skjema med bare sine egne felt, i stedet for ett skjema med alle felt og etiketter som forklarer hvilke typer de ikke gjelder for. Når du redigerer en hendelse senere, hoppes dette bildet over: Hendelsen har allerede valgt slaget sitt, så **Konfigurer** åpner skjemaet direkte.

![Det første bildet når du legger til en hendelse, med valget mellom en årlig dato for noen, en engangshendelse og en egendefinert hendelse](../../../assets/docs/annuals-add-event.png)

| Felt | Beskrivelse |
|---|---|
| **Navn** | Hvem hendelsen gjelder (f.eks. «Anna»). Blir tittelen på oppføringen og navnet på entiteten (sammen med etternavnet, hvis det er satt). |
| **Etternavn** | Valgfritt, tilbys ikke for helligdager. Lar deg holde for- og etternavn fra hverandre – f.eks. bare fornavnet i et kompakt kort, og det fulle navnet andre steder. Tilgjengelig som sensorattributtene `last_name` og `full_name` (for- og etternavn, eller bare fornavnet hvis etternavn ikke er satt), og som plassholderne `{last_name}`/`{full_name}` og egne kolonnetyper i det [egne dashbordkortet](../card/). |
| **Person** | Valgfritt, bare for de sju årlige typene. En person i Home Assistant som har bildet som står for denne hendelsen: Sensoren har det som sin `entity_picture`, [dashbordkortet](../card/) tegner det i stedet for ikonet, og [påminnelsesblåkopien](../blueprint/) legger det ved push-varselet. Et nytt bilde på personen er et nytt bilde her. |
| **Hendelsestype** | Typene dette slaget dekker – hver får et passende ikon og sin egen samlekalender. Engangshendelse og Egendefinert dekker bare én type hver, så nedtrekkslisten deres sier hvilken det er, i stedet for å gi et valg. Av samme grunn kan en hendelse ikke endres fra ett slag til et annet; slett den og legg den til på nytt. |
| **Dag** / **Måned** | Datoen som gjentas. Bevisst egne felt i stedet for en datovelger – i en datovelger måtte du ha klikket deg tilbake måned for måned for å komme til et fødselsår som 1970. En **egendefinert** hendelse kan få en regel i stedet for en dag – *den første søndagen i september* – se [Datoer som er en regel, ikke en dag](#datoer-som-er-en-regel-ikke-en-dag) nedenfor. |
| **År** | Skriv det inn direkte (ett tastetrykk i stedet for en velger). Valgfritt for en årlig eller egendefinert hendelse – la det stå tomt når det er ukjent, så skjules attributtet `occurrence_number`, siden det ikke kan regnes ut uten et startår. Påkrevd for en **engangshendelse**, som er én nøyaktig dato og ikke har noe ukjent år å la stå tomt. |
| **Sluttdato** | **Bare engangshendelser**, valgfritt – se [Hendelser som strekker seg over flere dager](../one-time/#hendelser-som-strekker-seg-over-flere-dager). |
| **Klokkeslett** / **Sluttid** | **Bare engangshendelser**, valgfritt – se [Et klokkeslett](../one-time/#et-klokkeslett). |
| **Behold etter datoen** / **Dager den beholdes** | **Bare engangshendelser**, valgfritt – se [Beholde en hendelse etter datoen](../one-time/#beholde-en-hendelse-etter-datoen). |
| **Plassering i måneden** / **Ukedag** | **Bare egendefinerte hendelser**, valgfritt, begge sammen – se [Datoer som er en regel, ikke en dag](#datoer-som-er-en-regel-ikke-en-dag). |
| **Gjentas hver** / **…måneder eller år** | **Bare egendefinerte hendelser**, valgfritt, begge sammen – se [Datoer som gjentas med noen måneders eller års mellomrom](#datoer-som-gjentas-med-noen-måneders-eller-års-mellomrom). |
| **Overstyr ikon** | Valgfritt. Home Assistants egen ikonvelger. La det stå tomt for å bruke typens standardikon. |
| **VIP Annual** | Valgfritt, av som standard. Merker akkurat denne hendelsen som VIP – uavhengig av type og jubileumsnummer, f.eks. bursdagen til et nært familiemedlem som du alltid vil at skal skille seg ut. Bare et visningsmerke: Det [egne dashbordkortet](../card/) kan filtrere på bare VIP og vise et eget merke. |
| **Avdød** | Valgfritt, av som standard, for bursdager, navnedager, kjæledyrbursdager og bryllupsdager: Personen er død. Dagen beholdes og merkes – sensoren har `deceased: true`, påminnelsen lyder *Ville ha vært i dag*, og kortet sier hva dagen ville ha vært. Se [Dagene til mennesker som er døde](../special-days/#dagene-til-mennesker-som-er-døde). |

| Type | Standardikon |
|---|---|
| Bursdag | `mdi:cake-variant` |
| Jubileum | `mdi:calendar-star` |
| Navnedag | `mdi:calendar-account` |
| Bryllupsdag | `mdi:ring` |
| Minnedag | `mdi:candle` |
| Kjæledyrbursdag | `mdi:paw` |
| Arbeidsjubileum | `mdi:briefcase` |
| Egendefinert | `mdi:calendar-heart` |
| Engangshendelse | `mdi:timer-sand` |

**Engangshendelse** skiller seg fra alle de andre typene: Den gjentas aldri, så året er påkrevd (ikke valgfritt), og det finnes verken jubileumsnummer eller milepæl i Annual-innstillinger for den. Når datoen er passert, slettes den automatisk ved neste midnatt – du trenger ikke å rydde for hånd. Den er ment for én enkelt dato du vil telle ned til, f.eks. en bestilt familieferie, som det ikke er noen grunn til å beholde når den er over. Der det finnes en grunn – en dato å telle dagene siden – slår du på [Behold etter datoen](../one-time/#beholde-en-hendelse-etter-datoen).

To typer til, **Helligdag** og **Børs**, tilbys ikke i dette skjemaet – en helligdag har ingen egen fast dag/måned/år (datoen varierer med land og år), så den opprettes bare gjennom [Importere helligdager](../holidays/), og en børsdag gjennom [sin egen import](../stock-exchange/).

For å redigere eller fjerne en hendelse etterpå finner du oppføringen under **Innstillinger → Enheter og tjenester → Annuals** og bruker **Konfigurer** (redigere) eller «⋮»-menyen (slette).

For å legge til mange hendelser på én gang i stedet for én om gangen, se [Annuals-innstillinger](../settings/).

## Datoer som er en regel, ikke en dag

Noen datoer er ikke en dato. Morsdag er den andre søndagen i mai, så den er 10. mai det ene året og 9. mai det neste; farsdag i Australia er den første søndagen i september. Slike dager er merkedager snarere enn helligdager, så databasen bak [Importere helligdager](../holidays/) har dem stort sett ikke – og en fast dag og måned ville vært riktig ett år og feil alle de andre.

Derfor kan en **egendefinert** hendelse få en regel i stedet for en dag. Skjemaet har to ekstra felt til det: **Plassering i måneden** (*Første*, *Andre*, *Tredje*, *Fjerde* eller *Siste*) og **Ukedag**. Sammen med **Måned** over dem er det hele regelen. Lar du begge stå tomme – slik skjemaet åpnes – beholder hendelsen den vanlige dagen og måneden du skrev inn, akkurat som før.

De to feltene finnes i skjemaet for egendefinerte hendelser og ikke i noe annet, og det er det man vinner på å velge slaget først. Alle de andre typene er én bestemt persons egen dato: En bursdag faller på dagen den skjedde, ikke på den andre søndagen i noe som helst.

| Merkedag | Regel |
|---|---|
| Morsdag (USA og de fleste land) | Andre søndag i mai |
| Farsdag (USA, Storbritannia, Canada) | Tredje søndag i juni |
| Farsdag (Australia, New Zealand) | Første søndag i september |
| Friendship Day (USA) | Første søndag i august |
| Sweetest Day (USA) | Tredje lørdag i oktober |

Noen merknader om grensetilfellene:

- **De to feltene hører sammen.** Setter du det ene og ikke det andre, avvises det i stedet for å brukes halvveis, så en hendelse aldri havner på en dato ingen har valgt.
- **Feltet Dag leses ikke så lenge en regel er satt** – det blir stående nøyaktig slik du skrev det, så når du tømmer regelen, er hendelsen tilbake på den datoen.
- **Det finnes ingen *femte*.** To av tre måneder har ingen femte søndag, så det ville vært et valg som i det stille ikke gir noe de fleste årene. ***Siste*** er det man mener når man leter etter den, og det er en egen regel: *siste mandag i mai* er den fjerde mandagen noen år og den femte andre år.
- **Valentinsdagen er ingen kandidat**, selv om den ser slik ut – den er 14. februar hvert år. Legg den til som en egendefinert hendelse med dag og måned, som før.
- **To former kan en slik regel ikke uttrykke**: en dato som telles fra en annen (Black Friday er dagen etter Thanksgiving; valgdagen i USA er tirsdagen etter den første mandagen i november), og alt som er knyttet til påsken, som flytter seg etter sin egen beregning. Begge trenger fortsatt en fast dato hvert år, eller en egen kalender.
- **Helligdager som *finnes* i helligdagsdatabasen, påvirkes ikke.** Thanksgiving, Memorial Day og resten finner allerede sin egen dato hvert år – importer dem som vanlig, så gjelder ingenting av dette for dem.

Sensoren oppgir hvor regelen havnet i `next_date`, som for alle hendelser, og har selve regelen i attributtene `weekday` (mandag = 0) og `nth` (`-1` for siste). En hendelse uten regel har ingen av dem og er uendret på alle måter.

## Datoer som gjentas med noen måneders eller års mellomrom

Ikke alt som er verdt en nedtelling, kommer én gang i året. Tannlegen vil se deg hver sjette måned, bilen skal til kontroll annethvert år, passet fornyes hvert tiende – og en hendelse formet som en bursdag, som gjentas på sin dag hvert år, kan ikke uttrykke det. Derfor kan en **egendefinert** hendelse få et intervall i stedet: **Gjentas hver** med et tall, og **…måneder eller år** ved siden av. Sammen med dag, måned og år over dem er det hele regelen – *fra 10. mars 2026, hver 6. måned* – og hendelsen faller på 10. september 2026, 10. mars 2027 og så videre, med dagen i måneden beholdt og trukket tilbake til månedens siste dag når måneden ikke har noen 31.

Det som følger av det:

- **Året trengs.** Et intervall telles fra den lagrede datoen, og en dato uten år har ingenting å telle fra – skjemaet sier det i stedet for å gjette.
- **Jubileumsnummeret teller steg**, ikke år: Den lagrede datoen er 0, ett intervall senere er 1. Både merket på kortet og `occurrence_number` på sensoren leses slik, og [milepælene](../settings/#annual-innstillinger-automatiske-milepæler) for Egendefinert gjelder for det som for alle andre tall.
- **Ikke sammen med en regel.** *Hver 6. måned* og *den første søndagen i måneden* er to ulike former for gjentakelse; skjemaet avviser begge samtidig.
- **Kalenderen viser hvert steg i tidsrommet** – en hendelse hver sjette måned to ganger i året, en hvert femte år stort sett ikke i det hele tatt – og [kalendernavigeringen](../card-navigation/#kalendernavigering) i [dashbordkortet](../card/) gjør det samme når du blar gjennom månedene.
- **CSV-filen har det med** som to kolonner, `interval` og `interval_unit` – se [Importere hendelser fra en CSV-fil](../import-csv/).

Sensoren oppgir `interval` og `interval_unit` som attributter, som mangler på alle hendelser uten intervall. Lar du begge feltene stå tomme, beholder hendelsen dagen sin én gang i året, akkurat som før.
