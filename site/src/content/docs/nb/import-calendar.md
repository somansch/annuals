---
title: "Importere en kalender eller kontakter"
description: "Hent inn hendelser fra en ICS-kalender eller en vCard-fil."
---

## ICS-kalender

1. **Last opp** `.ics`-filen. Bare heldagsoppføringer leses; oppføringer med klokkeslett (som ikke er av bursdagstypen) hoppes over automatisk.
2. **Innstillinger** – tre, alle valgfrie:
   - **Bytt om for- og etternavn for alle oppføringer** på én gang, for en kildekalender som fører etternavnet først.
   - **Bruk året som finnes i hver oppførings beskrivelse, i stedet for startdatoen.** Mange eksporterte bursdagskalendere setter alle hendelser til et fast plassholderår og gjemmer det egentlige fødselsåret som tekst i beskrivelsen, f.eks. «born 1985». Dette leter der etter et rimelig år og bruker det når det finnes, og ellers startdatoens år.
   - **Hendelsestype** å importere som – Bursdag som standard.
3. **Gjennomgang** – alle oppføringene, én side om gangen for store kontaktlister, med den foreslåtte delingen i for- og etternavn (delt ved det siste mellomrommet, f.eks. «Anna Maria Miller» → fornavn «Anna Maria», etternavn «Miller») og selve bursdagen, alt forhåndsutfylt og redigerbart, pluss en avkrysningsboks for å utelate en oppføring du ikke vil ha. Et felt **Gå tilbake til forrige side** øverst fører tilbake til forrige side, eller til innstillingssteget fra den første siden, uten at noe du allerede har skrevet inn, går tapt. Feltnavnene på denne siden vises bare på engelsk, uansett språkinnstilling.

Hvis dag/måned og navn på en oppføring overlapper med en hendelse du allerede har (av samme type), merkes den som et mulig duplikat rett i gjennomgangen, med navnet på den eksisterende oppføringen – la boksen «opprett som ny» stå uavkrysset for å oppdatere den eksisterende oppføringen i stedet for å legge til en ny, eller kryss av for å hente inn begge side om side.

Som ved CSV-import oppdaterer en ny kjøring senere for den samme kalenderen nøyaktig samsvarende oppføringer på stedet (på type + dag/måned + navn) i stedet for å lage duplikater – og det gjennomgangen ikke fanget opp, kan alltid rettes etterpå med **Konfigurer**-knappen på oppføringen, som for enhver hendelse lagt til for hånd.

## vCard-fil (.vcf)

Finn **hub-oppføringen «Annuals-innstillinger»**, klikk på **Konfigurer**, og velg **«Importer hendelser» → «vCard»** – først får du et valg mellom to grener:

- **Importer bursdager** – veiviseren er den samme som ved ICS-import: last opp, så innstillinger (bytt om for- og etternavn, velg hendelsestype), så den sidedelte gjennomgangen med redigerbart navn og dato, gjenkjenning av duplikater, valget mellom å opprette ny og å oppdatere eksisterende, og feltet **Gå tilbake til forrige side**. Bare kontakter med en bursdag leses – alt annet hoppes over.
- **Importer andre datoer (jubileer, ...)** – leser alle datoer på en kontakt *bortsett fra* bursdagen: standardfeltet «Anniversary», pluss alle datoer med egen etikett som kontaktappen din lar deg legge til per kontakt (f.eks. «Anniversary», «Other» eller en etikett skrevet inn for hånd). Siden ikke alle disse er samme slags hendelse, er det ingen felles hendelsestype å velge på forhånd – innstillingssteget tilbyr bare bryteren for å bytte om navnene, og hver oppføring i gjennomgangen får sin egen velger for hendelsestype, med Bryllupsdag som standard for alt med etiketten «Anniversary» og ellers Egendefinert (den gjenkjente etiketten vises ved hver oppføring, så en gal gjetning er lett å oppdage og rette).

Kjører du en av grenene på nytt senere for de samme kontaktene/datoene, oppdateres nøyaktig samsvarende oppføringer på stedet, som ved ICS-/CSV-import.
