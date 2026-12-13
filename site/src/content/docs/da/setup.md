---
title: "Opsætning"
description: "Fra installationen til den første begivenhed på et betjeningspanel."
---

Første gang du går til **Indstillinger → Enheder & tjenester → Tilføj integration → "Annuals"**, oprettes kun **hub-posten "Annuals Indstillinger"** og dens delte kalendere – ingen formular til begivenheder og endnu intet at udfylde. Tilføj dine begivenheder bagefter, enten én ad gangen eller alle på én gang ([Annuals Indstillinger](../settings/)).

## Hurtig start

1. **Installér** via [Marketplace (HACS)](../installation/#marketplace-hacs) (eller [manuelt](../installation/#manuelt)).
2. **Indstillinger → Enheder & tjenester → Tilføj integration → "Annuals"** – det opretter kun den delte hub "Annuals Indstillinger", endnu ingen formular til begivenheder.
3. Åbn det nye felt **"Annuals"**, og klik på **Tilføj emne** for at oprette din første begivenhed – et navn, en type (f.eks. Fødselsdag) og en dag/måned (år er valgfrit) ([Tilføj en begivenhed](../events/)). Gentag for hver begivenhed, hent en hel liste ind på én gang via import fra [CSV](../import-csv/), [ICS](../import-calendar/#ics-kalender) eller [vCard](../import-calendar/#vcard-fil-vcf), eller tilføj et lands [helligdage](../holidays/).
4. Føj begivenhederne til et betjeningspanel på en af to måder:
   - Sæt de oprettede `calendar.annuals_*`-entiteter ind i [det indbyggede kalenderkort](../card/#det-indbyggede-kalenderkort) eller et andet eksisterende kort, der understøtter kalenderentiteter.
   - Eller brug [kortet til betjeningspanelet](../card/) for en visning bygget til formålet som liste, kompakt eller tidslinje, og tilføj eventuelt også dine allerede eksisterende kalendere dér ([Eksterne kalendere](../card-settings/#eksterne-kalendere)).
5. Vil du gerne påmindes i forvejen i stedet for bare at slå det op? Importer det medfølgende [påmindelses-blueprint](../blueprint/), og opret en automatisering ud fra det – ingen YAML nødvendig.
