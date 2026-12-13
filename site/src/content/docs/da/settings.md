---
title: "Annuals Indstillinger"
description: "Milepæle, huskelister, import, eksport og fjernelse på ét sted."
---

En håndfuld værktøjer på tværs af begivenheder – grænser for milepæle, sammenligning med huskelister, masseimport og -eksport, oversættelser af helligdagsnavne og massefjernelse – er samlet ét sted, adskilt fra den enkelte begivenhed: **hub-posten "Annuals Indstillinger"**, der oprettes ved [den første opsætning](../setup/). Find den under **Indstillinger → Enheder & tjenester → Annuals**, og klik på **Konfigurér**:

![Menuen i hubben Annuals Indstillinger](../../../assets/docs/annuals-settings-summary.png)

## Annual Indstillinger (automatiske milepæle)

Ud over den manuelle markering **VIP Annual** ([Tilføj en begivenhed](../events/)) kan Annuals automatisk markere en begivenhed som **Important** ud fra dens kommende jubilæumsnummer – f.eks. en 18., 30. eller 50. fødselsdag eller en 25. bryllupsdag. Det beregnes for hver begivenhedstype ud fra en liste over jubilæumsnumre, der er milepæle, og som kan redigeres under **Annuals Indstillinger → Konfigurér → Annual Indstillinger**.

Hver begivenhedstype får sin egen kommaseparerede liste over jubilæumsnumre (f.eks. `18,21,30,40,50,60,65,70,75,80,85,90,95,100` for fødselsdage), som er udfyldt på forhånd med fornuftige kulturelle standarder – runde tal plus de traditionelle "særlige" fødselsdage, trin på 5 år for jubilæer på arbejdet og så videre. Redigér et felt for at ændre dets milepæle, eller ryd det helt for at slå "Important" fra for den type. Navnedag og tilpassede begivenheder har ingen kulturel konvention, så de er tomme som standard (aldrig automatisk "Important"), medmindre du angiver din egen liste.

Både `vip` og `important` findes som sensorattributter (se [Oprettede entiteter](../entities/)), og begge indgår i filtrene og badgene i [kortet til betjeningspanelet](../card/) – VIP er en manuel, permanent markering på én begivenhed; Important er automatisk og kun sand i det bestemte år, hvor en milepæl nås.

Den samme formular slutter med feltet **Huskelister**, hvor du vælger de `todo.*`-lister, hvis stadig åbne punkter skal markere en begivenhed. Hver begivenhedssensor har derefter attributten `todo` (se [Oprettede entiteter](../entities/)) – `true`, så længe mindst ét åbent punkt er knyttet til den, ellers `false` – så en skabelon, en automatisering eller et hvilket som helst andet kort kan reagere på "denne begivenhed har stadig noget, der skal gøres" uden at gå gennem Annuals-kortet. Et punkt knyttes på samme måde, som [kortet](../card-settings/#opgaver) gør det: først efter forfaldsdatoen, derefter efter om dets egen tekst nævner begivenheden (fulde navn, navn, type, jubilæumsnummer), og et punkt, der passer lige godt til to begivenheder, knyttes ikke til nogen. Attributten opdateres, hver gang en af de valgte lister ændres, og igen efter midnat, når hver begivenheds næste dato skifter; lad feltet stå tomt for at slå det fra, så er `todo` blot `false` overalt.

Feltet er bevidst adskilt fra kortets egen indstilling **Opgaver**: dette ligger på serveren og deles af alt, der læser sensoren, mens kortets gælder for det enkelte kort og også giver det selve punkterne, som det skal bruge for at kunne krydse dem af. De sættes som regel til de samme lister, men ingen af dem kræver den anden.

## Importer begivenheder

![Valg af kilde til import af begivenheder](../../../assets/docs/annuals-settings-import.png)

Vælg en kilde at importere fra – nyttigt, når en hel kontaktliste, en kalender eller et lands helligdage skal ind på én gang i stedet for at tilføje begivenheder én for én:

- **[CSV](../import-csv/)** – en almindelig regnearksfil, én række pr. begivenhed.
- **[ICS-kalender](../import-calendar/#ics-kalender)** – en eksporteret kalender med "Fødselsdage".
- **[vCard](../import-calendar/#vcard-fil-vcf)** – et eksporteret kontaktkort, enten fødselsdage eller alle andre datoer på kontakten (mærkedage m.m.).
- **[Helligdage](../holidays/)** – et helt lands (og eventuelt en delstats/provins') helligdage.
- **[Børser](../stock-exchange/)** – de dage, en børs er lukket, og de dage, den lukker tidligere.

## Eksporter begivenheder til CSV

Laver en CSV med hver begivenhed, du har tilføjet eller importeret fra en CSV-, ICS- eller vCard-fil, klar til at blive importeret igen uændret eller gemt som sikkerhedskopi – se [Eksport af begivenheder](../export/).

## Fjern begivenheder

Fjerner kun de begivenheder, som en bestemt kilde faktisk har oprettet – **ICS-importerede**, **vCard-importerede**, **Helligdage** eller **Børser** – uden at røre manuelt tilføjede begivenheder, CSV-importerede begivenheder eller begivenheder fra nogen anden kilde. Siden for hver import forklarer sin egen mulighed for fjernelse i sammenhæng. Helligdage kan fjernes i grupper efter land/region, flere ad gangen eller alle på én gang.

## Slet alle Annuals-data

Fjerner permanent hver begivenhedspost, de delte kalendere og selve hubben – hele integrationen og alt, den har oprettet. Kræver, at du bekræfter en advarsel, før noget slettes; det kan ikke fortrydes.
