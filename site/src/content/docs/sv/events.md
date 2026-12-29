---
title: "Lägga till en händelse"
description: "De olika sorternas händelser, deras fält och datum som följer en regel eller ett intervall."
---

**Inställningar → Enheter och tjänster**, klicka på integrationens ruta **”Annuals”** för att öppna listan över befintliga poster och sedan på **Lägg till post** – en gång per händelse. (Du går bara igenom **Lägg till integration** en enda gång, under [konfigurationen](../setup/); varje händelse därefter läggs till inifrån rutan ”Annuals”.)

Den första sidan frågar **vilken sorts händelse det är**, eftersom svaret avgör vad formuläret efter den behöver fråga om:

| | Sort | Omfattar |
|---|---|---|
| 🎂 | **Ett årligt datum för någon** | Födelsedag, Årsdag, Namnsdag, Bröllopsdag, Dödsdag, Husdjursfödelsedag, Arbetsjubileum |
| ⏳ | **En engångshändelse** | Engångshändelse – ett enda datum, som tas bort automatiskt när det har passerat om du inte behåller det |
| 🗓️ | **En anpassad händelse** | Anpassad – ditt eget årliga datum, på en bestämd dag eller enligt en [regel](#datum-som-är-en-regel-inte-en-dag) |

Varje sort får sedan ett formulär med bara sina egna fält, i stället för ett enda formulär med alla fält och etiketter som förklarar vilka typer de inte gäller för. När du redigerar en händelse senare hoppas den här sidan över: händelsen har redan valt sin sort, så **Konfigurera** öppnar dess formulär direkt.

![Den första sidan när en händelse läggs till, med valen ett årligt datum för någon, en engångshändelse eller en anpassad händelse](../../../assets/docs/annuals-add-event.png)

| Fält | Beskrivning |
|---|---|
| **Namn** | Vems händelse det är (t.ex. ”Anna”). Blir postens titel och entitetens namn (tillsammans med efternamnet, om det är angivet). |
| **Efternamn** | Valfritt, erbjuds inte för helgdagar. Låter dig hålla för- och efternamn åtskilda – t.ex. för att använda bara förnamnet på ett kompakt kort och hela namnet någon annanstans. Finns som sensorattributen `last_name` och `full_name` (för- och efternamn, eller bara förnamnet om inget efternamn är angivet) och som platshållarna `{last_name}`/`{full_name}` och egna kolumntyper på det [egna dashboardkortet](../card/). |
| **Person** | Valfritt, bara för de sju årliga typerna. En person i Home Assistant vars bild står för händelsen: sensorn bär den som sin `entity_picture`, [dashboardkortet](../card/) ritar den i stället för ikonen, och [påminnelse-blueprinten](../blueprint/) bifogar den till push-aviseringen. Ett nytt foto på personen är ett nytt foto här. |
| **Händelsetyp** | De typer som sorten omfattar – var och en får en passande ikon och en egen samlad kalender. Engångshändelse och Anpassad omfattar vardera en enda typ, så deras listruta anger vilken det är i stället för att erbjuda ett val. Av samma skäl går det inte att ändra en händelse från en sort till en annan; ta bort den och lägg till den på nytt. |
| **Dag** / **Månad** | Det återkommande datumet. Medvetet separata fält i stället för en datumväljare – i en väljare skulle du få klicka dig bakåt månad för månad för att nå ett födelseår som 1970. En händelse av typen **Anpassad** kan få en regel i stället för en dag – *den första söndagen i september* – se [Datum som är en regel, inte en dag](#datum-som-är-en-regel-inte-en-dag) nedan. |
| **År** | Skriv in det direkt (några tangenttryck i stället för en väljare). Valfritt för en årlig eller anpassad händelse – lämna det tomt om det är okänt, så döljs attributet `occurrence_number`, eftersom det inte kan beräknas utan ett startår. Obligatoriskt för en **engångshändelse**, som är ett exakt datum och inte har något okänt år att lämna tomt. |
| **Slutdatum** | **Bara engångshändelser**, valfritt – se [Händelser som sträcker sig över flera dagar](../one-time/#händelser-som-sträcker-sig-över-flera-dagar). |
| **Tid** / **Sluttid** | **Bara engångshändelser**, valfritt – se [Ett klockslag](../one-time/#ett-klockslag). |
| **Behåll efter datumet** / **Dagar att behålla** | **Bara engångshändelser**, valfritt – se [Behålla en händelse efter dess datum](../one-time/#behålla-en-händelse-efter-dess-datum). |
| **Placering i månaden** / **Veckodag** | **Bara anpassade händelser**, valfritt, båda tillsammans – se [Datum som är en regel, inte en dag](#datum-som-är-en-regel-inte-en-dag). |
| **Upprepas var** / **…månad eller år** | **Bara anpassade händelser**, valfritt, båda tillsammans – se [Datum som upprepas med några månaders eller års mellanrum](#datum-som-upprepas-med-några-månaders-eller-års-mellanrum). |
| **Åsidosätt ikon** | Valfritt. Home Assistants egen ikonväljare. Lämna det tomt för att använda typens standardikon. |
| **VIP Annual** | Valfritt, av som standard. Märker just den här händelsen som VIP – oberoende av typ och ordningsnummer, t.ex. en nära familjemedlems födelsedag som du alltid vill se tydligt. Enbart en visningsflagga: det [egna dashboardkortet](../card/) kan filtrera på bara VIP och visa ett eget märke. |
| **Avliden** | Valfritt, av som standard, för födelsedagar, namnsdagar, husdjurens födelsedagar och bröllopsdagar: personen har avlidit. Dagen behålls och markeras – sensorn bär `deceased: true`, dess påminnelse lyder *Skulle ha varit idag*, och kortet säger vad dagen skulle ha varit. Se [Dagar för personer som har avlidit](../special-days/#dagar-för-personer-som-har-avlidit). |

| Typ | Standardikon |
|---|---|
| Födelsedag | `mdi:cake-variant` |
| Årsdag | `mdi:calendar-star` |
| Namnsdag | `mdi:calendar-account` |
| Bröllopsdag | `mdi:ring` |
| Dödsdag | `mdi:candle` |
| Husdjursfödelsedag | `mdi:paw` |
| Arbetsjubileum | `mdi:briefcase` |
| Anpassad | `mdi:calendar-heart` |
| Engångshändelse | `mdi:timer-sand` |

**Engångshändelse** skiljer sig från alla andra typer: den återkommer aldrig, så året är obligatoriskt (inte valfritt), och den har varken ordningsnummer eller milstolpe i Annual-inställningar. När datumet har passerat tas den bort automatiskt vid nästa midnatt – du behöver inte städa själv. Den är avsedd för ett enda datum som du vill räkna ned till, t.ex. en bokad familjesemester, och som det inte finns någon anledning att ha kvar när det är över. Där det finns en – ett datum att räkna dagarna sedan – slår du på [Behåll efter datumet](../one-time/#behålla-en-händelse-efter-dess-datum).

Två typer till, **Helgdag** och **Börs**, erbjuds inte i det här formuläret – en helgdag har ingen egen dag/månad/år (en allmän helgdags datum skiljer sig mellan länder och år), så den skapas bara genom [import av helgdagar](../holidays/), och en börsdag genom [sin egen import](../stock-exchange/).

För att redigera eller ta bort en händelse efteråt letar du upp dess post under **Inställningar → Enheter och tjänster → Annuals** och använder **Konfigurera** (redigera) eller menyn ”⋮” (ta bort).

För att lägga till många händelser på en gång i stället för en i taget, se [Annuals-inställningar](../settings/).

## Datum som är en regel, inte en dag

Vissa datum är inget datum. Mors dag är den andra söndagen i maj, så den är den 10 maj det ena året och den 9 maj nästa; fars dag i Australien är den första söndagen i september. Sådana dagar är högtidsdagar snarare än allmänna helgdagar, så databasen bakom [importen av helgdagar](../holidays/) innehåller dem för det mesta inte – och en fast dag och månad skulle vara rätt ett år och fel alla andra.

Därför kan en händelse av typen **Anpassad** få en regel i stället för en dag. Dess formulär har två fält till för det: **Placering i månaden** (*Första*, *Andra*, *Tredje*, *Fjärde* eller *Sista*) och **Veckodag**. Tillsammans med **Månad** ovanför dem är det hela regeln. Lämna båda tomma – så som formuläret öppnas – och händelsen behåller den vanliga dag och månad du angav, precis som förut.

De två fälten finns på den anpassade händelsens formulär och inte på något annat, och det är vinsten med att välja sort först. Alla andra typer är en viss persons eget datum: en födelsedag infaller den dag den hände, inte den andra söndagen i något.

| Högtidsdag | Regel |
|---|---|
| Mors dag (USA och de flesta länder) | Andra söndagen i maj |
| Fars dag (USA, Storbritannien, Kanada) | Tredje söndagen i juni |
| Fars dag (Australien, Nya Zeeland) | Första söndagen i september |
| Friendship Day (USA) | Första söndagen i augusti |
| Sweetest Day (USA) | Tredje lördagen i oktober |

Några anmärkningar om gränsfallen:

- **De två fälten hör ihop.** Anges det ena men inte det andra avvisas det i stället för att tillämpas till hälften, så en händelse hamnar aldrig på ett datum som ingen har valt.
- **Fältet Dag läses inte medan en regel är angiven** – det lämnas precis som du skrev det, så om du tömmer regeln är händelsen tillbaka på det datumet.
- **Det finns ingen *Femte*.** Två månader av tre har ingen femte söndag, så det vore ett val som i tysthet inte ger någonting de flesta år. ***Sista*** är vad den som letar efter det menar, och det är en regel i sin egen rätt: *sista måndagen i maj* är den fjärde måndagen vissa år och den femte andra.
- **Alla hjärtans dag är ingen kandidat**, även om den ser ut som en – den är den 14 februari varje år. Lägg till den som en händelse av typen Anpassad med en dag och en månad, som förut.
- **Två slags datum kan en sådan regel inte uttrycka**: ett datum som räknas från ett annat (Black Friday är dagen efter Thanksgiving; valdagen i USA är tisdagen efter den första måndagen i november), och allt som är knutet till påsken, som flyttar sig efter en egen uträkning. Båda behöver fortfarande ett fast datum varje år, eller en egen kalender.
- **Helgdagar som *finns* i helgdagsdatabasen påverkas inte.** Thanksgiving, Memorial Day och de övriga räknas redan ut år för år på egen hand – importera dem som vanligt, så gäller inget här för dem.

Sensorn anger var regeln hamnade i `next_date`, som för varje händelse, och bär själva regeln som attributen `weekday` (måndag = 0) och `nth` (`-1` för den sista). En händelse utan regel har inget av dem och är oförändrad i alla avseenden.

## Datum som upprepas med några månaders eller års mellanrum

Allt som är värt en nedräkning kommer inte tillbaka en gång om året. Tandläkaren vill ha dig var sjätte månad, bilbesiktningen är vartannat år, ett pass vart tionde – och en händelse formad som en födelsedag, som upprepas på sin dag varje år, kan inte uttrycka det. Därför kan en händelse av typen **Anpassad** få ett intervall i stället: **Upprepas var** med ett tal, och **…månad eller år** bredvid. Tillsammans med dag, månad och år ovanför dem är det hela regeln – *från den 10 mars 2026, var 6:e månad* – och händelsen hamnar på den 10 september 2026, den 10 mars 2027 och så vidare, med dagen i månaden behållen och flyttad tillbaka till den sista dagen i en månad som inte har någon 31:a.

Vad som följer av det:

- **Året behövs.** Ett intervall räknas från det sparade datumet, och ett datum utan år har inget att räkna från – formuläret säger det i stället för att gissa.
- **Ordningsnumret räknar steg**, inte år: det sparade datumet är 0, ett intervall senare är 1. Märket på kortet och `occurrence_number` på sensorn läses båda på det sättet, och [milstolparna](../settings/#annual-inställningar-automatiska-milstolpar) för Anpassad gäller för det som för vilket annat nummer som helst.
- **Inte tillsammans med en regel.** *Var 6:e månad* och *den första söndagen i månaden* är två olika former av upprepning; formuläret avvisar båda på en gång.
- **Kalendern listar varje steg i intervallet** – en halvårshändelse två gånger på ett år, en femårshändelse oftast inte alls – och [kalendernavigeringen](../card-navigation/#kalendernavigering) på [dashboardkortet](../card/) gör detsamma när du bläddrar genom månader.
- **CSV-filen bär det** som två kolumner, `interval` och `interval_unit` – se [Importera händelser från en CSV-fil](../import-csv/).

Sensorn anger `interval` och `interval_unit` som attribut, och de saknas på varje händelse utan intervall. Lämnas båda fälten tomma stannar händelsen på sin dag en gång om året, precis som förut.
