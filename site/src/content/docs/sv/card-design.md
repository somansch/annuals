---
title: "Färger och animeringar"
description: "Färger per element, händelsetyp och status, och ikonanimeringar."
---

## Radfärger

Från början säger en rads färg hur nära dess händelse är: vanliga rader tar färgen **Accent**, dagens rader **Idag** och de närmaste dagarna **Snart**. Allt nedan är en kedja där varje steg ersätter det föregående, så du kan gå så långt du vill och stanna där:

1. **Kortets egna standardvärden** – det som ett orört kort ritas med.
2. **Design** – färgen på varje element i en rad (Layout → Design): blocket Ikon, Accentstapel, namnet, typen, nedräkningen och så vidare. Inställd här gäller den varje rad.
3. **Händelsetyper** – slå på **Formge rader efter händelsetyp** (Layout → Design), så ersätter varje typ Design för sina egna rader.
4. **Händelsestatus** – blocken **Tidigare händelser**, **Idag** och **Snart** (Layout → Markering) ersätter båda, för raderna i det läget.

**Formge rader efter händelsetyp** ger varje händelsetyp – och varje [inbäddad kalender](../card-settings/#externa-kalendrar), som hör till sin kalender och inte till en gemensam typ – ett eget block, hopfällt till raden som namnger det. I listlayouten bär varje block fyra inställningar, var och en bakom sitt eget reglage – **Ikon**, **Accentstapel** och **Hela raden**, som inleder blocket, var och en med ett **i** som säger vad den färgar och var och en med sin egen färgrad direkt under – så blocket förblir så kort som det du faktiskt använder:

| Inställning | Färgar |
| --- | --- |
| **Färg på hela raden** | radens text, dess ikon och dess accentstapel tillsammans |
| **Accentstapelns färg** | bara kolumnen [Accentstapel](../card-list/#radkolumner) – finns med medan den kolumnen används |
| **Ikonens färg** | bara radens inledande ikon |
| **Ikonanimering** | den typens ikoner – Pulsera, Studsa, Skaka, Snurra eller Blinka |

Layouten Timeline har ingen rad att tona och ingen stapel att färga, så dess block bär **Färg på postens text** (rubrikmeningen och händelsens rad i listan Detaljer), **Ikonens färg** (punkten, och tecknen i rubriken och listan Detaljer) och samma **Ikonanimering**.

Varje färgfält är tomt som standard, vilket betyder ”den här typens egen färg” – den som tidslinjen ritar sina punkter i – och varje fälts färgruta förhandsvisar den färgen, så en orörd rad visar redan hur den kommer att ritas. Varje inbäddad kalender börjar med den färg som Home Assistant självt sparar för den kalenderentiteten, så två kalendrar går att skilja åt innan något är konfigurerat.

**Händelsestatus** (Layout → Markering) har sista ordet. Tre block – **Tidigare händelser**, **Idag**, **Snart** – vart och ett med en **Bakgrundsfärg** (en ton över hela raden), en **Färg på hela texten**, en **Accentstapelns färg**, en **Ikonens färg** och en **Ikonanimering**. Var och en av de fyra sista har ett enkelt reglage för på/av: när det är av fälls inställningen undan och raden tar det som gällde före den – händelsetypens färg där *Formge rader efter händelsetyp* är på, standardvärdet från Design där det inte är det. Idag och Snart börjar med sina färger ersatta, och det är det som får dem att sticka ut; Tidigare händelser ersätter ingenting, och ingen status börjar med en animering, eftersom varje animering börjar på *Ingen* och ett öppet fält som inte ändrar något bara är en rad i vägen. Timeline får samma block, utom *Bakgrundsfärg* och *Accentstapelns färg* – den har ingetdera.

## Ikonanimeringar

En ikon kan ha en repeterande animering – **Pulsera**, **Studsa**, **Skaka**, **Snurra** eller **Blinka** – och den följer samma kedja som färgerna, så du kan ställa in en för hela kortet och sedan ersätta den där det spelar roll:

1. **Layout → Design → Ikon → Animering** ställer in en animering för varje ikon på kortet.
2. Varje **händelsetyp** kan ersätta den, på sin egen rad *Ikonanimering* under [Formge rader efter händelsetyp](#radfärger) – och det kan varje [inbäddad kalender](../card-settings/#externa-kalendrar) också, under samma rad.
3. Varje **händelsestatus** kan ersätta båda, på sin egen rad *Ikonanimering* under Layout → Markering.

Alla tre gäller i både listlayouten och layouten Timeline. Varje steg börjar på *Ingen*, så inget animeras förrän du ber om det – praktiskt för att få dagens eller kommande händelser att sticka ut på ett ögonblick:

![Pulserande ikonanimering på en kommande helgdag](/annuals/docs/holiday_small_animated.gif)

## Exempel

Allt som kortet ritar kan ställas in i dess redigerare, element för element: färgerna på en rads namn, typ, märke, datum och ikon, deras teckenstorlekar och deras stilar fet/kursiv/understruken/versaler, tonerna för tidigare händelser, idag och snart, kortets egen bakgrund, vilka kolumner en rad består av och i vilken ordning, och samma sak igen för Timeline, agendan och den minimala raden. Ingen YAML, ingen card-mod, ingen CSS – och det som ett kort inte ställer in följer ditt tema i Home Assistant, så ett orört kort passar in av sig självt.

![Fem läsarter helt omformade i redigeraren – en lista, en agenda, en minimal rad, en Timeline och en kompakt rad, var och en med sina egna färger, typsnitt, märken och markeringar – med animerade händelseikoner](/annuals/docs/annuals-card-presets-custom.gif)

Fem läsarter, samma händelser, inget gemensamt utom datan. För att klä en hel dashboard på en gång i stället för kort för kort är var och en av de inställningarna också en [CSS-variabel](../card-css/).
