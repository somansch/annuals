---
title: "Hvad kortet viser"
description: "Datoformat, nedtælling, helligdage fra flere steder, opgaver og eksterne kalendere."
---

## Datoformat

**Datoformat** (Indstillinger → Generelt) afgør, hvordan [kolonnen Dato](../card-list/#rækkekolonner) skriver en begivenheds dato. Otte muligheder, hver vist i rullelisten som en rigtig dato og ikke som et navn, så du vælger ved at se på resultatet:

| Mulighed | en-US | de |
|---|---|---|
| Kort (standard) | Aug 11 | 11. Aug. |
| Kort, år ved behov | Aug 11 / Aug 11, 2027 | 11. Aug. / 11. Aug. 2027 |
| Kort med ugedag | Wed, Aug 11 | Mi., 11. Aug. |
| Numerisk | 8/11 | 11.8. |
| Numerisk med år | 8/11/2027 | 11.8.2027 |
| Lang | August 11, 2027 | 11. August 2027 |
| Kun ugedag | Wednesday | Mittwoch |
| Fuld | Wed, Aug 11, 2027 | Mi., 11. Aug. 2027 |

Rækkefølgen af dag og måned, skilletegn og månedernes stavemåde kommer fra browserens egne sprogdata, så hvert af de 18 sprog får sine egne konventioner, uden at du skal indstille noget. Den anden mulighed tilføjer kun året for datoer uden for det aktuelle år – praktisk på et kort med begivenheder, der gentages hvert år, hvor året er støj lige indtil den ene post, hvor det ikke er det (en [engangsbegivenhed](../one-time/#på-home-assistants-egne-kort) to år ude i fremtiden eller en begivenhed, der netop har passeret nytår).

Den samme indstilling styrer pladsholderen `{date}` i [kolonner med brugerdefineret tekst](../card-list/#rækkekolonner) og **Vis dato** i [Timeline-layoutet](../card-timeline/), så ét kort læses ensartet. Den fulde dato, der vises ved klik på en nedtælling, er bevidst holdt udenfor: dens opgave er at skrive dagen entydigt ud, uanset hvad kolonnerne er sat til.

**Skriv "I dag"** (lige nedenunder) styrer, om kolonnen Dato skriver "I dag" i stedet for datoen på begivenhedens egen dag. Slået til som standard; slå det fra for et kort, der skal læses som en ren datoliste.

## Nedtælling i uger og måneder

**Nedtælling** (Indstillinger → Generelt) afgør, hvordan en afstand i dage skrives. **Uger, måneder og år**, som er standard, beholder dagene for alt, der er nærmere end to uger – *i dag*, *i morgen*, *om 9 dage* – og runder derefter til den enhed, der læses naturligt: *om 2 uger* ved 14 dage, *om 8 uger* ved 55, *om 2 måneder* ved 60, *om 2 år* ved 730. **Dage** er *om 47 dage* og *for 120 dage siden* hele vejen, og det var, hvad hvert kort sagde, før denne indstilling fandtes. Ordlyden er browserens egen for kortets sprog, så *za 3 tygodnie* tæller uger, som polsk gør det, uden at kortet behøver at vide hvordan. Den gælder overalt, hvor kortet tæller: i kolonnen Nedtælling, i pladsholderen `{when}` og i sætningen i [Timeline](../card-timeline/).

## Helligdage fra flere steder

Når et kort har helligdage fra mere end ét land eller én region, afgør tre indstillinger på fanen Indstillinger → Begivenheder, hvordan det læses.

**Slå helligdage sammen, som flere lande deler** samler én helligdag, der holdes flere steder, i en enkelt række med stederne opført efter navnet. **Regionformat** skriver en region som `US (California)` i stedet for `US (CA)`; landet forbliver en kode under alle omstændigheder.

![Helligdage fra fem amerikanske delstater på ét kort, med fælles helligdage slået sammen til en enkelt række](../../../assets/docs/annuals-card-holiday-joined-2.png)

Landsdækkende helligdage viser kun landet (`US`), fordi det er dér, de gælder; en sammenlagt række viser hvert sted, den kommer fra (`US (Hawaii) · US (Illinois)`).

**Lande og regioner** begrænser kortet til noget af det, du har importeret. Er alle valgt, er der intet filter, så et land, der importeres senere, dukker op, uden at du skal tilbage til indstillingen. Bemærk, at landsdækkende helligdage ikke har nogen region, så hvis du kun vælger `US (California)`, vises Californiens egne helligdage uden de føderale – tilføj `US` for at få dem tilbage.

### Når der ikke slås sammen

Sammenlægningen går efter **navnet**, så to steder, der kalder den samme dag noget forskelligt, forbliver adskilte – `Day After Thanksgiving` og `Friday After Thanksgiving` i skærmbilledet ovenfor er den samme fredag. Det er det, [Navn og oversættelser](../holidays/#helligdagsnavne-på-dit-sprog) er til: omdøb den ene, så den svarer til den anden, og næste gang kortet tegnes, er de slået sammen.

På tværs af lande er det normaltilfældet og ikke undtagelsen, for biblioteket `holidays` har hvert lands navne på det lands egne sprog – og der er ingen grund til, at en spansk eller fransk kalender også skulle være oversat til tysk. Importer 15. august fra Bayern, Saarland, Spanien, Frankrig og Italien, og du får `Mariä Himmelfahrt`, `Asunción de la Virgen`, `Assomption` og `Ferragosto`: én helligdag, fem poster, fire forskellige navne, så kun de to tyske slås sammen.

Giv de tre ikke-tyske det tyske navn én gang, og hele sættet samles i én række:

![Én helligdag, der holdes fem steder i fire lande, slået sammen til en enkelt række](../../../assets/docs/annuals-card-holiday-joined.png)

Det samme trick klarer et land, hvis sprog biblioteket slet ikke dækker: uanset hvad den blev importeret under, kan du give den et navn på hvert af de 18 sprog, og kortet bruger det, der passer til dets egen sprogindstilling.

## Opgaver

Indstillinger → Begivenheder → **Opgaver** peger kortet på en eller flere af dine eksisterende `todo.*`-lister. Hver begivenhed, der stadig har et åbent punkt på en af dem, får en lille nål som badge på sit ikon – en påmindelse om, at der stadig er noget at gøre ved den, lige dér hvor du allerede kigger:

![Nåle som opgavebadges i liste- og Timeline-layoutet](../../../assets/docs/annuals-card-todo-tasks.png)

Intet skal forbindes i hånden. Kortet finder selv ud af, hvilket punkt der hører til hvilken begivenhed:

- **Forfaldsdatoen først**, altid. Et punkt uden forfaldsdato, eller et, der forfalder en anden dag end begivenheden, knyttes aldrig til den – uanset hvad dets tekst siger.
- **Derefter punktets egen tekst**, som vurderes efter begivenhedens **fulde navn**, **navn**, **type** og **jubilæumsnummer** i den rækkefølge. Så "Køb en gave til Anna Miller" slår et blot "Køb en gave", der kun tilfældigvis har samme dato.
- **Står det lige, sker der intet.** Passer et punkt lige godt til to begivenheder den dag, knyttes det ikke til nogen af dem, i stedet for at der gættes – badget vises kun dér, hvor kortet faktisk er sikkert.

Det passer naturligt sammen med den valgfri sporing af opgaver i det medfølgende [påmindelses-blueprint](../blueprint/), som allerede skriver begivenhedens dato og navn i hvert punkt – men punkter skrevet i hånden virker præcis lige så godt, så længe forfaldsdatoen er rigtig.

**Fuldfør fra kortet** (slået til som standard, samme afsnit): et klik på ikonet for en begivenhed med badge beder om bekræftelse og markerer derefter alle den begivenheds åbne punkter som fuldført. Virker på rækkens ikon i listelayoutet og på overskriftens ikon og den udfoldede liste Detaljer i [Timeline-layoutet](../card-timeline/). Slå det fra for at beholde badget som en ren indikator. Badget på et punkt på Timelines akse er under alle omstændigheder kun til visning, da et klik på et punkt allerede åbner dets værktøjstip.

![Et klik på ikonet for en begivenhed med badge fuldfører dens opgave fra kortet](/annuals/docs/annuals-card-todo-tasks.gif)

**Kun åbne opgaver** (Layout → Generelt → **Vis / Skjul**) gør den samme sammenligning til et filter: kun begivenheder, der stadig har et åbent punkt, vises. Det indsnævrer kontakterne **Kun VIP** / **Kun Important** ved siden af i stedet for at føje sig til dem – de to kombineres med hinanden som "enten-eller", og denne gælder derefter oveni, så alle tre slået til betyder "de VIP- eller Important-begivenheder, hvor der stadig er noget at gøre". Ligesom de to andre indsnævrer det kun Annuals' egne begivenheder: en indlejret begivenhed fra en [ekstern kalender](#eksterne-kalendere) kan aldrig have en opgave, som kortet kan se, så den bliver på listen i stedet for at blive filtreret fra af en prøve, den aldrig kunne bestå.

Badgets ikon og farver står sammen med de andre badges under Layout → Fremhævning: en til/fra-kontakt **Åbne opgaver**, det MDI-ikon, der skal bruges (`mdi:pin` som standard), og separate farver til liste og Timeline (temaets røde som standard) – præcis det samme sæt indstillinger, som VIP og Important har.

## Eksterne kalendere

Indstillinger → Begivenheder → **Eksterne kalendere** lader dig indlejre en eller flere af dine eksisterende `calendar.*`-entiteter fra Home Assistant (Google, CalDAV, en lokal kalender, en anden integrations kalender, ...) ved siden af Annuals' egne begivenheder i det samme kort. I modsætning til en Annuals-begivenhed ligger en ekstern kalenderbegivenhed på sin egen rigtige dato – ikke på en årligt gentaget "næste gang" – og inden for en dag, den deler med andre begivenheder, sorteres den efter sit eget klokkeslæt (heldagsbegivenheder først, derefter begivenheder med klokkeslæt, de tidligste først); en Annuals-begivenhed sorteres, som om den varede hele dagen, medmindre den er en [engangsbegivenhed med et klokkeslæt](../one-time/#et-tidspunkt-på-dagen).

Vælg så mange kalendere, du vil, i entitetsvælgeren; begivenhederne fra hver af dem inden for kortets indstillede dagsvindue (`days_ahead`/`days_past`/`soon_days`, som for alt andet) hentes automatisk ind – intet importtrin, ingen separat post og ingen virkning på Annuals' egne filtre `types`/`categories`/VIP/Important, som simpelthen ikke gælder for en kalenderbegivenhed.

En post, der dækker flere dage – en ferie i en fælles familiekalender, en konference, en skoleferie – følger **Flerdagsbegivenheder** (Indstillinger → Begivenheder), den samme indstilling som en [engangsbegivenhed med en slutdato](../one-time/#begivenheder-der-strækker-sig-over-flere-dage): dens første dag, dens sidste dag, begge dele eller én række pr. dag. Hver række siger, hvilken del den er, *Skitur (start)* / *(slut)* / *(dag 3)*, på kortets eget sprog. En heldagspost læses, som Home Assistant melder den, hvor slutningen er morgenen efter – så en post fra mandag til fredag er fem dage, ikke seks – og en med klokkeslæt, der går hen over midnat, tæller de dage, den faktisk berører, med starttidspunktet på den første række og sluttidspunktet på den sidste. En almindelig aftale, der begynder og slutter samme dag, er urørt.

Sådan viser du en kalenderbegivenheds eget tidsrum, sted eller beskrivelse:

- **Listelayout**: tilføj en kolonne **Klokkeslæt**, **Sted** og/eller **Beskrivelse** ([Rækkekolonner](../card-list/#rækkekolonner)), eller brug de samme tre kontakter direkte på selve typefeltet (gruppen **Kun eksterne kalendere** under [Rækkekolonner](../card-list/#rækkekolonner)) – under alle omstændigheder er de tomme for en begivenhed, der ikke har nogen af dem.
- **Timeline-layout**: slå **Vis klokkeslæt** / **Vis sted** / **Vis beskrivelse** til (Layout → Timeline → Indstillinger) – hver tilføjes i den samme parentes til sidst, som **Vis dato** allerede bruger, f.eks. "...er om 3 dage (15.00–16.00 · Hjemme · Ugentligt møde)". Alle fire er uafhængige kontakter; enhver kombination (eller ingen) kan være slået til på én gang.

En kalenderbegivenheds ikon kommer fra kildekalenderens eget ikon. Farven på dens punkt og tekst følger netop den kalenders egen **Kalenderfarve** – hver indlejret kalender beholder sin egen farve i stedet for at dele én. Dens "type"-tekst – dér, hvor en række eller en sætning i Timeline ellers ville vise en – er som standard kildekalenderens eget navn, f.eks. "Teammøde - Familie", ligesom en Annuals-begivenhed viser "Anna - Fødselsdag" (slå det fra med kontakten **Kalendernavn**, når Klokkeslæt/Sted/Beskrivelse allerede siger nok).

Klokkeslæt, Sted og Beskrivelse får hver sin egen række under **Eksterne kalenderfelter** på fanen Design, uanset om feltet står i en kolonne for sig eller direkte i en typekolonne, så en lang beskrivelse kan gøres mindre, uden at klokkeslættet over den skrumper. Alle tre har som standard temaets sekundære tekstfarve. At give dem et andet udseende end Annuals-felterne omkring dem er som regel nok til at skelne en indlejret kalenderpost fra en Annuals-begivenhed med ét blik uden at tilføje en kolonne, der siger det. Gruppen vises først, når en kalender faktisk er indlejret.

## Hvad der er forbi

**Det, der er forbi, forsvinder** (Indstillinger → Periode) tager en af dagens begivenheder af kortet, når dens sluttidspunkt er passeret. En aftale fra kl. 14 til 15 er væk kl. 15, og en med start, men uden slutning, i det øjeblik den begynder. Rækken forsvinder af sig selv: kortet sætter en timer til det minut i stedet for at vente på, at noget andet tegner det igen, så et betjeningspanel, der står åbent, følger med.

Kun begivenheder med et klokkeslæt berøres – aftaler fra en [ekstern kalender](#eksterne-kalendere) og en Annuals-begivenhed, der har fået et **Tidspunkt**. En heldagsbegivenhed bliver stående, til dagen er forbi, som den altid har gjort, og det gør alt på en anden dag også. Mens en periode er på skærmen via [Kalendernavigation](../card-navigation/#kalendernavigation), vises hele perioden under alle omstændigheder, også tidligere dage.

Slået til fra start. Slået fra bliver dagens begivenheder stående til midnat.
