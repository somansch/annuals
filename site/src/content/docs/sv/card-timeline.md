---
title: "Timeline"
description: "Händelserna som en vågrät axel."
---

**Kortlayout** (Layout → Allmänt) växlar hela kortet från den klassiska radlistan till en **Timeline**: en kompakt vågrät axel med en punkt per synlig händelse (med storlek och läge efter hur nära idag den ligger), en rubrikmening för den dag som ligger närmast framåt eller senast bakåt, och ett reglage ”Detaljer” som fäller ut hela den kronologiska listan. Praktiskt för en smal kolumn i en sektionsvy där en hel radlista inte får plats.

![Layouten Timeline, hopfälld](../../../assets/docs/annuals-card-timeline-example-1.png)

Ett tryck på **Detaljer** fäller ut samma axel till hela den kronologiska listan, från den äldsta till den längst fram:

![Layouten Timeline med utfälld lista Detaljer](../../../assets/docs/annuals-card-timeline-example-2.png)

- **Rubrik** (Layout → Timeline): som standard visar rubriken en mening per händelse som delar den allra nästa (eller senaste) dagen, utan tak och utan att något hämtas in från senare dagar. **Max antal händelser per dag** sätter ett tak för hur många rubrikrader en enda dag med flera händelser bidrar med – allt utöver taket för den dagen får ändå sin egen punkt på axeln, bara utan rubrikrad. **Visa alltid N kommande** visar alltid minst så många rubrikrader totalt och hämtar vid behov in fler dagar bortom den allra nästa (var och en fortfarande under taket ovan). Båda är valfria; lämna någon av dem tom för det ursprungliga beteendet med en enda dag utan tak.
- **Alternativ** (Layout → Timeline): **Visa fullständigt namn** visar varje händelses fullständiga namn (för- och efternamn) i stället för bara förnamnet, överallt där layouten använder ett namn – rubriken, en punkts verktygstips och den utfällbara listan. **Visa helgdagssuffix** lägger till det importerade landet (+ delregionen) efter en helgdags namn, t.ex. ”Pioneer Day (US-UT)”. **Visa datum** lägger till det korta kalenderdatumet inom parentes allra sist, t.ex. ”...är om 3 dagar (6 aug.)” – det utelämnas på händelsens egen dag, eftersom meningen där redan slutar med ”...är idag”. **Visa plats** / **Visa tid** / **Visa beskrivning** lägger var och en till en [inbäddad extern kalenderhändelses](../card-settings/#externa-kalendrar) egen plats, tid eller beskrivning i samma avslutande parentes – se där för detaljer; **Visa tid** visar också en [engångshändelses egen tid](../one-time/#ett-klockslag). **Datum vid klick på nedräkning** (av som standard) gör bara nedräkningen i slutet av meningen tryckbar och byter ”...är om 2 dagar” mot ”...är mån 3 aug. 2026” och tillbaka – i rubriken, i en punkts verktygstips och i den utfällda listan, var och en med sitt eget läge. Till skillnad från **Visa datum** fungerar det här också på händelsens egen dag, eftersom ”vilken dag är ’idag’?” är precis vad du skulle trycka för att få veta.
- **”Mer”-knapp** (Layout → Timeline): knappen i sidfoten bredvid ”Detaljer” kör en egen inställbar åtgärd – oftast åtgärden Navigera som pekar på en dashboard med den fullständiga listlayouten – och är helt dold så länge den står på ”Ingenting”.
- Fliken **Design** (Layout → Design) listar den här layoutens egna element, och bara medan Timeline är den aktiva kortlayouten. **Rubrik**, **Verktygstips**, **Lista (Detaljer)** och **Knappen Detaljer / Mer** får var sin färg och sitt typsnitt. **Axellinje** och **Avgränsarlinje** får var sin tjocklek, en stil (heldragen, streckad eller prickad) och en färg – den andra för den lodräta linjen som markerar gränsen mellan tidigare och kommande händelser, och som bara ritas när tidigare händelser är synliga. Under dem styr [Formge rader efter händelsetyp](../card-design/#radfärger) färgen på varje typs punkt och ikon på axeln, i rubriken och i listan, och ersätter den inbyggda standardpaletten.

Märkena för VIP, Important och [uppgifter](../card-settings/#uppgifter) har var sin egen märkesfärg för Timeline (Layout → Markering), oberoende av listlayoutens, eftersom de två layouterna ritar dem olika: här ersätter en VIP-stjärna själva punkten, medan ett utropstecken för Important sitter direkt till vänster om den och en nål för uppgifter direkt till höger – mot ett märke i hörnet av radens ikon i listan. Bara den aktiva layoutens färgfält visas, eftersom vart och ett färgar exakt en layout.

Allt ovan – punktfärger per händelsetyp, typsnitt och färger för rubrik/verktygstips/lista, ikoner – går att formge precis lika fritt som den klassiska listlayouten:

![Layouten Timeline med egna typsnitt, färger och färger per händelsetyp](/annuals/docs/annuals-card-timeline-example-3.gif)
