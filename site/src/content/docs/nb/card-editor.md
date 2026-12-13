---
title: "Den visuelle editoren"
description: "Hvordan editoren er bygd opp, og hvorfor den bare viser en del av seg selv."
---

![Den visuelle editoren til Annuals-kortet](../../../assets/docs/annuals-card-editor.png)

Editoren er delt i to paneler. **Innstillinger** har det kortet viser – **Generelt** (tittel, språk, datoformat), **Hendelser** (hvilke typer som er med, helligdager, gjøremål, eksterne kalendere) og **Periode** (dager fremover, dager tilbake, «snart»-terskelen). **Layout** har hvordan det ser ut – **Generelt** (liste eller tidslinje, og hendelsesfiltrene), **Listevisning** (radkolonnene, skillelinjer, handlinger ved trykk), **Timeline**, **Design** (én blokk per element: fargen, skriften, stilen), **Fremheving** (merker og fargene per status) og **Kortbakgrunn**.

Det er mange innstillinger, og et skjema med alle på én gang ville vært ubrukelig. Derfor viser editoren bare det kortet ditt faktisk kan bruke, og ingenting annet. I fanene **Design** og **Fremheving** foldes dessuten hver blokk sammen til én linje: Fanen viser hva som kan stilles inn, og et klikk på en linje åpner den – fargen og skriften til et element i Design, fargene til en hendelsestype eller en innebygd kalender lenger ned i den samme fanen, ikonet og fargene til et merke eller en status' egne farger i Fremheving. Når du åpner en, lukkes den forrige. Bryterne som sitter på en slik linje, virker fortsatt som brytere, så et merke slås fortsatt på og plasseres fra linjen som har navnet dets. En kontroll vises når én av to ting stemmer:

- **Dataene finnes.** Innstillingene Klokkeslett, Sted og Beskrivelse venter til en [ekstern kalender](../card-settings/#eksterne-kalendere) er lagt inn; gjøremålsfilteret og -merket venter på en [gjøremålsliste](../card-settings/#gjøremål); helligdagsinnstillingene venter på at helligdager er blant de valgte hendelsestypene, og hver hendelsestype får sin egen blokk bare så lenge typen er valgt.
- **Funksjonen er slått på.** Et fargefelt vises når dets egen bryter er på; blokken for Aksentstripe vises når den kolonnen er i raden; de tre linjene til Datoblokk vises sammen med kolonnen Datoblokk; alle innstillinger som bare gjelder listen, forsvinner i Timeline-oppsettet, og omvendt; og hele Timeline-panelet krymper til en merknad på én linje mens kortet er i listeoppsettet.

To regler hindrer at dette skjuler noe du fortsatt trenger. **Alt du faktisk har konfigurert, forblir synlig**, også etter at kilden er borte – fjern en gjøremålsliste, og gjøremålsinnstillingene du hadde satt, er der fortsatt, klare for den neste. Og en `{placeholder}` i en [kolonne med egendefinert tekst](../card-list/#radkolonner) teller som bruk av det feltet, så `{name} turns {occurrence}` gjør at oppføringene Navn og Jubileum blir stående i Design.

Hver rad har en **«i»** med en setning om hva den gjør, så du slipper å gjette ut fra navnet alene.

## Hvor du finner hva

| Sted i editoren | Beskrevet i |
| --- | --- |
| Innstillinger → **Generelt** | Korttittel, en seksjon **Knapper** for [+ og radens blyant og søppelkurv](../card-navigation/#legge-til-redigere-og-slette-fra-kortet), deretter **Tekst og format**: [linjen når det ikke er noen hendelser](../card/), [Datoformat](../card-settings/#datoformat), Språk og Nedtelling |
| Innstillinger → **Hendelser** | [Helligdager fra flere steder](../card-settings/#helligdager-fra-flere-steder), [Gjøremål](../card-settings/#gjøremål), [Eksterne kalendere](../card-settings/#eksterne-kalendere) |
| Innstillinger → **Periode** | [**Det som er over forsvinner**](../card-settings/#det-som-er-over), dager fremover, dager tilbake og «snart»-terskelen – én bryter og tre enkle tallfelt; med [Kalendernavigering](../card-navigation/#kalendernavigering) på former de listen kortet åpner med, og en periode du har bladd til, ser bort fra alle unntatt terskelen |
| Layout → **Generelt** | Valget av oppsett, og filtrene VIP / Important / åpne gjøremål |
| Layout → **Listevisning** | [Kalendernavigering](../card-navigation/#kalendernavigering), [Radkolonner](../card-list/#radkolonner), [Dag-, uke- og månedsskiller](../card-list/#dag--uke--og-månedsskiller), [Klikk og trykk på en rad](../card-list/#klikk-og-trykk-på-en-rad), og foldingen og *Minimal* under [Kortstørrelse](../card/#kortstørrelse) |
| Layout → **Timeline** | [Timeline-oppsettet](../card-timeline/) |
| Layout → **Design** og **Fremheving** | [Radfarger](../card-design/#radfarger), [Ikonanimasjoner](../card-design/#ikonanimasjoner) – og gjennom dem hvert elements egen farge og skrift, pluss en blokk **Knapper** for [størrelsen, ikonet og fargen til de tre knappene](../card-navigation/#legge-til-redigere-og-slette-fra-kortet) |
| Layout → **Kortbakgrunn** | En farge, et bilde, hvordan det skaleres, og ugjennomsiktigheten, alt bak én bryter |
