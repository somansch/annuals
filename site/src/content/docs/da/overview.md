---
title: "Overblik"
description: "Hvad Annuals gør, og hvad den er god til."
---

![Seks visninger af de samme begivenheder side om side: listen med sit søgefelt, tidslinjen, et kompakt kort på én linje, den minimale række, de opgaver, kortet holder øje med, og en agenda, hvis kalendernavigation står over én datoblok pr. dag](../../../assets/docs/annuals-card-summary.png)

At holde styr på fødselsdage, helligdage, mærkedage og andre årlige datoer betyder som regel enten en separat app, du skal huske at kigge i, eller en kalenderpost, der bare siger "Annas fødselsdag" uden at fortælle, at det er hendes 30. i år. Annuals bringer det i stedet ind i Home Assistant, så det kan vises på dit betjeningspanel, fodre dine eksisterende automatiseringer med notifikationer og svare på "hvor mange dage er der til X, og hvilken gang er det" uden noget manuelt bogholderi hvert år.

## Hvad den er god til

- **Gå aldrig glip af en fødselsdag eller mærkedag igen** – få en notifikation samme morgen eller et varsel en uge før et rundt tal, med din eksisterende opsætning af notifikationer (mobilapp, Alexa, TTS, hvad du nu har) eller det medfølgende [påmindelses-blueprint](blueprint/), der sætter det op for dig uden YAML.
- **Se med ét blik, hvilken gang det er** – "Anna fylder 30" i stedet for bare "Annas fødselsdag", beregnet automatisk ud fra det år, du indtastede én gang.
- **Hold styr på mere end fødselsdage** – helligdage, navnedage, bryllupsdage, mindedage, kæledyrs fødselsdage, jubilæer på arbejdet eller hvad som helst tilpasset, hver med sit eget ikon og sin egen samlede kalender.
- **Importer et helt lands helligdage** med få klik, inddelt i kategorier (offentlige, bank, skoleferier, religiøse, ...) – og vælg præcis dem, du vil have.
- **Vid, hvornår børsen er lukket** – importer de dage, New York, London, Frankfurt, Tokyo eller et andet marked er lukket eller lukker tidligere, som [børsdage](stock-exchange/) med deres egen kalender: *New York Stock Exchange lukket fra 13:00*, for dagen efter Thanksgiving.
- **Fremhæv dem, der betyder mest** – markér den nærmeste familie som **VIP**, så de altid skiller sig ud, og lad runde tal (18., 30., 50., ...) automatisk markere sig selv som **Important**, både på det medfølgende kort og i dine egne automatiseringer.
- **Hent en hel kontaktliste ind på én gang** via import fra CSV, ICS-kalender eller vCard i stedet for at tilføje poster én for én.
- **Tæl ned til en enkelt dateret ting, der ikke gentager sig** – en bestilt ferie, en aftale, en leveringsdato – med en **engangsbegivenhed**, der automatisk rydder op efter sig selv, dagen efter at den er forbi.
- **Se, hvad der stadig skal gøres** – peg kortet på dine huskelister, og enhver begivenhed med et åbent punkt får en nål som badge på sit ikon, som du kan klikke på for at krydse punktet af ([Opgaver](card-settings/#opgaver)).
- **Se alt på ét sted** – indlejr dine eksisterende Home Assistant-kalendere (Google, CalDAV, Lokal kalender, ...) ved siden af Annuals' egne begivenheder i det samme kort, som en liste med rækker, en kompakt sætning på én linje eller en vandret tidslinje.

## Sådan virker det

Annuals holder styr på begivenheder, der gentager sig hvert år – fødselsdage, helligdage, mærkedage, navnedage, bryllupsdage, mindedage eller hvad som helst tilpasset – og melder for hver af dem, hvor mange dage der er til næste gang, og hvilket nummer i rækken det bliver (f.eks. en persons 30. fødselsdag).

Hver begivenhed er sin egen konfigurationspost, det samme mønster Home Assistant bruger til integrationer i stil med "hjælpere" (Generic Thermostat, Threshold, Derivative, ...). Det betyder, at det ikke kræver en særlig vælger inde i denne integration at finde og redigere en bestemt begivenhed senere – **Indstillinger → Enheder & tjenester** har allerede et søgefelt, og et klik på en posts **Konfigurér** åbner formularen for netop den begivenhed, udfyldt og klar til redigering.

**Spørgsmål, feedback, eller vil du bare se, hvad andre bruger den til?** Deltag i diskussionen i [tråden i Home Assistant Community](https://community.home-assistant.io/t/annuals-more-than-just-a-birthday-tracker/1017120).
