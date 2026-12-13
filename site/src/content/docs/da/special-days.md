---
title: "Særlige dage"
description: "Skudår og dage for mennesker, der er døde."
---

## Skudår

Integrationen tager højde for skudår (29. februar), når den beregner antallet af dage til den næste mærkedag.

Hvis din fødselsdag er den 29. februar, beregnes den korrekt, og den rykkes ikke til den 1. marts – i år, der ikke er skudår, falder den i stedet på den 28. februar.

Konkret:
- Skudår (f.eks. 2028): begivenheden falder præcis på den 29. februar.
- Ikke skudår (2025, 2026, 2027, 2029, …): begivenheden falder på den 28. februar.

Det er et bevidst valg: det sikrer en forekomst hvert år (ikke kun én gang hvert fjerde år), og `occurrence_number` (f.eks. "fylder 30") tæller stadig rigtigt, fordi det blot beregnes som målår - fødselsår, uafhængigt af den præcise dag.

## Dage for mennesker, der er døde

En fødselsdag beholdes ofte, efter at personen er borte – for at huske dagen, ikke for at få at vide, at nogen "fylder 90 i dag". Formularen til årlige begivenheder har kontakten **Afdød** til det, for fødselsdage, navnedage, kæledyrs fødselsdage og bryllupsdage. Når du tilføjer en begivenhed, vises kontakten uanset typen, fordi typen vælges i den samme formular, og en formular ikke kan skjule et felt ud fra et andet felts værdi; den ignoreres for de andre typer, og det siger formularen også. Når du redigerer, er typen kendt, og kontakten er der kun for de fire. Begivenheden bliver stående med sit år og sit jubilæumsnummer, og tre ting ændrer sig:

- Sensoren har `deceased: true`, så en skabelon eller en automatisering kan skelne sådan en dag uden at nævne nogen ved navn – `selectattr('attributes.deceased', 'equalto', false)` beholder de levende.
- Dens `reminder_message` lyder *Ville have været i dag* / *Ville have været om 7 dage* i stedet for *I dag* / *om 7 dage*, på serverens sprog – og det er, hvad notifikationen fra det medfølgende påmindelses-blueprint siger.
- Kortet formulerer sætningen i tidslinjen som *Annas 90. fødselsdag ville have været i dag*, og rækken er som standard dæmpet; **Begivenheder for afdøde** under Layout → Generelt sætter den til dæmpet, skjult eller tegnet som enhver anden begivenhed. **Kun afdøde** ved siden af filtrene VIP og Important begrænser kortet til de dage – et kort for sig til mindedage.

Markeringen gættes aldrig ud fra en mindedag: dødsdagen er ofte ukendt, og et navn er ikke en identitet. CSV-import og -eksport har den med som kolonnen `deceased`.

![Kortet i Timeline-layoutet: Matthews 95. fødselsdag ville have været i morgen som sætningen over aksen, og i listen nedenunder er den og Coopers 5. kæledyrsfødselsdag dæmpet blandt de andre begivenheder, begge formuleret med ville have været](../../../assets/docs/annuals-card-deceased.png)
