---
title: "Hva kortet viser"
description: "Datoformat, nedtelling, helligdager fra flere steder, gjøremål og eksterne kalendere."
---

## Datoformat

**Datoformat** (Innstillinger → Generelt) avgjør hvordan [Dato-kolonnen](../card-list/#radkolonner) skriver datoen til en hendelse. Åtte alternativer, hvert vist i nedtrekkslisten som en faktisk dato i stedet for et navn, så du velger ved å se på resultatet:

| Alternativ | en-US | de |
|---|---|---|
| Kort (standard) | Aug 11 | 11. Aug. |
| Kort, år ved behov | Aug 11 / Aug 11, 2027 | 11. Aug. / 11. Aug. 2027 |
| Kort med ukedag | Wed, Aug 11 | Mi., 11. Aug. |
| Numerisk | 8/11 | 11.8. |
| Numerisk med år | 8/11/2027 | 11.8.2027 |
| Lang | August 11, 2027 | 11. August 2027 |
| Bare ukedag | Wednesday | Mittwoch |
| Fullstendig | Wed, Aug 11, 2027 | Mi., 11. Aug. 2027 |

Rekkefølgen på dag og måned, skilletegnene og skrivemåten til månedene kommer fra nettleserens egne språkdata, så hvert av de 18 språkene får sine egne konvensjoner uten at du konfigurerer noe. Det andre alternativet legger til året bare for datoer utenfor inneværende år – praktisk på et kort med hendelser som gjentas hvert år, der året bare er støy helt til den ene oppføringen der det ikke er det (en [engangshendelse](../one-time/#på-home-assistants-egne-kort) to år frem i tid, eller en hendelse som nettopp har passert nyttår).

Den samme innstillingen styrer plassholderen `{date}` i [kolonner med egendefinert tekst](../card-list/#radkolonner) og **Vis dato** i [Timeline-oppsettet](../card-timeline/), så ett kort leses likt hele veien. Den fulle datoen som vises når du trykker på en nedtelling, er bevisst holdt utenfor: Oppgaven dens er å skrive dagen entydig ut, uansett hva kolonnene er satt til.

**Skriv «I dag»** (rett under) styrer om Dato-kolonnen skriver «I dag» i stedet for datoen på hendelsens egen dag. På som standard; slå den av for et kort som skal leses som en ren datoliste.

## Nedtelling i uker og måneder

**Nedtelling** (Innstillinger → Generelt) avgjør hvordan en avstand i dager skrives. **Uker, måneder og år**, som er standard, beholder dagene for alt som er nærmere enn to uker – *i dag*, *i morgen*, *om 9 dager* – og runder deretter av til enheten som faller naturlig: *om 2 uker* ved 14 dager, *om 8 uker* ved 55, *om 2 måneder* ved 60, *om 2 år* ved 730. **Dager** er *om 47 dager* og *for 120 dager siden* hele veien, slik alle kort sa det før denne innstillingen fantes. Ordlyden er nettleserens egen for kortets språk, så *za 3 tygodnie* teller uker slik polsk gjør det, uten at kortet trenger å vite hvordan. Det gjelder overalt der kortet teller: kolonnen Nedtelling, plassholderen `{when}` og setningen i [Timeline](../card-timeline/).

## Helligdager fra flere steder

Når et kort har helligdager fra mer enn ett land eller én region, avgjør tre innstillinger i fanen Innstillinger → Hendelser hvordan det leses.

**Slå sammen helligdager flere land deler** slår én helligdag som feires flere steder, sammen til én rad, med stedene oppført etter navnet. **Regionformat** skriver en region som `US (California)` i stedet for `US (CA)`; landet er en kode uansett.

![Helligdager fra fem amerikanske delstater i ett kort, med felles helligdager slått sammen til én rad](../../../assets/docs/annuals-card-holiday-joined-2.png)

Landsdekkende helligdager viser bare landet (`US`), fordi det er der de gjelder; en sammenslått rad viser hvert sted den kom fra (`US (Hawaii) · US (Illinois)`).

**Land og regioner** begrenser kortet til en del av det du har importert. Er alle valgt, er det ikke noe filter, så et land du importerer senere, vises uten at du må tilbake til innstillingen. Merk at landsdekkende helligdager ikke har noen region, så når bare `US (California)` er valgt, vises Californias egne helligdager uten de føderale – legg til `US` for å få dem tilbake.

### Når sammenslåingen ikke skjer

Sammenslåingen går på **navnet**, så to steder som kaller den samme dagen noe forskjellig, forblir atskilt – `Day After Thanksgiving` og `Friday After Thanksgiving` i skjermbildet over er den samme fredagen. Det er det [Navn og oversettelser](../holidays/#navn-på-helligdager-på-ditt-språk) er til for: Gi den ene det samme navnet som den andre, så slås de sammen neste gang kortet tegnes.

På tvers av land er dette det normale og ikke unntaket, fordi `holidays`-biblioteket har hvert lands navn på landets egne språk – og det er ingen grunn til at en spansk eller fransk kalender også skulle være oversatt til tysk. Importer 15. august fra Bayern, Saarland, Spania, Frankrike og Italia, og du får `Mariä Himmelfahrt`, `Asunción de la Virgen`, `Assomption` og `Ferragosto`: én helligdag, fem oppføringer, fire ulike navn, så bare de to tyske slås sammen.

Gi de tre ikke-tyske det tyske navnet én gang, så blir hele settet til én rad:

![Én helligdag som feires fem steder i fire land, slått sammen til én rad](../../../assets/docs/annuals-card-holiday-joined.png)

Det samme trikset hjelper for et land der biblioteket ikke dekker språket i det hele tatt: Uansett hva helligdagen ble importert som, kan du gi den et navn på hvert av de 18 språkene, og kortet bruker det som passer til dets egen innstilling for Språk.

## Gjøremål

Innstillinger → Hendelser → **Gjøremål** peker kortet mot én eller flere av dine eksisterende `todo.*`-lister. Hver hendelse som fortsatt har et åpent gjøremål på en av dem, får et lite nålemerke på ikonet – en påminnelse om at det er noe igjen å gjøre, akkurat der du allerede ser:

![Nålemerker for gjøremål i liste- og Timeline-oppsettet](../../../assets/docs/annuals-card-todo-tasks.png)

Ingenting må kobles sammen for hånd. Kortet finner selv ut hvilket gjøremål som hører til hvilken hendelse:

- **Forfallsdatoen først**, alltid. Et gjøremål uten forfallsdato, eller med forfall en annen dag enn hendelsen, kobles aldri – uansett hva teksten sier.
- **Deretter teksten i gjøremålet**, der hendelsens **fulle navn**, **navn**, **type** og **jubileumsnummer** vektes i den rekkefølgen. Så «Buy Anna Miller a gift» slår et enkelt «Buy a gift» som bare tilfeldigvis har samme dato.
- **Uavgjort lar kortet være i fred.** Passer et gjøremål like godt til to hendelser den dagen, kobles det ikke til noen av dem i stedet for at det gjettes – merket vises bare der kortet faktisk er sikkert.

Dette passer godt sammen med den valgfrie gjøremålssporingen i den medfølgende [påminnelsesblåkopien](../blueprint/), som allerede skriver hendelsens dato og navn inn i hvert gjøremål – men gjøremål skrevet for hånd virker akkurat like bra, så lenge forfallsdatoen er riktig.

**Fullfør fra kortet** (på som standard, samme seksjon): Et klikk på ikonet til en hendelse med merke ber om bekreftelse og merker så alle de åpne gjøremålene for hendelsen som fullført. Virker på radikonet i listeoppsettet, og på ikonet i overskriften og i den utvidede Detaljer-listen i [Timeline-oppsettet](../card-timeline/). Slå den av for å la merket bare være en markering. Merket på et punkt på Timeline-aksen er bare til visning uansett, siden et klikk på et punkt allerede åpner verktøytipset.

![Klikk på ikonet til en hendelse med merke for å fullføre gjøremålet fra kortet](/annuals/docs/annuals-card-todo-tasks.gif)

**Bare åpne gjøremål** (Layout → Generelt → **Vis / Skjul**) gjør den samme koblingen til et filter: Bare hendelser som fortsatt har et åpent gjøremål, vises. Den snevrer inn nabobryterne **Kun VIP** / **Kun Important** i stedet for å slå seg sammen med dem – de to kombineres med hverandre som «enten–eller», og denne kommer så på toppen, så alle tre på betyr «VIP- eller Important-hendelsene som fortsatt har noe å gjøre». Som de to andre snevrer den bare inn Annuals' egne hendelser: En hendelse fra en innebygd [ekstern kalender](#eksterne-kalendere) kan aldri ha et gjøremål kortet kan se, så den blir stående i listen i stedet for å filtreres bort av en test den aldri kunne bestå.

Ikonet og fargene til merket ligger sammen med de andre merkene under Layout → Fremheving: en av/på-bryter **Åpne gjøremål**, MDI-ikonet som skal brukes (`mdi:pin` som standard), og egne farger for liste og Timeline (temaets røde som standard) – nøyaktig de samme kontrollene som VIP og Important har.

## Eksterne kalendere

Innstillinger → Hendelser → **Eksterne kalendere** lar deg legge inn én eller flere av dine eksisterende `calendar.*`-entiteter i Home Assistant (Google, CalDAV, en Local Calendar-hjelper, kalenderen til en annen integrasjon, ...) ved siden av Annuals' egne hendelser, i samme kort. I motsetning til en Annuals-hendelse havner en hendelse fra en ekstern kalender på sin egen faktiske dato – ikke på en årlig «neste gang» – og innenfor en dag den deler med andre hendelser, sorteres den etter sitt eget klokkeslett (heldagshendelser først, så hendelser med klokkeslett, de tidligste først); en Annuals-hendelse sorteres som om den varte hele dagen, med mindre den er en [engangshendelse med klokkeslett](../one-time/#et-klokkeslett).

Velg så mange kalendere du vil i entitetsvelgeren; hendelsene i hver av dem innenfor kortets konfigurerte dagsvindu (`days_ahead`/`days_past`/`soon_days`, som for alt annet) hentes inn automatisk – uten importsteg, uten egen oppføring, og uten virkning på Annuals' egne filtre `types`/`categories`/VIP/Important, som ganske enkelt ikke gjelder for en kalenderhendelse.

En oppføring som dekker flere dager – en ferie i en delt familiekalender, en konferanse, en skoleferie – følger **Flerdagshendelser** (Innstillinger → Hendelser), den samme innstillingen som en [engangshendelse med sluttdato](../one-time/#hendelser-som-strekker-seg-over-flere-dager): den første dagen, den siste dagen, begge, eller én rad per dag. Hver rad sier hvilken del den er, *Skitur (start)* / *(slutt)* / *(dag 3)*, på kortets eget språk. En heldagsoppføring leses slik Home Assistant rapporterer den, der slutten er morgenen etter – så en oppføring fra mandag til fredag er fem dager, ikke seks – og en med klokkeslett som går over midnatt, teller dagene den faktisk berører, med starttiden på den første raden og sluttiden på den siste. En vanlig avtale, som begynner og slutter samme dag, er uendret.

Slik viser du tidsrommet, stedet eller beskrivelsen til en kalenderhendelse:

- **Listeoppsettet**: Legg til en kolonne **Klokkeslett**, **Sted** og/eller **Beskrivelse** ([Radkolonner](../card-list/#radkolonner)), eller bruk de samme tre bryterne i selve Type-feltet (gruppen **Kun eksterne kalendere** under [Radkolonner](../card-list/#radkolonner)) – uansett er de tomme for en hendelse som ikke har noen av dem.
- **Timeline-oppsettet**: Slå på **Vis klokkeslett** / **Vis sted** / **Vis beskrivelse** (Layout → Timeline → Alternativer) – hver legges til i den samme parentesen på slutten som **Vis dato** allerede bruker, f.eks. «...er om 3 dager (15:00–16:00 · Hjemme · Ukentlig møte)». Alle fire er uavhengige brytere; en hvilken som helst kombinasjon (eller ingen) kan være på samtidig.

Ikonet til en kalenderhendelse kommer fra kildekalenderens eget ikon. Fargen på punktet og teksten følger den bestemte kalenderens egen **kalenderfarge** – hver innebygd kalender beholder sin egen farge i stedet for å dele én. «Type»-teksten – der en rad eller en Timeline-setning ellers ville vist en – er som standard navnet på kildekalenderen, f.eks. «Teammøte - Familie», på samme måte som en Annuals-hendelse viser «Anna - Bursdag» (slå det av med bryteren **Kalendernavn** når klokkeslett/sted/beskrivelse allerede sier nok).

Klokkeslett, Sted og Beskrivelse får hver sin rad under **Eksterne kalenderfelt** i Design-fanen, enten feltet står i en egen kolonne eller inne i en Type-kolonne, så en lang beskrivelse kan gjøres mindre uten at klokkeslettet over krymper. Alle tre bruker temaets sekundære tekstfarge som standard. Det er vanligvis nok å skille dem fra Annuals-feltene rundt for at en oppføring fra en innebygd kalender skilles fra en Annuals-hendelse med ett blikk, uten en ekstra kolonne som sier det. Gruppen vises bare når en kalender faktisk er lagt inn.

## Det som er over

**Det som er over forsvinner** (Innstillinger → Periode) tar en hendelse fra i dag av kortet når sluttiden er passert. En avtale fra 14 til 15 er borte klokken 15, og en med start, men uten slutt, i det øyeblikket den begynner. Raden forsvinner av seg selv: Kortet setter en tidtaker til det minuttet i stedet for å vente på at noe annet tegner det på nytt, så et dashbord som står åpent, holder følge.

Bare hendelser med klokkeslett påvirkes – avtalene i en [ekstern kalender](#eksterne-kalendere), og en Annuals-hendelse som har fått et **Klokkeslett**. En heldagshendelse blir til dagen er over, som den alltid har gjort, og det samme gjelder alt på andre dager. Mens en periode er på skjermen gjennom [Kalendernavigering](../card-navigation/#kalendernavigering), vises hele perioden uansett, også dagene som er over.

På fra starten. Når den er av, blir dagens hendelser stående til midnatt.
