---
title: "Oversikt"
description: "Hva Annuals gjør, og hva det er godt for."
---

![Seks måter å lese de samme hendelsene på, side om side: listen med søkefeltet, Timeline, et kompakt kort på én linje, den minimale raden, gjøremålene det følger med på, og en agenda der kalendernavigeringen står over én datoblokk per dag](../../../assets/docs/annuals-card-summary.png)

Å holde styr på bursdager, helligdager, jubileer og andre årlige datoer betyr vanligvis enten en egen app du må huske å sjekke, eller en kalenderoppføring som bare sier «Annas bursdag» uten å fortelle at det er den 30. i år. Annuals henter dette inn i Home Assistant i stedet, så det kan vises på dashbordet ditt, mate varslingsautomasjonene du allerede har, og svare på «hvor mange dager er det til X, og hvilken i rekken er det» uten at du må føre noe for hånd hvert år.

## Hva det er godt for

- **Glem aldri mer en bursdag eller et jubileum** – få et varsel samme morgen, eller en påminnelse en uke før en milepæl, med varslingen du allerede har satt opp (mobilapp, Alexa, TTS, hva enn du bruker) eller med den medfølgende [påminnelsesblåkopien](blueprint/), som setter det opp for deg uten YAML.
- **Se med ett blikk hvilken i rekken det er** – «Anna fyller 30» i stedet for bare «Annas bursdag», regnet ut automatisk fra året du skrev inn én gang.
- **Følg med på mer enn bursdager** – helligdager, navnedager, bryllupsdager, minnedager, kjæledyrbursdager, arbeidsjubileer eller noe helt eget, hver med sitt eget ikon og sin egen samlekalender.
- **Importer helligdagene i et helt land** med noen få klikk, inndelt i kategorier (offentlige, bankfridager, skoleferier, religiøse, ...) – og velg nøyaktig dem du vil ha.
- **Vit når børsen er stengt** – importer dagene New York, London, Frankfurt, Tokyo eller et annet marked er stengt eller stenger tidligere, som [børsdager](stock-exchange/) med sin egen kalender: *New York Stock Exchange stenger kl. 13:00*, for dagen etter Thanksgiving.
- **Fremhev dem som betyr mest** – merk nær familie som **VIP** så de alltid skiller seg ut, og la runde milepæler (18., 30., 50., ...) merke seg selv som **Important** automatisk, både på det medfølgende dashbordkortet og i dine egne automasjoner.
- **Hent inn en hel kontaktliste på én gang** med import fra CSV, ICS-kalender eller vCard, i stedet for å legge til oppføringer én for én.
- **Tell ned til én enkelt dato som ikke kommer igjen** – en bestilt ferie, en avtale, en leveringsdato – med en **engangshendelse**, som rydder opp etter seg selv dagen etter at den er over.
- **Se hva som fortsatt gjenstår** – pek kortet mot gjøremålslistene dine, så får hver hendelse med et åpent gjøremål et nålemerke på ikonet, som du kan klikke på for å krysse av gjøremålet ([Gjøremål](card-settings/#gjøremål)).
- **Se alt på ett sted** – legg inn de eksisterende Home Assistant-kalenderne dine (Google, CalDAV, Local Calendar, ...) ved siden av Annuals' egne hendelser i samme dashbordkort, som en radliste, en kompakt setning på én linje eller en vannrett tidslinje.

## Slik virker det

Annuals følger med på hendelser som gjentas hvert år – bursdager, helligdager, jubileer, navnedager, bryllupsdager, minnedager eller noe helt eget – og oppgir for hver av dem hvor mange dager det er til neste gang, og hvilket nummer i rekken det blir (f.eks. noens 30. bursdag).

Hver hendelse er sin egen konfigurasjonsoppføring, det samme mønsteret Home Assistant bruker for integrasjoner av «hjelper»-typen (Generic Thermostat, Threshold, Derivative, ...). Dermed trengs det ingen egen velger i denne integrasjonen for å finne og redigere en bestemt hendelse senere – **Innstillinger → Enheter og tjenester** har allerede et søkefelt, og **Konfigurer** på en oppføring åpner skjemaet for akkurat den hendelsen, ferdig utfylt og klart til redigering.

**Spørsmål, tilbakemeldinger, eller vil du bare se hva andre bruker det til?** Bli med i diskusjonen i [tråden i Home Assistant Community](https://community.home-assistant.io/t/annuals-more-than-just-a-birthday-tracker/1017120).
