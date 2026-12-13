---
title: "Den visuella redigeraren"
description: "Hur redigeraren är upplagd, och varför den bara visar en del av sig själv."
---

![Annuals-kortets visuella redigerare](../../../assets/docs/annuals-card-editor.png)

Redigeraren är uppdelad i två paneler. **Inställningar** innehåller vad kortet visar – **Allmänt** (titel, språk, datumformat), **Händelser** (vilka typer som tas med, helgdagar, uppgifter, externa kalendrar) och **Period** (dagar framåt, dagar bakåt, tröskeln för ”snart”). **Layout** innehåller hur det ser ut – **Allmänt** (lista eller tidslinje, och händelsefiltren), **Listvy** (radkolumnerna, avdelare, åtgärder vid tryck), **Timeline**, **Design** (ett block per element: dess färg, typsnitt och stil), **Markering** (märken och färgerna per status) och **Kortbakgrund**.

Det är många inställningar, och ett formulär som listade alla på en gång skulle vara oanvändbart. Därför visar redigeraren bara det som ditt kort faktiskt kan använda, och inget annat. På flikarna **Design** och **Markering** fälls dessutom varje block ihop till en enda rad: fliken listar vad som kan ställas in, och ett klick på en rad öppnar den – ett elements färg och typsnitt på Design, en händelsetyps eller en inbäddad kalenders färger längre ned på samma flik, ett märkes ikon och färger eller en status egna färger på Markering. När du öppnar en stängs den föregående. Reglagen som sitter på en sådan rad fortsätter att fungera som reglage, så ett märke slås fortfarande på och placeras från raden som namnger det. En kontroll visas när någon av två saker är sann:

- **Datan finns.** Inställningarna för Tid, Plats och Beskrivning väntar tills en [extern kalender](../card-settings/#externa-kalendrar) är inbäddad; filtret och märket för uppgifter väntar på en [att-göra-lista](../card-settings/#uppgifter); helgdagsinställningarna väntar på att helgdagar finns bland de valda händelsetyperna, och varje händelsetyp får ett eget block bara medan den typen är vald.
- **Funktionen är påslagen.** Ett färgfält visas när dess eget reglage är på; Accentstapelns block visas när den kolumnen finns i raden; Datumblockets tre rader visas med kolumnen Datumblock; varje inställning som bara gäller listan försvinner i layouten Timeline, och tvärtom; och hela panelen Timeline fälls ihop till en anmärkning på en rad medan kortet har listlayouten.

Två regler hindrar att det döljer något du fortfarande behöver. **Allt som du faktiskt har konfigurerat förblir synligt**, även efter att dess källa har försvunnit – ta bort en att-göra-lista, så finns de inställningar för uppgifter som du hade gjort kvar, redo för nästa. Och en `{placeholder}` i en [kolumn med Egen text](../card-list/#radkolumner) räknas som att fältet används, så `{name} turns {occurrence}` behåller raderna Namn och Ordningsnummer i Design.

Varje rad har ett **”i”** med en mening om vad den gör, så att inget hänger på att gissa utifrån etiketten.

## Var du hittar vad

| Var i redigeraren | Beskrivs i |
| --- | --- |
| Inställningar → **Allmänt** | Kortets titel, avsnittet **Knappar** för [+ och radens penna och papperskorg](../card-navigation/#lägga-till-redigera-och-ta-bort-från-kortet), sedan **Text och format**: [texten när det inte finns några händelser](../card/), [Datumformat](../card-settings/#datumformat), Språk och Nedräkning |
| Inställningar → **Händelser** | [Helgdagar från flera platser](../card-settings/#helgdagar-från-flera-platser), [Uppgifter](../card-settings/#uppgifter), [Externa kalendrar](../card-settings/#externa-kalendrar) |
| Inställningar → **Period** | [**Det som är över försvinner**](../card-settings/#det-som-är-över), dagar framåt, dagar bakåt och tröskeln för ”snart” – ett reglage och tre enkla talfält; med [Kalendernavigering](../card-navigation/#kalendernavigering) på formar de listan som kortet öppnas med, och en period du har bläddrat till bortser från alla utom tröskeln |
| Layout → **Allmänt** | Valet av kortlayout, och filtren VIP / Important / öppna uppgifter |
| Layout → **Listvy** | [Kalendernavigering](../card-navigation/#kalendernavigering), [Radkolumner](../card-list/#radkolumner), [Dag-, vecko- och månadsavdelare](../card-list/#dag--vecko--och-månadsavdelare), [Vad ett klick eller tryck på en rad gör](../card-list/#vad-ett-klick-eller-tryck-på-en-rad-gör), och vikningen och *Minimalt* under [Kortets storlek](../card/#kortets-storlek) |
| Layout → **Timeline** | [Layouten Timeline](../card-timeline/) |
| Layout → **Design** och **Markering** | [Radfärger](../card-design/#radfärger), [Ikonanimeringar](../card-design/#ikonanimeringar) – och, genom dem, varje elements egen färg och eget typsnitt, plus ett block **Knappar** för [de tre knapparnas storlek, ikon och färg](../card-navigation/#lägga-till-redigera-och-ta-bort-från-kortet) |
| Layout → **Kortbakgrund** | En färg, en bild, dess skalning och dess opacitet, allt bakom ett enda reglage |
