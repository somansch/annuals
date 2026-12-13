---
title: "Farger og animasjoner"
description: "Farger per element, hendelsestype og status, og ikonanimasjoner."
---

## Radfarger

Uten videre sier fargen på en rad hvor nær hendelsen er: Vanlige rader får fargen **Aksent**, dagens rader **I dag**, og de neste dagene **Snart**. Alt nedenfor er en kjede der hvert ledd overstyrer det forrige, så du kan gå så langt du vil og stoppe:

1. **Kortets egne standardverdier** – det et urørt kort tegnes med.
2. **Design** – fargen på hvert element i en rad (Layout → Design): blokken Ikon, aksentstripen, navnet, typen, nedtellingen og så videre. Settes den her, gjelder den for alle rader.
3. **Hendelsestyper** – slå på **Utform rader etter hendelsestype** (Layout → Design), så overstyrer hver type Design for sine egne rader.
4. **Hendelsesstatus** – blokkene **Tidligere hendelser**, **I dag** og **Snart** (Layout → Fremheving) overstyrer begge, for radene med den statusen.

**Utform rader etter hendelsestype** gir hver hendelsestype – og hver [innebygd kalender](../card-settings/#eksterne-kalendere), som hører til kalenderen sin og ikke til en felles type – sin egen blokk, foldet sammen til linjen med navnet. I listeoppsettet har hver blokk fire innstillinger, hver bak sin egen bryter – **Ikon**, **Aksentstripe** og **Hele raden**, som står først i blokken, hver med en **i** som sier hva den farger, og hver med sin egen fargerad rett under seg – så blokken er ikke lengre enn det du faktisk bruker:

| Innstilling | Farger |
| --- | --- |
| **Farge på hele raden** | radens tekst, ikonet og aksentstripen samlet |
| **Aksentstripens farge** | bare kolonnen [Aksentstripe](../card-list/#radkolonner) – vises så lenge den kolonnen er i bruk |
| **Ikonets farge** | bare ikonet foran i raden |
| **Ikonanimasjon** | ikonene til den typen – Puls, Sprett, Rist, Snurr eller Blink |

Timeline-oppsettet har ingen rad å tone og ingen stripe å farge, så blokkene der har **Farge på oppføringens tekst** (overskriftssetningen og hendelsens linje i Detaljer-listen), **Ikonets farge** (punktet, og tegnene i overskriften og Detaljer-listen) og den samme **Ikonanimasjon**.

Hvert fargefelt er tomt som standard, og det betyr «denne typens egen farge» – den Timeline tegner punktene i – og fargeprøven i hvert felt viser den fargen, så en urørt rad allerede viser hva den blir tegnet som. Hver innebygd kalender starter med fargen Home Assistant selv lagrer for den kalenderentiteten, så to kalendere skilles fra hverandre før noe er konfigurert.

**Hendelsesstatus** (Layout → Fremheving) har det siste ordet. Tre blokker – **Tidligere hendelser**, **I dag**, **Snart** – hver med en **Bakgrunnsfarge** (en toning over hele raden), en **Farge på hele teksten**, en **Aksentstripens farge**, en **Ikonets farge** og en **Ikonanimasjon**. Hver av de fire siste har en enkel av/på-bryter: Når den er av, foldes innstillingen bort, og raden får det som gjaldt før den – hendelsestypens farge der *Utform rader etter hendelsestype* er på, standardverdien fra Design der den ikke er det. I dag og Snart starter med fargene overstyrt, og det er det som får dem til å skille seg ut; Tidligere hendelser overstyrer ingenting, og ingen status starter med en animasjon, siden alle animasjoner starter på *Ingen* og et åpent felt som ikke endrer noe, bare er en rad i veien. Timeline får de samme blokkene, uten *Bakgrunnsfarge* og *Aksentstripens farge* – det har ingen av delene.

## Ikonanimasjoner

Et ikon kan ha en animasjon som går i løkke – **Puls**, **Sprett**, **Rist**, **Snurr** eller **Blink** – og den følger den samme kjeden som fargene, så du kan sette én for hele kortet og så overstyre den der det betyr noe:

1. **Layout → Design → Ikon → Animasjon** setter én animasjon for alle ikonene på kortet.
2. Hver **hendelsestype** kan overstyre den, på sin egen rad *Ikonanimasjon* under [Utform rader etter hendelsestype](#radfarger) – og det kan også hver [innebygd kalender](../card-settings/#eksterne-kalendere), under den samme raden.
3. Hver **hendelsesstatus** kan overstyre begge, på sin egen rad *Ikonanimasjon* under Layout → Fremheving.

Alle tre gjelder både i liste- og Timeline-oppsettet. Hvert ledd starter på *Ingen*, så ingenting beveger seg før du ber om det – praktisk for å få dagens eller kommende hendelser til å skille seg ut med ett blikk:

![Pulserende ikonanimasjon på en kommende helligdag](/annuals/docs/holiday_small_animated.gif)

## Eksempel

Alt kortet tegner, kan stilles inn i editoren, element for element: fargene på navnet, typen, merket, datoen og ikonet i en rad, skriftstørrelsene og stilene fet/kursiv/understreket/store bokstaver, toningene for tidligere, i dag og snart, kortets egen bakgrunn, hvilke kolonner en rad består av og i hvilken rekkefølge, og det samme igjen for Timeline, Agenda og den minimale linjen. Uten YAML, uten card-mod, uten CSS – og det et kort ikke setter, følger Home Assistant-temaet ditt, så et urørt kort passer inn av seg selv.

![Fem måter å lese hendelsene på, helt omformet i editoren – en liste, en agenda, en minimal rad, en Timeline og en kompakt linje, hver med sine egne farger, skrifter, merker og fremhevinger – med animerte hendelsesikoner](/annuals/docs/annuals-card-presets-custom.gif)

Fem måter å lese dem på, de samme hendelsene, ingenting felles annet enn dataene. For å kle opp et helt dashbord på én gang i stedet for kort for kort er hver av disse innstillingene også en [CSS-variabel](../card-css/).
