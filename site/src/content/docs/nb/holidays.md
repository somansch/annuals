---
title: "Helligdager"
description: "Importer et lands helligdager og skoleferier, med navn på ditt språk."
---

Finn **hub-oppføringen «Annuals-innstillinger»** under **Innstillinger → Enheter og tjenester → Annuals**, klikk på **Konfigurer**, og velg **«Importer hendelser» → «Helligdager»**. Annuals bruker Python-biblioteket [`holidays`](https://pypi.org/project/holidays/) – allerede en avhengighet av denne integrasjonen, ikke en egen nedlasting – som dekker **mer enn 250 land og territorier og mer enn 150 språk** for navnene på helligdagene, så de fleste lands helligdager er tilgjengelige uten videre. Velgeren tilbyr de 249 av dem som Home Assistants egen landvelger kjenner igjen – Storbritannia står som `GB` (ISO-koden) i stedet for bibliotekets alias `UK`, og Kosovo er ikke tilgjengelig fordi landet ikke har noen offisiell tobokstavskode i det hele tatt.

Veiviseren har tre steg:

1. **Land** – velg fra hele listen `holidays`-biblioteket støtter.
2. **Hva som skal importeres for landet** – fem valg:
   - **Hvilken dato**: hver helligdags **faktiske dato**, den **flyttede datoen** som gjelder i praksis, eller begge som egne hendelser. Bare den faktiske, som standard. Mange land flytter en helligdag som faller i en helg, til en nærliggende ukedag – en føderal amerikansk helligdag på en lørdag markeres fredagen før.
   - **Hvilke deler av en flerdagers ferie**, for land som har slike – se [Skoleferier](#skoleferier-og-andre-flerdagers-ferier) nedenfor.
   - **Delstater/provinser**: la feltet stå tomt for bare nasjonale helligdager; velger du noen, kommer regionenes egne helligdager i tillegg.
   - **Kategorier** som `public`, `bank`, `school` eller `catholic`. Hvilke som tilbys, avhenger helt av hva landets helligdagsdata inneholder – se tabellen nedenfor.
   - **Språk** for navnene på helligdagene, også avhengig av landet.

   Noen kategorier finnes bare for noen regioner – Indias *Valgfri (kvinner)* gjelder bare Himachal Pradesh, og Tysklands skoleferier gjelder per delstat. Velges de uten en av disse regionene, sier steget fra og nevner regionene som har noen, i stedet for å gå videre og importere ingenting.
3. **Hvilke helligdager** – alle helligdagene disse valgene gir, hver med sin neste dato (`Thanksgiving Day - 26.11.2026`), i rekkefølgen de kommer, og en avkrysningsboks for hver. Bare de avkryssede importeres. Når flere kategorier er valgt, står hver helligdags kategori i parentes etter den. Fjerner du haken på en helligdag som allerede er i Annuals, blir den værende som den er; det er **Fjern hendelser → Helligdager** som er til for å fjerne.

En helligdag hele landet feirer, lagres **én gang**, uten region, uansett hvor mange av landets regioner du importerer; bare helligdager en region har for seg selv, lagres per region. Importerer du California og Utah, får du altså én Thanksgiving, pluss Cesar Chavez Day for California og Pioneer Day for Utah.

| Kategori | Betydning |
|---|---|
| Offentlig | Lovfestede nasjonale helligdager |
| Bankfridag | Spesifikt bankfridager |
| Myndigheter | Offentlige kontorer stengt |
| Skoleferie | Skolefridager/-ferier (flere dager, f.eks. sommerferie – se [Skoleferier](#skoleferier-og-andre-flerdagers-ferier)) |
| Valgfri | Valgfrie helligdager |
| Valgfri (kvinner) | Valgfrie helligdager bare for kvinnelige ansatte (India: Himachal Pradesh – Raksha Bandhan, Karwa Chouth, Bhai Duj) |
| Uoffisiell | Markeres, men er ikke lovfestet |
| De facto | Markeres i praksis i hele landet, uten formell lovfesting (f.eks. Sveits, Sverige) |
| Halv dag | Halv fridag |
| Forsvaret | Merkedager for militæret |
| Arbeidsdag | En arbeidsdag selv om den ligger nær en helligdag (innarbeidingsdag) |
| Katolsk / Kristen / Protestantisk / Ortodoks / Jødisk / Islamsk / Hinduistisk / Sabeisk / Jesidisk | Religiøse merkedager |
| Albansk / Armensk / Bosnisk / Romsk / Serbisk / Tyrkisk / Vlakisk | Merkedager for etniske grupper og minoriteter (mest fra Nord-Makedonias flerkulturelle kalender) |

Hvilke kategorier som tilbys for et land, avhenger helt av hva dataene for landet i `holidays`-biblioteket inneholder – de fleste har bare Offentlig (og kanskje Bankfridag/Skoleferie); de etniske og minoritetsspesifikke ovenfor er sjeldne unntak for enkelte land.

Kjører du veiviseren på nytt senere for samme land (og delregion), oppdateres de avkryssede hendelsene som allerede finnes, i stedet for at det lages duplikater. En helligdag landet har fått siden, dukker opp i listen uten hake – kryss av for å legge den til. Resultatet sier hva som er hva, f.eks. `16 holiday event(s) queued for US (7 new, 9 updated)`. En helligdag kjennes igjen på navnet sitt på bibliotekets eget standardspråk, uten hensyn til store og små bokstaver – biblioteket endrer av og til bokstavstørrelsen i et navn og ingenting annet (fem av de ti nederlandske helligdagene ble endret slik mellom to utgivelser), og det førte tidligere til at en ny import la til en kopi av hver. Der et slikt par allerede finnes, beholder den første oppstarten etter oppdateringen til v3.2.0 skrivemåten med stor forbokstav, flytter navn du har skrevet inn selv, over på den, fjerner den andre og nevner begge i loggen.

Å velge **flere kategorier samtidig har alltid gitt én oppføring per helligdag** der de dekker samme dato – biblioteket fører en lovfestet helligdag både under *public* og *government*, ofte med ulikt navn i hver. Siden v3.2.0 gjelder det også når kategoriene importeres etter hverandre, og på tvers av kategoriene som allerede er importert: **public vinner**. En offentlig helligdag erstatter det som ellers står på datoen, en import av en annen kategori hoppes over der noe allerede dekker den, og mellom to kategorier som ikke er offentlige, blir den som ble importert først. Flerdagers skoleferier holdes utenfor dette, og det gjør også en helligdags *(observed)*-oppføring, som bevisst er atskilt fra den på den faktiske datoen.

## Skoleferier og andre flerdagers ferier

![Et kort som viser starten og slutten på skoleferiene i to tyske delstater, pluss starten og slutten på en ferietur over flere dager](../../../assets/docs/annuals-card-holiday-school-and-vacation.png)

De fleste helligdager er én enkelt dag. Skoleferier er ikke det, og importen behandler dem som de feriene de er. Tre avkrysningsbokser avgjør hva du får, i en hvilken som helst kombinasjon:

| Alternativ | Oppretter | Standard |
|---|---|---|
| **Importer feriens første dag** | `Summer Break (start)` | På |
| **Importer feriens siste dag** | `Summer Break (end)` | Av |
| **Importer hver feriedag** | `Summer Break (day 1)` … `(day 45)`, én hendelse hver | Av |

Disse suffiksene oversettes til Home Assistants eget språk – en tysk server skriver `(Beginn)`, `(Ende)`, `(Tag 3)`. Ordlyden fastsettes når oppføringen opprettes, så hendelser du allerede har, får ikke nytt navn om du bytter serverspråk senere.

Alternativene vises bare for land som faktisk har slike ferier i helligdagsdataene sine – i praksis den håndfullen som har kategorien **Skoleferie**. Alt annet importeres akkurat som før.

**Den første og den siste dagen regnes ut, de hentes ikke fra dataene.** En skolekalender fører bare skoledager: Bayerns høstferie i 2026 er oppført som mandag 2. november til fredag 6. november. Men skolen slutter fredagen før og begynner igjen mandagen etter, så ferien varer egentlig fra lørdag 31. oktober til søndag 8. november – og det er det som importeres. Den første dagen finnes ved å telle bakover over helgen og eventuelle tilstøtende helligdager, den siste ved å telle forover på samme måte. Helgen kommer fra landet selv i stedet for å antas å være lørdag og søndag, så Israels helg på fredag/lørdag gir også riktige datoer. En helligdag som ligger inntil en ferie, tas også med: En ferie i Berlin, oppført som den ene fredagen etter Kristi himmelfartsdag, importeres som torsdag til søndag, fordi torsdagen er Kristi himmelfartsdag.

**Ett navn kan dekke flere ferier.** Bayern fører både vinterferien i februar og påskeferien som `Oster-/Frühjahrsferien`; alle tyske delstater fører slutten på én juleferie og starten på den neste som `Weihnachtsferien`. Ferier finnes derfor som rekker av sammenhengende dager i stedet for etter navn, og en ferie som går over nyttår, forblir én ferie i stedet for å deles 1. januar. En helligdag *inne i* en ferie deler den heller ikke, selv om den ikke er en skoledag og derfor ikke er oppført – påskeferien i Baden-Württemberg har langfredag, en helg og andre påskedag midt i seg. Bare en vanlig arbeidsdag imellom gjør den til to ferier.

**Sammensatte navn deles opp.** Der to ferier deler ett sammensatt navn, får hver ferie sitt eget: `Oster-/Frühjahrsferien` blir til `Osterferien` og `Frühjahrsferien`, og på engelsk blir `Easter/Spring Break` til `Easter Break` og `Spring Break`. Hvilken halvdel som hører til hvilken ferie, avgjøres av helligdagene ferien faktisk inneholder, aldri av rekkefølgen halvdelene er skrevet i – Bayern skriver påsken først, men det er den *seneste* av feriene som er påskeferien, og februarferien er vårferien. En ferie uten noen helligdag i det hele tatt får halvdelen som ingen helligdag knytter til noe sted; det er slik både Bayerns februarferie og Hamburgs marsferie blir til `Frühjahrsferien`. Der et språk bygger sammensetningen motsatt vei – ukrainsk og thai setter det felles ordet først og skråstreken i halen – beholdes navnet helt i stedet for å deles feil. Ferier som ikke kan skilles fra hverandre på denne måten, beholder det sammensatte navnet, nummerert `(2)`, `(3)`.

Skjermbildet over er ett kort som viser alt dette samtidig – skoleferiene i Bayern og Baden-Württemberg importert med **første dag** og **siste dag** avkrysset, pluss en ferietur over flere dager ([Hendelser som strekker seg over flere dager](../one-time/#hendelser-som-strekker-seg-over-flere-dager)) og, ved *Vacation*, en vanlig engangshendelse på én dag, som ikke har noe suffiks fordi det ikke er noe å skille. To detaljer er verdt å legge merke til:

- **De to delstatene er ulike der de faktisk er ulike.** Høstferiene begynner med en ukes mellomrom (24. oktober mot 31. oktober) og juleferiene med en dags mellomrom (23. desember mot 24. desember), så de forblir egne rader. Men begge juleferiene *slutter* samme søndag, og med *Slå sammen helligdager flere land deler* på viser den ene raden begge stedene: `DE (Baden-Württemberg) · DE (Bayern)`. Sammenslåingen skjer per del av en ferie, ikke per ferie.
- **Alle datoene er regnet ut, ingen av dem er oppført.** Lørdag 24. oktober, lørdag 31. oktober, søndag 1. november, søndag 8. november – alle er helgedager, ingen av dem en skoledag, ingen av dem i helligdagsdatabasen. Det er dagene skolen faktisk slutter og begynner igjen.

> **Merk:** Hvis du importerte skoleferier med en tidligere versjon, importerer du det samme landet og den samme regionen på nytt: Oppføringene oppdateres på stedet og flyttes fra den første oppførte skoledagen til dagen skolen faktisk slutter. Ingenting dupliseres, og ingenting må fjernes først.

## Navn på helligdager på ditt språk

Hver importert helligdag beholder navnet den ble importert med. Der `holidays`-biblioteket ikke har noen oversettelse til ditt språk – eller der du ganske enkelt vil ha en annen ordlyd – velger du **Konfigurer** på helligdagen og så **Navn og oversettelser**: velg et språk, skriv navnet, ferdig. Det importerte navnet kan også redigeres, så `Assumption Day` kan bli til `Assumption of Mary`.

En børsdag har to felt der, ett per ordlyd: **Navn**, markedets status (`European Central Bank closed`), forhåndsutfylt slik Annuals formulerer den på språket du valgte, og **Anledning**, helligdagen den faller på (`New Year's Day`). Kortet viser hver av dem på leserens språk der du har skrevet en.

Disse navnene kan eksporteres og importeres igjen med sin egen CSV, atskilt fra eksporten av hendelser: **Konfigurer → Oversettelser av helligdager**. Bare helligdager du faktisk har gitt et navn, er med i den. Kolonnene er `country,subdivision,category,holiday_key,observed,language,name,status` – for en børsdag er `name` anledningen og `status` dens eget navn, for en helligdag står `status` tom. En fil fra før `status` fantes, importeres som den alltid har gjort.

Når du gir flere lands utgaver av én helligdag det samme navnet, kan kortet også slå dem sammen til én rad – se [Helligdager fra flere steder](../card-settings/#helligdager-fra-flere-steder).
