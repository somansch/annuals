---
title: "Børsdage"
description: "De dage, en børs er lukket eller lukker tidligere."
---

En børs lukker ikke på et lands helligdage, den har sin egen kalender. New York Stock Exchange handler på Columbus Day og Veterans Day, men holder lukket langfredag, og den lukker tidligere – kl. 13 – dagen efter Thanksgiving og juleaftensdag. Annuals importerer de dage som en begivenhedstype for sig, **Børs**: de er ikke helligdage, så de får deres egen kalender (`calendar.annuals_market`), deres egen post i kortets typefilter og deres egne formuleringer.

![Børsdage på kortet: New York lukket på Thanksgiving Day og lukket fra 13:00 dagen efter og juleaftensdag, Sydney lukker tidligere og London kl. 12:30 juleaftensdag, og Den Europæiske Centralbank lukket i julen og nytårsdag](../../../assets/docs/annuals-stock-exchange.png)

Vælg **"Importer begivenheder" → "Børser"**, og vælg et af de markeder, som biblioteket `holidays` har en kalender for – New York, Nasdaq, Chicago, Toronto, London, Frankfurt, Zürich, Tokyo, Hongkong, Sydney og flere, opført med navn og markedskode (`New York Stock Exchange (XNYS)`). Hvor markedet giver et valg, spørger næste trin, hvilke slags dage der skal importeres, og hvilket sprog deres navne skal have. Kun de slags, markedet har dage af i år, tilbydes – Sydney har stadig dage uden afvikling på listen, men har ikke haft nogen siden 2017, så dér tilbydes kun *Lukket* og *Kortere handel*:

| Slags | Betydning |
|---|---|
| Lukket | Markedet handler ikke. |
| Kortere handel | Markedet handler, men lukker tidligere – dets data siger hvornår, f.eks. `Christmas Eve (markets close at 1:00pm)`. |
| Uden afvikling | Markedet handler, men intet afvikles den dag (Buenos Aires). |

Et marked med kun én slags dage og ét sprog – Den Europæiske Centralbanks TARGET-kalender – springer det trin over. Det sidste trin er den samme liste som for helligdage: hver dag med sin næste dato og et afkrydsningsfelt for hver.

Hver dag er navngivet efter, hvad den er for markedet – `New York Stock Exchange closed`, `New York Stock Exchange closes at 1:00 PM`, `Australian Securities Exchange closes early`, hvor dets data ikke angiver noget klokkeslæt – på det sprog, Home Assistant kører på, når markedet importeres. Den helligdag, den falder på, er dens **anledning**, og det er den, kortet viser dér, hvor der ellers står en type: *Thanksgiving Day*, *Christmas Eve*. Så en række siger, hvad der sker, selv når kortet kun viser navnet, og markedets dag ligner aldrig helligdagen ved siden af. Markedets kode står dér, hvor en helligdag har sit land (`XNYS`). Sensorerne er `sensor.annuals_market_<code>_<reason>` – `name` er status, `reason` helligdagen, `category` er `public`, `half_day` eller `restricted_settlement`, og `country` indeholder markedskoden – og kalenderen opfører en dag som `New York Stock Exchange closed (Thanksgiving Day)`. **Fjern begivenheder → Børser** fjerner dem igen, ét marked ad gangen eller alle på én gang.
