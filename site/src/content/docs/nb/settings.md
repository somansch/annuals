---
title: "Annuals-innstillinger"
description: "Milepæler, gjøremålslister, import, eksport og fjerning, på ett sted."
---

En håndfull verktøy på tvers av hendelsene – milepælsgrenser, kobling til gjøremålslister, import/eksport i bulk, oversettelser av helligdagsnavn og fjerning i bulk – ligger på ett sted, atskilt fra den enkelte hendelsen: **hub-oppføringen «Annuals-innstillinger»**, som opprettes under det [første oppsettet](../setup/). Du finner den under **Innstillinger → Enheter og tjenester → Annuals**; klikk på **Konfigurer**:

![Hub-menyen Annuals-innstillinger](../../../assets/docs/annuals-settings-summary.png)

## Annual-innstillinger (automatiske milepæler)

I tillegg til merket **VIP Annual**, som settes for hånd ([Legge til en hendelse](../events/)), kan Annuals automatisk merke en hendelse som **Important** ut fra det kommende jubileumsnummeret – f.eks. en 18., 30. eller 50. bursdag, eller en 25. bryllupsdag. Det regnes ut per hendelsestype fra en liste over milepæler, som kan redigeres under **Annuals-innstillinger → Konfigurer → Annual-innstillinger**.

Hver hendelsestype har sin egen kommaseparerte liste over jubileumsnumre (f.eks. `18,21,30,40,50,60,65,70,75,80,85,90,95,100` for bursdager), forhåndsutfylt med fornuftige kulturelle standardverdier – runde tall pluss de tradisjonelle «spesielle» bursdagene, femårssteg for arbeidsjubileer, og så videre. Rediger et felt for å endre milepælene, eller tøm det helt for å slå av gjenkjenningen av Important for den typen. Navnedager og egendefinerte hendelser har ingen kulturell skikk, så de er tomme som standard (aldri automatisk Important) med mindre du legger inn din egen liste.

Både `vip` og `important` er tilgjengelige som sensorattributter (se [Opprettede entiteter](../entities/)), og begge brukes av filtrene og merkene i det [egne dashbordkortet](../card/) – VIP er et permanent merke du setter for hånd på én hendelse; Important er automatisk og gjelder bare det bestemte året en milepæl nås.

Det samme skjemaet avsluttes med feltet **Gjøremålslister**, der du velger hvilke `todo.*`-lister som skal merke en hendelse med sine åpne gjøremål. Hver hendelsessensor får da attributtet `todo` (se [Opprettede entiteter](../entities/)) – `true` så lenge minst ett åpent gjøremål er koblet til den, ellers `false` – så en mal, en automasjon eller et hvilket som helst annet kort kan reagere på «denne hendelsen har fortsatt noe som må gjøres» uten å gå gjennom Annuals-kortet. Et gjøremål kobles på samme måte som [dashbordkortet](../card-settings/#gjøremål) gjør det: først etter forfallsdatoen, så etter om teksten nevner hendelsen (fullt navn, navn, type, jubileumsnummer); et gjøremål som passer like godt til to hendelser, kobles ikke. Attributtet oppdateres når en av de valgte listene endres, og igjen etter midnatt når den neste datoen for hver hendelse flyttes; la feltet stå tomt for å slå det av, da er `todo` ganske enkelt `false` overalt.

Dette feltet er bevisst atskilt fra dashbordkortets eget alternativ **Gjøremål**: Dette ligger på serveren og deles av alt som leser sensoren, mens kortets gjelder per kort og også gir det selve gjøremålene, som det trenger for å kunne krysse dem av. De settes vanligvis til de samme listene, men ingen av dem krever den andre.

## Importer hendelser

![Velgeren for importkilde](../../../assets/docs/annuals-settings-import.png)

Velg en kilde å importere fra – nyttig når du vil hente inn en hel kontaktliste, en kalender eller et lands helligdager på én gang i stedet for å legge til hendelser én for én:

- **[CSV](../import-csv/)** – en enkel regnearkfil, én rad per hendelse.
- **[ICS-kalender](../import-calendar/#ics-kalender)** – en eksportert bursdagskalender.
- **[vCard](../import-calendar/#vcard-fil-vcf)** – et eksportert kontaktkort, enten bursdager eller alle andre datoer på kontakten (jubileer, ...).
- **[Helligdager](../holidays/)** – helligdagene i et helt land (og eventuelt en delstat/provins).
- **[Børser](../stock-exchange/)** – dagene en børs er stengt, og dagene den stenger tidligere.

## Eksporter hendelser til CSV

Lager en CSV med alle hendelser du har lagt til eller importert fra en CSV-, ICS- eller vCard-fil, klar til å importeres igjen uendret eller beholdes som sikkerhetskopi – se [Eksportere hendelser](../export/).

## Fjern hendelser

Fjerner bare hendelsene en bestemt kilde faktisk har opprettet – **ICS-importerte**, **vCard-importerte**, **Helligdager** eller **Børser** – uten å røre hendelser som er lagt til for hånd, importert fra CSV eller kommer fra en annen kilde. Siden for hver import forklarer sin egen fjerning i sammenheng. Helligdager kan fjernes i grupper per land/region, flere samtidig, eller alle på én gang.

## Slett all Annuals-data

Fjerner permanent alle hendelsesoppføringene, de delte kalenderne og selve huben – hele integrasjonen og alt den har opprettet. Du må bekrefte et bilde med en advarsel før noe slettes; dette kan ikke angres.
