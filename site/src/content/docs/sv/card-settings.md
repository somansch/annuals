---
title: "Vad kortet visar"
description: "Datumformat, nedräkning, helgdagar från flera platser, uppgifter och externa kalendrar."
---

## Datumformat

**Datumformat** (Inställningar → Allmänt) avgör hur [kolumnen Datum](../card-list/#radkolumner) skriver en händelses datum. Åtta alternativ, vart och ett listat i listrutan som ett verkligt datum i stället för ett namn, så att du väljer genom att se på resultatet:

| Alternativ | en-US | de |
|---|---|---|
| Kort (standard) | Aug 11 | 11. Aug. |
| Kort, med år vid behov | Aug 11 / Aug 11, 2027 | 11. Aug. / 11. Aug. 2027 |
| Kort med veckodag | Wed, Aug 11 | Mi., 11. Aug. |
| Numeriskt | 8/11 | 11.8. |
| Numeriskt med år | 8/11/2027 | 11.8.2027 |
| Långt | August 11, 2027 | 11. August 2027 |
| Bara veckodag | Wednesday | Mittwoch |
| Fullständigt | Wed, Aug 11, 2027 | Mi., 11. Aug. 2027 |

Ordningen på dag och månad, skiljetecken och månadernas stavning kommer från webbläsarens egna språkdata, så vart och ett av de 18 språken får sina egna konventioner utan att du konfigurerar något. Det andra alternativet lägger till året bara för datum utanför det innevarande året – praktiskt på ett kort med händelser som återkommer varje år, där året är brus ända fram till den enda post där det inte är det (en [engångshändelse](../one-time/#på-home-assistants-egna-kort) två år bort, eller en händelse som just har passerat nyår).

Samma inställning styr platshållaren `{date}` i [kolumner med Egen text](../card-list/#radkolumner) och **Visa datum** i [layouten Timeline](../card-timeline/), så att ett kort läses enhetligt. Det fullständiga datumet som visas när du trycker på en nedräkning är medvetet undantaget: dess uppgift är att skriva ut dagen entydigt, vad kolumnerna än är inställda på.

**Skriv ”Idag”** (direkt under) styr om kolumnen Datum skriver ”Idag” i stället för datumet på en händelses egen dag. På som standard; stäng av det för ett kort som ska läsas som en ren datumlista.

## Nedräkning i veckor och månader

**Nedräkning** (Inställningar → Allmänt) avgör hur ett avstånd i dagar skrivs. **Veckor, månader och år**, som är standard, behåller dagarna för allt som är närmare än två veckor – *idag*, *imorgon*, *om 9 dagar* – och avrundar därifrån till den enhet som läses naturligt: *om 2 veckor* vid 14 dagar, *om 8 veckor* vid 55, *om 2 månader* vid 60, *om 2 år* vid 730. **Dagar** är *om 47 dagar* och *för 120 dagar sedan* rakt igenom, vilket är vad varje kort sade innan den här inställningen fanns. Formuleringen är webbläsarens egen för kortets språk, så *za 3 tygodnie* räknar veckor så som polskan gör det utan att kortet behöver veta hur. Det gäller överallt där kortet räknar: kolumnen Nedräkning, platshållaren `{when}` och meningen i [Timeline](../card-timeline/).

## Helgdagar från flera platser

När ett kort bär helgdagar från mer än ett land eller en region avgör tre inställningar på fliken Inställningar → Händelser hur det läses.

**Slå ihop helgdagar som flera länder delar** fäller ihop en helgdag som firas på flera platser till en enda rad och listar platserna efter namnet. **Regionformat** skriver en region som `US (California)` i stället för `US (CA)`; landet förblir en kod i båda fallen.

![Helgdagar från fem delstater i USA på ett kort, där gemensamma helgdagar är sammanslagna till en enda rad](../../../assets/docs/annuals-card-holiday-joined-2.png)

Rikstäckande helgdagar visar bara landet (`US`), eftersom det är där de gäller; en sammanslagen rad listar varje plats den kom från (`US (Hawaii) · US (Illinois)`).

**Länder och regioner** begränsar kortet till en del av det du har importerat. Är alla valda finns inget filter, så ett land som importeras senare dyker upp utan att du behöver gå tillbaka till inställningen. Observera att rikstäckande helgdagar inte har någon region, så om du bara väljer `US (California)` visas Kaliforniens egna helgdagar utan de federala – lägg till `US` för att få tillbaka dem.

### När sammanslagningen uteblir

Sammanslagningen matchar på **namnet**, så två platser som kallar samma dag olika saker förblir separata – `Day After Thanksgiving` och `Friday After Thanksgiving` på skärmbilden ovan är samma fredag. Det är det som [Namn och översättningar](../holidays/#helgdagsnamn-på-ditt-språk) är till för: döp om den ena så att den stämmer med den andra, så slår nästa uppritning ihop dem.

Mellan länder är det det normala fallet snarare än undantaget, eftersom biblioteket `holidays` bär varje lands namn på det landets egna språk – och det finns ingen anledning för en spansk eller fransk kalender att också vara översatt till tyska. Importera den 15 augusti från Bayern, Saarland, Spanien, Frankrike och Italien, så får du `Mariä Himmelfahrt`, `Asunción de la Virgen`, `Assomption` och `Ferragosto`: en helgdag, fem poster, fyra olika namn, så bara de två tyska slås ihop.

Ge de tre icke-tyska det tyska namnet en gång, så fälls hela uppsättningen ihop till en enda rad:

![En helgdag som firas på fem platser i fyra länder, sammanslagen till en enda rad](../../../assets/docs/annuals-card-holiday-joined.png)

Samma knep klarar ett land vars språk biblioteket inte täcker alls: vad det än importerades som kan du ge det ett namn på vart och ett av de 18 språken, och kortet använder det som motsvarar dess egen inställning Språk.

## Uppgifter

Inställningar → Händelser → **Uppgifter** pekar kortet mot en eller flera av dina befintliga `todo.*`-listor. Varje händelse som fortfarande har en öppen uppgift på någon av dem får ett litet märke med en nål på sin ikon – en påminnelse om att det finns något kvar att göra, precis där du redan tittar:

![Nålmärken för uppgifter i listlayouten och i layouten Timeline](../../../assets/docs/annuals-card-todo-tasks.png)

Inget behöver kopplas ihop för hand. Kortet räknar själv ut vilken uppgift som hör till vilken händelse:

- **Förfallodatumet först**, alltid. En uppgift utan förfallodatum, eller en som förfaller en annan dag än händelsen, matchas aldrig – oavsett vad dess text säger.
- **Sedan uppgiftens egen text**, som poängsätts mot händelsens **fullständiga namn**, **namn**, **typ** och **ordningsnummer** i den ordningen. ”Köp en present till Anna Miller” slår alltså ett enkelt ”Köp en present” som bara råkar ha samma datum.
- **Oavgjort lämnas därhän.** Om en uppgift passar två händelser den dagen lika bra matchas den mot ingen av dem i stället för att gissas – märket visas bara där kortet faktiskt är säkert.

Det passar naturligt ihop med den valfria uppföljningen av uppgifter i den medföljande [påminnelse-blueprinten](../blueprint/), som redan skriver händelsens datum och namn i varje uppgift – men uppgifter skrivna för hand fungerar precis lika bra, så länge förfallodatumet stämmer.

**Slutför från kortet** (på som standard, samma avsnitt): ett klick på ikonen för en händelse med märke ber om bekräftelse och markerar sedan alla den händelsens öppna uppgifter som klara. Fungerar på radens ikon i listlayouten, och på rubrikens ikon och i den utfällda listan Detaljer i [layouten Timeline](../card-timeline/). Stäng av det för att låta märket vara en ren indikator. Märket på en punkt på tidslinjens axel är i båda fallen bara till för visning, eftersom ett klick på en punkt redan öppnar dess verktygstips.

![Ett klick på ikonen för en händelse med märke slutför dess uppgift från kortet](/annuals/docs/annuals-card-todo-tasks.gif)

**Endast öppna uppgifter** (Layout → Allmänt → **Visa / Dölj**) gör om samma matchning till ett filter: bara händelser som fortfarande har en öppen uppgift visas. Det begränsar de intilliggande reglagen **Endast VIP** / **Endast Important** i stället för att läggas till dem – de två kombineras med varandra som ”någon av dem”, och det här tillämpas sedan ovanpå, så alla tre på betyder ”de VIP- eller Important-händelser som fortfarande har något att göra”. Precis som de andra två begränsar det bara Annuals egna händelser: en inbäddad händelse från en [extern kalender](#externa-kalendrar) kan aldrig ha en uppgift som kortet ser, så den stannar i listan i stället för att filtreras bort av ett test den aldrig kunde klara.

Märkets ikon och färger finns bland de andra märkena under Layout → Markering: ett reglage **Öppna uppgifter** för på/av, MDI-ikonen som ska användas (`mdi:pin` som standard) och separata färger för List/Timeline (temats röda som standard) – exakt samma uppsättning kontroller som VIP och Important har.

## Externa kalendrar

Inställningar → Händelser → **Externa kalendrar** låter dig bädda in en eller flera av dina befintliga `calendar.*`-entiteter i Home Assistant (Google, CalDAV, en lokal kalender, en annan integrations kalender, ...) bredvid Annuals egna händelser, på samma kort. Till skillnad från en Annuals-händelse hamnar en händelse från en extern kalender på sitt eget verkliga datum – inte på en årligen återkommande ”nästa gång” – och inom en dag som den delar med andra händelser sorteras den efter sitt eget klockslag (heldagshändelser först, sedan händelser med klockslag, de tidigaste först); en Annuals-händelse sorteras som om den varade hela dagen, om den inte är en [engångshändelse med klockslag](../one-time/#ett-klockslag).

Välj valfritt antal kalendrar i entitetsväljaren; var och ens händelser inom kortets inställda dagfönster (`days_ahead`/`days_past`/`soon_days`, samma som för allt annat) hämtas in automatiskt – inget importsteg, ingen separat post och ingen inverkan på Annuals egna filter `types`/`categories`/VIP/Important, som helt enkelt inte gäller en kalenderhändelse.

En post som omfattar flera dagar – en semester i en gemensam familjekalender, en konferens, ett skollov – följer **Flerdagshändelser** (Inställningar → Händelser), samma inställning som en [engångshändelse med slutdatum](../one-time/#händelser-som-sträcker-sig-över-flera-dagar): dess första dag, dess sista dag, båda eller en rad per dag. Varje rad säger vilken del den är, *Skidresa (start)* / *(slut)* / *(dag 3)*, på kortets eget språk. En heldagspost läses så som Home Assistant anger den, med slutet på morgonen efter – en post från måndag till fredag är alltså fem dagar, inte sex – och en post med klockslag som går över midnatt räknar de dagar den faktiskt berör, med sin starttid på den första raden och sin sluttid på den sista. Ett vanligt möte, som börjar och slutar samma dag, berörs inte.

För att visa en kalenderhändelses egen tid, plats eller beskrivning:

- **Listlayouten**: lägg till en kolumn **Tid**, **Plats** och/eller **Beskrivning** ([Radkolumner](../card-list/#radkolumner)), eller använd samma tre reglage direkt på själva fältet Typ (gruppen **Endast externa kalendrar** under [Radkolumner](../card-list/#radkolumner)) – i båda fallen är de tomma för en händelse som inte har någon av dem.
- **Layouten Timeline**: slå på **Visa tid** / **Visa plats** / **Visa beskrivning** (Layout → Timeline → Alternativ) – var och en läggs till i samma avslutande parentes som **Visa datum** redan använder, t.ex. ”...är om 3 dagar (15:00–16:00 · Hemma · Veckomöte)”. Alla fyra är oberoende reglage; vilken kombination som helst (eller ingen) kan vara på samtidigt.

En kalenderhändelses ikon kommer från källkalenderns egen ikon. Dess färg på punkt och text följer just den kalenderns egen **Kalenderfärg** – varje inbäddad kalender behåller sin egen färg i stället för att dela en. Dess ”typ”-text – där en rad eller en mening i Timeline annars skulle visa en – är som standard källkalenderns eget namn, t.ex. ”Teammöte - Familj”, på samma sätt som en Annuals-händelse visar ”Anna - Födelsedag” (stäng av det med reglaget **Kalendernamn** när Tid/Plats/Beskrivning redan säger tillräckligt).

Tid, Plats och Beskrivning har var sin egen rad under **Externa kalenderfält** på fliken Design, vare sig fältet sitter i en egen kolumn eller direkt på en Typ-kolumn, så att en lång beskrivning kan göras mindre utan att tiden ovanför krymper. Alla tre har temats sekundära textfärg som standard. Att skilja dem från Annuals-fälten runt omkring räcker oftast för att se skillnad på en inbäddad kalenderpost och en Annuals-händelse på ett ögonblick, utan att lägga till en kolumn som säger det. Gruppen visas bara när en kalender faktiskt är inbäddad.

## Det som är över

**Det som är över försvinner** (Inställningar → Period) tar bort en av dagens händelser från kortet när dess sluttid har passerat. Ett möte från 14 till 15 är borta kl. 15, och ett med en start men inget slut i samma ögonblick som det börjar. Raden försvinner av sig själv: kortet ställer en timer på den minuten i stället för att vänta på att något annat ritar om det, så en dashboard som står öppen hänger med.

Bara händelser med ett klockslag påverkas – möten från en [extern kalender](#externa-kalendrar), och en Annuals-händelse som har fått en **Tid**. En heldagshändelse stannar tills dagen är över, som den alltid har gjort, och det gör också allt på andra dagar. Medan en period visas genom [Kalendernavigering](../card-navigation/#kalendernavigering) visas hela perioden i båda fallen, även de dagar som har passerat.

På från början. När reglaget är av stannar dagens händelser till midnatt.
