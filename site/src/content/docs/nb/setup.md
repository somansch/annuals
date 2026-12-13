---
title: "Oppsett"
description: "Fra installasjonen til den første hendelsen på et dashbord."
---

Første gang du går til **Innstillinger → Enheter og tjenester → Legg til integrasjon → «Annuals»**, settes bare **hub-oppføringen «Annuals-innstillinger»** og de delte kalenderne opp – ikke noe hendelsesskjema, ingenting å fylle ut ennå. Legg til hendelsene dine etterpå, enten én om gangen eller alle på én gang ([Annuals-innstillinger](../settings/)).

## Hurtigstart

1. **Installer** gjennom [Marketplace (HACS)](../installation/#marketplace-hacs) (eller [for hånd](../installation/#for-hånd)).
2. **Innstillinger → Enheter og tjenester → Legg til integrasjon → «Annuals»** – dette setter bare opp den delte huben «Annuals-innstillinger», ikke noe hendelsesskjema ennå.
3. Åpne den nye flisen **«Annuals»** og klikk på **Legg til oppføring** for å opprette den første hendelsen – et navn, en type (f.eks. Bursdag) og dag/måned (år er valgfritt) ([Legge til en hendelse](../events/)). Gjenta for hver hendelse, hent inn en hel liste på én gang med import fra [CSV](../import-csv/), [ICS](../import-calendar/#ics-kalender) eller [vCard](../import-calendar/#vcard-fil-vcf), eller legg til [helligdagene](../holidays/) i et land.
4. Legg hendelsene på et dashbord, på én av to måter:
   - Sett de opprettede `calendar.annuals_*`-entitetene inn i det [innebygde Kalender-kortet](../card/#det-innebygde-kalender-kortet) eller et hvilket som helst annet kort som støtter kalenderentiteter.
   - Eller bruk det [egne dashbordkortet](../card/) for en visning laget for formålet, som liste, kompakt eller tidslinje, og legg eventuelt til kalenderne du allerede har, der også ([Eksterne kalendere](../card-settings/#eksterne-kalendere)).
5. Vil du bli påminnet i god tid i stedet for bare å slå det opp? Importer den medfølgende [påminnelsesblåkopien](../blueprint/) og opprett en automasjon fra den – uten YAML.
