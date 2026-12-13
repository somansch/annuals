---
title: "Helligdage"
description: "Import af et lands helligdage, skoleferier og navne på dit sprog."
---

Find **hub-posten "Annuals Indstillinger"** under **Indstillinger → Enheder & tjenester → Annuals**, klik på **Konfigurér**, og vælg **"Importer begivenheder" → "Helligdage"**. Annuals bruger Python-biblioteket [`holidays`](https://pypi.org/project/holidays/) – det er allerede en afhængighed af denne integration, ikke en separat download – som dækker **over 250 lande og territorier og over 150 sprog** for helligdagsnavne, så de fleste landes helligdage er tilgængelige fra start. Vælgeren tilbyder de 249 af dem, som Home Assistants egen landevælger kender – Storbritannien står som `GB` (sin ISO-kode) og ikke som bibliotekets alias `UK`, og Kosovo er ikke tilgængeligt, fordi det slet ikke har nogen officiel kode på to bogstaver.

Guiden har tre trin:

1. **Land** – vælg fra den fulde liste, som biblioteket `holidays` understøtter.
2. **Hvad der skal importeres for det land** – fem valg:
   - **Hvilken dato**: hver helligdags **faktiske dato**, den **flyttede dato**, hvor den i praksis holdes, eller begge som separate begivenheder. Som standard kun den faktiske. Mange lande flytter en helligdag, der falder i en weekend, til en nærliggende hverdag – en amerikansk føderal helligdag på en lørdag holdes fredagen før.
   - **Hvilke dele af en ferie over flere dage**, for lande, der har dem – se [Skoleferier](#skoleferier-og-andre-ferier-over-flere-dage) nedenfor.
   - **Delstater/provinser**: lad feltet stå tomt for kun landsdækkende helligdage; vælger du nogle, kommer de regioners egne helligdage oveni.
   - **Kategorier** som `public`, `bank`, `school` eller `catholic`. Hvilke der tilbydes, afhænger helt af, hvad det lands helligdagsdata indeholder – se tabellen nedenfor.
   - **Sprog** for helligdagsnavnene, også afhængigt af landet.

   Nogle kategorier findes kun for nogle regioner – Indiens *Valgfri (kvinder)* gælder kun Himachal Pradesh, Tysklands skoleferier gælder pr. delstat. Vælges de uden en af de regioner, siger trinnet det og nævner de regioner, der har nogen, i stedet for at gå videre og importere ingenting.
3. **Hvilke helligdage** – hver helligdag, de valg giver, hver med sin næste dato (`Thanksgiving Day - 26.11.2026`), i den rækkefølge, de kommer, og et afkrydsningsfelt for hver. Kun de afkrydsede importeres. Når flere kategorier er valgt, følger hver helligdags kategori i parentes. Fjerner du krydset ved en helligdag, der allerede er i Annuals, forbliver den, som den er; det er **Fjern begivenheder → Helligdage**, der er til at fjerne.

En helligdag, som hele landet holder, gemmes **én gang**, uden en region, uanset hvor mange af det lands regioner du importerer; kun helligdage, som en region har for sig selv, gemmes pr. region. Så import af Californien og Utah giver dig én Thanksgiving plus Cesar Chavez Day for Californien og Pioneer Day for Utah.

| Kategori | Betydning |
|---|---|
| Offentlig | Lovbestemte nationale helligdage |
| Bankfridag | Specifikt bankernes fridage |
| Myndigheder | Offentlige kontorer og myndigheder har lukket |
| Skoleferie | Skolernes ferier og fridage (flere dage, f.eks. sommerferien – se [Skoleferier](#skoleferier-og-andre-ferier-over-flere-dage)) |
| Valgfri | Valgfrie helligdage |
| Valgfri (kvinder) | Valgfrie helligdage kun for kvindelige ansatte (Indien: Himachal Pradesh – Raksha Bandhan, Karwa Chouth, Bhai Duj) |
| Uofficiel | Holdes, men er ikke fastsat ved lov |
| De facto | Holdes i praksis i hele landet uden formel lovstatus (f.eks. Schweiz, Sverige) |
| Halv dag | Helligdag på en halv dag |
| Forsvaret | Mærkedage, der er særlige for militæret |
| Arbejdsdag | En arbejdsdag, selv om den ligger tæt på en helligdag (dag, der arbejdes ind) |
| Katolsk / Kristen / Protestantisk / Ortodoks / Jødisk / Islamisk / Hinduistisk / Sabæisk / Jesidisk | Religiøse mærkedage |
| Albansk / Armensk / Bosnisk / Romani / Serbisk / Tyrkisk / Vlakisk | Etniske mindretals og samfunds mærkedage (mest Nordmakedoniens multietniske kalender) |

Hvilke kategorier der tilbydes for et bestemt land, afhænger helt af, hvad det lands data i biblioteket `holidays` indeholder – de fleste har kun Offentlig (og måske Bankfridag/Skoleferie); de etniske og mindretalsspecifikke ovenfor er sjældne undtagelser for bestemte lande.

Kører du guiden igen senere for det samme land (og den samme delregion), opdateres de afkrydsede begivenheder, der allerede findes, i stedet for at der oprettes dubletter. En helligdag, landet har fået siden, vises på listen uden kryds – sæt kryds for at tilføje den. Resultatet siger, hvad der er hvad, f.eks. `16 holiday event(s) queued for US (7 new, 9 updated)`. En helligdag genkendes på sit navn på bibliotekets eget standardsprog uden hensyn til store og små bogstaver – biblioteket omskriver af og til kun et navns store bogstaver og intet andet (fem af de ti nederlandske offentlige helligdage ændrede sig sådan mellem to udgivelser), og det fik tidligere en ny import til at tilføje en ekstra kopi af hver. Hvor et sådant par allerede findes, beholder den første start efter opdateringen til v3.2.0 stavemåden med store bogstaver, flytter de helligdagsnavne, du har skrevet, over på den og fjerner den anden, og begge nævnes i loggen.

At vælge **flere kategorier på én gang har altid givet én post pr. helligdag**, hvor de dækker den samme dato – biblioteket opfører en lovbestemt helligdag under både *offentlig* og *myndigheder*, ofte med forskellige navne i hver. Siden v3.2.0 gælder det også, når kategorierne importeres efter hinanden, og på tværs af de kategorier, der allerede er importeret: **offentlig vinder**. En offentlig helligdag erstatter, hvad der ellers står på dens dato, en import af en anden kategori springes over, hvor noget allerede dækker den, og mellem to kategorier, der ikke er offentlige, bliver den, der blev importeret først. Skoleferier over flere dage er ikke omfattet af dette, og det er en helligdags *(observed)*-post heller ikke, da den bevidst er adskilt fra den bogstavelige.

## Skoleferier og andre ferier over flere dage

![Et kort med start og slut på to tyske delstaters skoleferier samt start og slut på en ferierejse over flere dage](../../../assets/docs/annuals-card-holiday-school-and-vacation.png)

De fleste helligdage er en enkelt dag. Det er skoleferier ikke, og importen behandler dem som de ferier, de er. Tre afkrydsningsfelter afgør, hvad du får, i enhver kombination:

| Indstilling | Opretter | Standard |
|---|---|---|
| **Importer feriens første dag** | `Summer Break (start)` | Til |
| **Importer feriens sidste dag** | `Summer Break (end)` | Fra |
| **Importer hver feriedag** | `Summer Break (day 1)` … `(day 45)`, én begivenhed for hver | Fra |

De tilføjelser oversættes til Home Assistants eget sprog – en tysk server skriver `(Beginn)`, `(Ende)`, `(Tag 3)`. Ordlyden ligger fast, når posten oprettes, så et senere skift af serversprog omdøber ikke begivenheder, du allerede har.

Indstillingerne vises kun for lande, hvis helligdagsdata faktisk indeholder sådanne ferier – i praksis den håndfuld, der har kategorien **Skoleferie**. Alt andet importeres præcis som før.

**Den første og den sidste dag beregnes, de tages ikke fra dataene.** En skolekalender angiver kun skoledage: Bayerns efterårsferie 2026 er opført som man. 2. nov. til fre. 6. nov. Men skolen slutter fredagen før og begynder igen mandagen efter, så ferien varer i virkeligheden fra lør. 31. okt. til søn. 8. nov. – og det er den, der importeres. Den første dag findes ved at tælle tilbage over weekenden og eventuelle tilstødende offentlige helligdage, den sidste dag ved at tælle frem på samme måde. Weekenden kommer fra landet selv og antages ikke at være lørdag og søndag, så Israels weekend fredag/lørdag giver også de rigtige datoer. En offentlig helligdag, der støder op til en ferie, tages også med: en ferie i Berlin, der kun er opført som fredagen efter Kristi himmelfartsdag, importeres som torsdag til søndag, fordi torsdagen er Kristi himmelfartsdag.

**Ét navn kan dække flere ferier.** Bayern opfører både sin februarferie og sin påskeferie som `Oster-/Frühjahrsferien`; alle tyske delstater opfører slutningen af den ene juleferie og begyndelsen af den næste som `Weihnachtsferien`. Ferier findes derfor som rækker af sammenhængende dage og ikke ud fra navnet, og en ferie, der går hen over nytår, forbliver én ferie i stedet for at blive delt ved 1. januar. En offentlig helligdag *inde i* en ferie deler den heller ikke, selv om den ikke er en skoledag og derfor ikke er opført – Baden-Württembergs påskeferie har langfredag, en weekend og 2. påskedag midt i. Kun en almindelig arbejdsdag imellem gør den til to ferier.

**Sammensatte navne skilles ad.** Hvor to ferier deler ét sammensat navn, får hver ferie sit eget: `Oster-/Frühjahrsferien` bliver til `Osterferien` og `Frühjahrsferien`, og på engelsk bliver `Easter/Spring Break` til `Easter Break` og `Spring Break`. Hvilken halvdel der hører til hvilken ferie, afgøres af de offentlige helligdage, ferien faktisk indeholder, aldrig af den rækkefølge, halvdelene er skrevet i – Bayern skriver påsken først, men det er dens *senere* ferie, der er påskeferien, og februarferien, der er forårsferien. En ferie, der slet ikke indeholder nogen offentlig helligdag, får den halvdel, som ingen helligdag binder til noget bestemt sted; sådan ender både Bayerns februarferie og Hamburgs martsferie som `Frühjahrsferien`. Hvor et sprog bygger sammensætningen den anden vej rundt – ukrainsk og thai sætter det fælles ord først og skråstregen i halen – forbliver navnet helt i stedet for at blive delt forkert. Ferier, der ikke kan skelnes på denne måde, beholder det sammensatte navn, nummereret `(2)`, `(3)`.

Skærmbilledet ovenfor er ét kort, der viser det hele på én gang – Bayerns og Baden-Württembergs skoleferier importeret med **første dag** og **sidste dag** afkrydset, plus en ferierejse over flere dage ([Begivenheder, der strækker sig over flere dage](../one-time/#begivenheder-der-strækker-sig-over-flere-dage)) og, ved *Vacation*, en almindelig engangsbegivenhed på én dag, der ikke har nogen tilføjelse, fordi der ikke er noget at skelne. To detaljer er værd at bemærke:

- **De to delstater er forskellige dér, hvor de faktisk er forskellige.** Deres efterårsferier begynder med en uges mellemrum (24. okt. og 31. okt.), og deres juleferier med en dags mellemrum (23. dec. og 24. dec.), så de forbliver separate rækker. Men begge juleferier *slutter* den samme søndag, og med *Slå helligdage sammen, som flere lande deler* slået til viser den ene række begge steder: `DE (Baden-Württemberg) · DE (Bayern)`. Sammenlægningen sker for hver del af en ferie, ikke for hver ferie.
- **Hver dato er beregnet, ingen af dem er opført.** Lør. 24. okt., lør. 31. okt., søn. 1. nov., søn. 8. nov. – alle er weekenddage, ingen af dem er en skoledag, ingen af dem står i helligdagsdatabasen. Det er de dage, skolen faktisk slutter og begynder igen.

> **Bemærk:** Hvis du har importeret skoleferier med en tidligere version, så importer det samme land og den samme region igen: de poster opdateres på stedet og flyttes fra den første opførte skoledag til den dag, skolen faktisk slutter. Intet bliver dubleret, og intet skal fjernes først.

## Helligdagsnavne på dit sprog

Hver importeret helligdag beholder det navn, den blev importeret under. Hvor biblioteket `holidays` ikke har nogen oversættelse til dit sprog – eller hvor du bare vil have en anden ordlyd – klikker du på **Konfigurér** ved den helligdag og vælger **Navn og oversættelser**: vælg et sprog, skriv navnet, færdig. Det importerede navn kan også redigeres, så `Assumption Day` kan blive til `Assumption of Mary`.

En børsdag har to felter dér, ét pr. formulering: dens **Navn**, markedets status (`European Central Bank closed`), udfyldt på forhånd med, hvordan Annuals formulerer den på det sprog, du har valgt, og dens **Anledning**, den helligdag, den falder på (`New Year's Day`). Kortet viser begge på læserens sprog, hvor du har skrevet dem.

Disse navne kan eksporteres og importeres igen via deres egen CSV, adskilt fra eksporten af begivenheder: **Konfigurér → Oversættelser af helligdage**. Kun helligdage, du faktisk har givet et navn, er med i den. Dens kolonner er `country,subdivision,category,holiday_key,observed,language,name,status` – for en børsdag er `name` dens anledning og `status` dens eget navn, for en helligdag forbliver `status` tom. En fil fra før `status` fandtes importeres, som den altid har gjort.

Når du giver flere landes udgaver af én helligdag det samme navn, kan kortet også samle dem i én række – se [Helligdage fra flere steder](../card-settings/#helligdage-fra-flere-steder).
