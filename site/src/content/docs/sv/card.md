---
title: "Kortet"
description: "Lägga till kortet, dess språk, dess storlek och Home Assistants eget kalenderkort."
---

Annuals har med sig ett eget Lovelace-kort (`custom:annuals-card`). Det finns inget separat frontendpaket att installera: det levereras med integrationen och registrerar sig självt automatiskt.

Lägg till det på en dashboard på vanligt sätt – sök efter ”Annuals Card” i kortväljaren – eller lägg till det via fliken **Efter entitet**. Väljer du en av Annuals händelsesensorer, en av Annuals egna kalendrar eller vilken annan kalender som helst där, erbjuds kortet bland förslagen, redan konfigurerat för det du valde.

Allt därefter ställs in i den visuella redigeraren, utan YAML: vilka händelsetyper som ska visas, tidsfönstret, filtren VIP och Important, utseendet på varje element i en rad, hur rader för tidigare händelser, idag och snart ser ut, och en valfri bakgrundsbild eller bakgrundsfärg. Om du har importerat både det faktiska *och* det flyttade datumet för en helgdag slår **Föredra flyttat datum** (Inställningar → Händelser) ihop paret till en enda post – tillägget ”(observed)” tas bort och dubbletten döljs.

Kortets egna gränssnittstexter (inte integrationens entiteter och konfigurationsflöde, som följer serverns språkinställning) följer **din personliga profils språk** – **Språk** på din profilsida (klicka på ditt namn längst ned i sidofältet) – och finns på samma 18 språk som resten av integrationen.

För att ersätta det per kort sätter du **Språk** (Inställningar → Allmänt) till en av de 18 språkkoderna: kortet läses då likadant för alla som ser det, oavsett vems profil som tittar – praktiskt för en väggmonterad surfplatta, en gemensam dashboard i hushållet eller helt enkelt ett kort som du vill ha på ett visst språk. Det omfattar kortets egna texter och dess datum- och tidsformat tillsammans, så de två hamnar aldrig på olika språk. Lämnat på **Automatiskt** ser varje betraktare sitt eget språk, precis som förut. Kortets *redigerare* stannar alltid på din egen profils språk, så att låsa ett kort till ett språk du inte läser gör aldrig att du fastnar i ett formulär du inte hittar ut ur. Saknas ett språk? Länken **”Saknas ditt språk?”** direkt under öppnar ett ifyllt önskemål om det.

**Text utan händelser** (Inställningar → Allmänt) är vad kortet skriver i stället för listan när det inte har något att visa. Lämnas fältet tomt gäller den inbyggda frasen, översatt till det språk kortet läses på – på samma sätt som ett tomt **Kortets titel** behåller standardtiteln. Textens eget utseende finns i Layout → **Design**, i ett block direkt under Kortets titel: en färg, en storlek och de fyra stilreglagen, som för alla andra element. Båda layouterna faller tillbaka på samma rad, så blocket finns alltid med i listan i stället för att följa radkolumnerna.

En integration, sex sätt att läsa samma händelser – listvyn, Timeline, ett kompakt enradskort, Minimal-raden, uppgifterna som kortet följer och en lista i agendastil:

![Sex läsarter av samma händelser sida vid sida: listan med sitt sökfält, Timeline, ett kompakt enradskort, Minimal-raden, uppgifterna som kortet följer och en agenda vars kalendernavigering står ovanför ett datumblock per dag](../../../assets/docs/annuals-card-summary.png)

## Kortets storlek

Storleken på ett kort i en **sektionsvy** kan ändras: öppna dess redigerare, välj fliken **Layout**, och ett skjutreglage ställer in bredden i tolftedelar av sektionen medan det andra ställer in höjden i rader om 56px. Kortet tar exakt det utrymme det får. Höjden följer innehållet tills du låser ett antal rader – **Automatisk höjd** – eftersom det är vad det här kortet är: en lista så lång som händelserna i den. Låst kortare än sina händelser rullar listan inom den höjd det har.

Golvet är **en rad**, och **sex av tolv kolumner** i listlayouten: under ungefär 240px börjar raderna svämma över sin egen bredd, och namn bryts tills kortet är dubbelt så högt. **Timeline** begär fyra, eftersom den är en enda vågrät axel som håller ihop mycket smalare.

![Ett högt listkort som är hopfällt efter fem händelser med en pil under dem, ett Timeline-kort och ett kort som är en rad högt och visar en enda händelse](../../../assets/docs/annuals-card-flexible-sizing.png)

**Fäll ihop resten** (Layout → **Listvy**) visar bara de första händelserna och lägger resten bakom en pil, och **Synliga händelser** anger hur många som står före den – tre om du inte anger något annat. Resten byggs inte alls förrän du trycker på pilen, så en lång lista bakom vikningen kostar ingenting. Pilen sitter under listan i stället för i den och stannar på plats medan listan rullar under den. Att trycka på den är en vy, inte en inställning: det skrivs aldrig till dashboarden, så att fälla ut ett kort på din telefon fäller inte ut det för alla andra. Endast i listlayouten – [Timeline](../card-timeline/) har redan sina egna **Detaljer** under axeln.

**Minimalt (en rad, smala kanter)** sitter direkt under *Kompakt* på samma flik och erbjuds medan Kompakt är på. Det minskar kortets egna kanter från 16px till 6px och radens eget avstånd från 6px till 2px, och det är det som gör att en enda rad får plats på ett kort som är en rutnätsrad högt – de vanliga kanterna tar ensamma mer än hälften av den, och en rad med en ikon behöver 42px av de 56. Raden centreras i den höjd som blir över i stället för att hänga i överkanten. Båda minskningarna är till för ett kort som visar **en enda händelse**: med fler skärs resten av eller måste rullas fram, precis som förut.

## Home Assistants eget kalenderkort

Lägg till ett **Kalender**-kort som pekar på en eller flera av entiteterna `calendar.annuals_<type>` för en vanlig kalendervy:

![Kalendrarna per typ](../../../assets/docs/calendars.png)

**Annuals egna entiteter `calendar.annuals_*` fungerar precis som vilken annan kalender som helst i Home Assistant** – lägg in dem i det inbyggda kalenderkortet eller i något annat anpassat kort som stöder kalenderentiteter. **Eller vänd på det:** använd Annuals eget dashboardkort och ta in dina *befintliga* kalendrar (Google, CalDAV, lokal kalender, ...) bredvid Annuals händelser på samma kort – se [Externa kalendrar](../card-settings/#externa-kalendrar).
