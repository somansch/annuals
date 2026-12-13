---
title: "Børsdager"
description: "Dagene en børs er stengt eller stenger tidligere."
---

En børs stenger ikke på landets helligdager, den har sin egen kalender. New York Stock Exchange handler på Columbus Day og Veterans Day, men stenger på langfredag, og den stenger tidligere – klokken 13 – dagen etter Thanksgiving og på julaften. Annuals importerer disse dagene som en egen hendelsestype, **Børs**: De er ikke helligdager, så de får sin egen kalender (`calendar.annuals_market`), sin egen plass i kortets typefilter og sin egen ordlyd.

![Børsdager på kortet: New York stengt på Thanksgiving Day og med stengetid klokken 13:00 dagen etter og på julaften, Sydney som stenger tidligere og London klokken 12:30 på julaften, og Den europeiske sentralbanken stengt i julen og første nyttårsdag](../../../assets/docs/annuals-stock-exchange.png)

Velg **«Importer hendelser» → «Børser»** og velg et av markedene `holidays`-biblioteket har en kalender for – New York, Nasdaq, Chicago, Toronto, London, Frankfurt, Zürich, Tokyo, Hongkong, Sydney og flere, oppført med navn og markedskode (`New York Stock Exchange (XNYS)`). Der markedet gir et valg, spør neste steg hvilke typer dager som skal importeres, og hvilket språk navnene skal ha. Bare typene markedet har dager av i år, tilbys – Sydney fører fortsatt dager uten oppgjør, men har ikke hatt noen siden 2017, så der tilbys bare *Stengt* og *Kortere handel*:

| Type | Betydning |
|---|---|
| Stengt | Markedet handler ikke. |
| Kortere handel | Markedet handler, men stenger tidligere – dataene sier når, f.eks. `Christmas Eve (markets close at 1:00pm)`. |
| Uten oppgjør | Markedet handler, men ingenting gjøres opp den dagen (Buenos Aires). |

Et marked med bare én type dag og ett språk – TARGET-kalenderen til Den europeiske sentralbanken – hopper over det steget. Det siste steget er den samme listen som for helligdager: hver dag med sin neste dato og en avkrysningsboks for hver.

Hver dag får navn etter hva den er for markedet – `New York Stock Exchange closed`, `New York Stock Exchange closes at 1:00 PM`, `Australian Securities Exchange closes early` der dataene ikke oppgir noe klokkeslett – på språket Home Assistant kjører på når markedet importeres. Helligdagen den faller på, er **anledningen**, og det er den kortet viser der en type ellers står: *Thanksgiving Day*, *Christmas Eve*. Dermed sier en rad hva som skjer, selv når kortet ikke viser annet enn navnet, og markedets dag kan aldri leses som helligdagen ved siden av. Markedets kode står der en helligdag har landet sitt (`XNYS`). Sensorene er `sensor.annuals_market_<code>_<reason>` – `name` er statusen, `reason` helligdagen, `category` er `public`, `half_day` eller `restricted_settlement`, og `country` har markedskoden – og kalenderen viser en dag som `New York Stock Exchange closed (Thanksgiving Day)`. **Fjern hendelser → Børser** fjerner dem igjen, ett marked om gangen eller alle på én gang.
