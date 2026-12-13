---
title: "Import af en kalender eller kontakter"
description: "Hent begivenheder ind fra en ICS-kalender eller en vCard-fil."
---

## ICS-kalender

1. **Upload** `.ics`-filen. Kun heldagsposter læses; poster med klokkeslæt (som ikke ligner fødselsdage) springes automatisk over.
2. **Indstillinger** – tre, alle valgfrie:
   - **Byt fornavn/efternavn for alle poster** på én gang, til en kildekalender, der skriver efternavnet først.
   - **Brug det år, der findes i hver posts beskrivelse, i stedet for dens startdato.** Mange eksporterede kalendere med "Fødselsdage" sætter hver begivenhed til et fast pladsholderår og gemmer det rigtige fødselsår som tekst i beskrivelsen, f.eks. "born 1985". Dette leder dér efter et sandsynligt år og bruger det, hver gang et findes, og falder ellers tilbage til startdatoens år.
   - **Begivenhedstype**, der skal importeres som – Fødselsdag som standard.
3. **Gennemgang** – hver post, én side ad gangen ved store kontaktlister, med den foreslåede opdeling i for- og efternavn (delt ved det sidste mellemrum, f.eks. "Anna Maria Miller" → fornavn "Anna Maria", efternavn "Miller") og selve fødselsdagen, alt udfyldt på forhånd og til at redigere, plus et afkrydsningsfelt til at udelade poster, du ikke vil have. Feltet **Gå tilbage til forrige side** øverst fører tilbage til den forrige side, eller fra den første side til trinnet Indstillinger, uden at noget allerede indtastet går tabt. Feltetiketterne på denne side vises kun på engelsk, uanset din sprogindstilling.

Hvis en posts dag/måned og navn overlapper med en begivenhed, du allerede har (af samme type), markeres den som en mulig dublet direkte i gennemgangen med navnet på den eksisterende post – lad feltet "opret som ny post" stå uden kryds for at opdatere den eksisterende post i stedet for at tilføje en ny, eller sæt kryds for at have begge side om side.

Ligesom ved CSV-import opdaterer en senere gentagelse for den samme kalender poster, der matcher præcist, på stedet (efter type + dag/måned + navn) i stedet for at oprette dubletter – og alt, hvad gennemgangen ikke fangede, kan altid rettes bagefter via den posts egen knap **Konfigurér**, ligesom ved enhver manuelt tilføjet begivenhed.

## vCard-fil (.vcf)

Find **hub-posten "Annuals Indstillinger"**, klik på **Konfigurér**, og vælg **"Importer begivenheder" → "vCard"** – det åbner først et valg mellem to veje:

- **Importer fødselsdage** – guiden er den samme som ved ICS-import – upload, derefter indstillinger (byt fornavn/efternavn, vælg begivenhedstypen), så den sidedelte gennemgang med redigerbart navn og dato, registrering af dubletter, valget mellem at oprette en ny eller opdatere den eksisterende og feltet **Gå tilbage til forrige side**. Kun kontakter med en angivet fødselsdag læses – alt andet springes over.
- **Importer øvrige datoer (mærkedage m.m.)** – læser hver dato på en kontakt *undtagen* fødselsdagen: standardfeltet "Anniversary" plus enhver dato med egen etiket, som din kontaktapp lader dig tilføje pr. kontakt (f.eks. "Anniversary", "Other" eller en etiket, du selv har skrevet). Da de ikke alle er den samme slags begivenhed, er der ikke én begivenhedstype at vælge på forhånd – indstillingstrinnet tilbyder kun at bytte om på navnene, og hver post i gennemgangen får sin egen vælger for begivenhedstype, som er Bryllupsdag for alt med etiketten "Anniversary" og ellers Tilpasset (den fundne etiket vises ved hver post, så et forkert gæt er let at få øje på og rette).

Kører du en af vejene igen senere for de samme kontakter/datoer, opdateres poster, der matcher præcist, på stedet, ligesom ved ICS-/CSV-import.
