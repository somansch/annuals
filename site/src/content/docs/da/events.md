---
title: "Tilføj en begivenhed"
description: "Slagsene af begivenheder, deres felter og datoer, der følger en regel eller et interval."
---

Under **Indstillinger → Enheder & tjenester** klikker du på integrationsfeltet **"Annuals"** for at åbne listen over eksisterende poster og derefter på **Tilføj emne** – én gang pr. begivenhed. (Du går kun gennem **Tilføj integration** én gang, under [opsætningen](../setup/); hver begivenhed derefter tilføjes inde fra feltet "Annuals".)

Det første skærmbillede spørger, **hvilken slags begivenhed det er**, fordi svaret afgør, hvad den efterfølgende formular skal spørge om:

| | Slags | Omfatter |
|---|---|---|
| 🎂 | **En årlig dato for nogen** | Fødselsdag, Mærkedag, Navnedag, Bryllupsdag, Mindedag, Kæledyrs fødselsdag, Jubilæum på arbejdet |
| ⏳ | **En engangsbegivenhed** | Engangsbegivenhed – en enkelt dato, der slettes automatisk, når den er forbi, medmindre du beholder den |
| 🗓️ | **En tilpasset begivenhed** | Tilpasset – din egen årlige dato, på en dag eller efter en [regel](#datoer-der-er-en-regel-ikke-en-dag) |

Hver slags får derefter en formular med kun sine egne felter i stedet for én formular med alle felter og etiketter, der forklarer, hvilke typer de ikke gælder for. Når du senere redigerer en begivenhed, springes dette skærmbillede over: begivenheden har allerede valgt sin slags, så **Konfigurér** åbner dens formular direkte.

![Det første skærmbillede, når en begivenhed tilføjes, med valget mellem en årlig dato for nogen, en engangsbegivenhed og en tilpasset begivenhed](../../../assets/docs/annuals-add-event.png)

| Felt | Beskrivelse |
|---|---|
| **Navn** | Hvis begivenhed det er (f.eks. "Anna"). Bliver til postens titel og entitetens navn (sammen med Efternavn, hvis det er angivet). |
| **Efternavn** | Valgfrit, tilbydes ikke for helligdage. Lader dig holde for- og efternavn adskilt – brug f.eks. kun fornavnet på et kompakt kort eller det fulde navn andre steder. Findes som sensorattributterne `last_name` og `full_name` (for- og efternavn, eller kun fornavn, hvis intet efternavn er angivet) og som pladsholderne `{last_name}`/`{full_name}` og egne kolonnetyper i [kortet til betjeningspanelet](../card/). |
| **Person** | Valgfrit, kun for de syv årlige typer. En person i Home Assistant, hvis billede står for denne begivenhed: sensoren har det som sit `entity_picture`, [kortet](../card/) tegner det i stedet for ikonet, og [påmindelses-blueprintet](../blueprint/) vedhæfter det til push-notifikationen. Et nyt foto på personen er også et nyt foto her. |
| **Begivenhedstype** | De typer, denne slags omfatter – hver får et passende ikon og sin egen samlede kalender. Engangsbegivenhed og Tilpasset omfatter hver kun én type, så deres rulleliste siger, hvilken det er, i stedet for at tilbyde et valg. Af samme grund kan en begivenhed ikke ændres fra én slags til en anden; slet den, og tilføj den igen. |
| **Dag** / **Måned** | Den dato, der gentages. Bevidst separate felter i stedet for en datovælger – en vælger ville få dig til at klikke tilbage måned for måned for at nå et fødselsår som 1970. En **tilpasset** begivenhed kan få en regel i stedet for en dag – *den første søndag i september* – se [Datoer, der er en regel, ikke en dag](#datoer-der-er-en-regel-ikke-en-dag) nedenfor. |
| **År** | Skriv det direkte (ét tastetryk i stedet for en vælger). Valgfrit for en årlig eller tilpasset begivenhed – lad det stå tomt, når det er ukendt, så skjules attributten `occurrence_number`, da den ikke kan beregnes uden et startår. Påkrævet for en **engangsbegivenhed**, som er én præcis dato og ikke har noget ukendt år at lade stå tomt. |
| **Slutdato** | **Kun engangsbegivenheder**, valgfrit – se [Begivenheder, der strækker sig over flere dage](../one-time/#begivenheder-der-strækker-sig-over-flere-dage). |
| **Tidspunkt** / **Sluttidspunkt** | **Kun engangsbegivenheder**, valgfrit – se [Et tidspunkt på dagen](../one-time/#et-tidspunkt-på-dagen). |
| **Behold efter datoen** / **Dage at beholde** | **Kun engangsbegivenheder**, valgfrit – se [Behold en begivenhed efter dens dato](../one-time/#behold-en-begivenhed-efter-dens-dato). |
| **Placering i måneden** / **Ugedag** | **Kun tilpassede begivenheder**, valgfrit, begge sammen – se [Datoer, der er en regel, ikke en dag](#datoer-der-er-en-regel-ikke-en-dag). |
| **Gentages hver** / **…måneder eller år** | **Kun tilpassede begivenheder**, valgfrit, begge sammen – se [Datoer, der gentages med få måneders eller års mellemrum](#datoer-der-gentages-med-få-måneders-eller-års-mellemrum). |
| **Tilsidesæt ikon** | Valgfrit. Home Assistants egen ikonvælger. Lad det stå tomt for at bruge typens standardikon. |
| **VIP Annual** | Valgfrit, slået fra som standard. Markerer netop denne begivenhed som VIP – uafhængigt af type og jubilæumsnummer, f.eks. et nært familiemedlems fødselsdag, som altid skal skille sig ud. Udelukkende en markering til visning: [kortet](../card/) kan filtrere på kun VIP og vise et særligt badge. |
| **Afdød** | Valgfrit, slået fra som standard, for fødselsdage, navnedage, kæledyrs fødselsdage og bryllupsdage: personen er død. Dagen beholdes og markeres – sensoren har `deceased: true`, dens påmindelse lyder *Ville have været i dag*, og kortet siger, hvad dagen ville have været. Se [Dage for mennesker, der er døde](../special-days/#dage-for-mennesker-der-er-døde). |

| Type | Standardikon |
|---|---|
| Fødselsdag | `mdi:cake-variant` |
| Mærkedag | `mdi:calendar-star` |
| Navnedag | `mdi:calendar-account` |
| Bryllupsdag | `mdi:ring` |
| Mindedag | `mdi:candle` |
| Kæledyrs fødselsdag | `mdi:paw` |
| Jubilæum på arbejdet | `mdi:briefcase` |
| Tilpasset | `mdi:calendar-heart` |
| Engangsbegivenhed | `mdi:timer-sand` |

**Engangsbegivenhed** adskiller sig fra alle andre typer: den gentages aldrig, så dens år er påkrævet (ikke valgfrit), og den har intet jubilæumsnummer og ingen milepæl under Annual Indstillinger. Når datoen er passeret, slettes den automatisk ved den følgende midnat – ingen manuel oprydning nødvendig. Den er tænkt til en enkelt dateret ting, du vil have en nedtælling til, f.eks. en bestilt familieferie, og som der ingen grund er til at beholde, når den er forbi. Hvor der er en – en dato at tælle dagene siden – slår du [Behold efter datoen](../one-time/#behold-en-begivenhed-efter-dens-dato) til.

To typer mere, **Helligdag** og **Børs**, tilbydes ikke i denne formular – en helligdag har ikke sin egen faste dag/måned/år (datoen skifter fra land til land og fra år til år), så den oprettes kun via [Import af helligdage](../holidays/), og en børsdag via [sin egen import](../stock-exchange/).

For at redigere eller fjerne en begivenhed bagefter finder du dens post under **Indstillinger → Enheder & tjenester → Annuals** og bruger **Konfigurér** (redigere) eller menuen "⋮" (slette).

For at tilføje mange begivenheder på én gang i stedet for én ad gangen, se [Annuals Indstillinger](../settings/).

## Datoer, der er en regel, ikke en dag

Nogle datoer er ikke en dato. Mors dag er den anden søndag i maj, så den er 10. maj det ene år og 9. maj det næste; fars dag i Australien er den første søndag i september. Sådanne dage er mærkedage snarere end helligdage, så databasen bag [Import af helligdage](../holidays/) har dem for det meste ikke med – og en fast dag og måned ville være rigtig ét år og forkert alle andre.

Derfor kan en **tilpasset** begivenhed få en regel i stedet for en dag. Dens formular har to felter mere til det: **Placering i måneden** (*Første*, *Anden*, *Tredje*, *Fjerde* eller *Sidste*) og **Ugedag**. Sammen med **Måned** ovenover er det hele reglen. Lad begge stå tomme – sådan åbner formularen – og begivenheden beholder den almindelige dag og måned, du har indtastet, præcis som før.

De to felter findes i formularen til den tilpassede begivenhed og ikke i nogen anden, og det er gevinsten ved at vælge slagsen af begivenhed først. Enhver anden type er én bestemt persons egen dato: en fødselsdag er på den dag, den skete, ikke på den anden søndag i noget som helst.

| Mærkedag | Regel |
|---|---|
| Mors dag (USA og de fleste lande) | Anden søndag i maj |
| Fars dag (USA, Storbritannien, Canada) | Tredje søndag i juni |
| Fars dag (Australien, New Zealand) | Første søndag i september |
| Friendship Day (USA) | Første søndag i august |
| Sweetest Day (USA) | Tredje lørdag i oktober |

Et par bemærkninger om grænserne:

- **De to felter hører sammen.** Udfylder du det ene og ikke det andet, afvises det i stedet for at blive halvt anvendt, så en begivenhed aldrig ender på en dato, ingen har valgt.
- **Feltet Dag læses ikke, mens en regel er sat** – det står præcis, som du skrev det, så begivenheden vender tilbage til den dato, når reglen ryddes.
- **Der er ingen *Femte*.** To ud af tre måneder har ingen femte søndag, så det ville være et valg, der stiltiende giver ingenting i de fleste år. ***Sidste*** er det, man mener, når man leder efter den, og det er en regel i sig selv: *sidste mandag i maj* er den fjerde mandag nogle år og den femte andre.
- **Valentinsdag er ikke en kandidat**, selv om den ligner en – den er 14. februar hvert år. Tilføj den som en tilpasset begivenhed med en dag og en måned, som før.
- **To former kan en regel af denne slags ikke udtrykke**: en dato, der tælles fra en anden (Black Friday er dagen efter Thanksgiving; valgdagen i USA er tirsdagen efter den første mandag i november), og alt, der er knyttet til påsken, som flytter sig efter sin egen beregning. Begge dele kræver stadig en fast dato hvert år eller en kalender for sig.
- **Helligdage, der *er* i helligdagsdatabasen, berøres ikke.** Thanksgiving, Memorial Day og resten finder allerede selv deres dato for hvert år – importer dem som sædvanligt, og intet her gælder for dem.

Sensoren melder, hvor reglen landede, i `next_date`, som den gør for hver begivenhed, og har selve reglen som attributterne `weekday` (mandag = 0) og `nth` (`-1` for den sidste). En begivenhed uden regel har ingen af dem og er uændret i enhver henseende.

## Datoer, der gentages med få måneders eller års mellemrum

Ikke alt, der er en nedtælling værd, kommer én gang om året. Tandlægen vil se dig hver sjette måned, bilen skal til syn hvert andet år, et pas fornyes hvert tiende – og en begivenhed formet som en fødselsdag, der gentages på sin dag hvert år, kan ikke sige det. Derfor kan en **tilpasset** begivenhed i stedet få et interval: **Gentages hver** med et tal og **…måneder eller år** ved siden af. Sammen med dag, måned og år ovenover er det hele reglen – *fra 10. marts 2026, hver 6. måned* – og begivenheden lander på 10. september 2026, 10. marts 2027 og så videre, med dagen i måneden bevaret og rykket tilbage til den sidste dag i en måned, der ikke har en 31.

Hvad der følger af det:

- **Året er nødvendigt.** Et interval tælles fra den gemte dato, og en dato uden år har intet at tælle fra – det siger formularen i stedet for at gætte.
- **Jubilæumsnummeret tæller trin**, ikke år: den gemte dato er 0, ét interval senere er 1. Badget på kortet og `occurrence_number` på sensoren læses begge sådan, og [milepælene](../settings/#annual-indstillinger-automatiske-milepæle) for Tilpasset gælder for det som for ethvert andet nummer.
- **Ikke sammen med en regel.** *Hver 6. måned* og *den første søndag i måneden* er to forskellige former for gentagelse; formularen afviser begge på én gang.
- **Kalenderen viser hvert trin i perioden** – en halvårlig begivenhed to gange på et år, en femårlig for det meste slet ikke – og [kortets](../card/) [kalendernavigation](../card-navigation/#kalendernavigation) gør det samme, når du bladrer gennem månederne.
- **CSV'en har det med** som to kolonner, `interval` og `interval_unit` – se [Import af begivenheder fra en CSV-fil](../import-csv/).

Sensoren melder `interval` og `interval_unit` som attributter, der mangler på hver begivenhed uden et interval. Står begge felter tomme, bliver begivenheden på sin dag én gang om året, præcis som før.
