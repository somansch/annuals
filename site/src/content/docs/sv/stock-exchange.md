---
title: "Börsdagar"
description: "Dagarna då en börs är stängd eller stänger tidigare."
---

En börs stänger inte på ett lands allmänna helgdagar, den har sin egen kalender. New York Stock Exchange handlar på Columbus Day och Veterans Day men är stängd på långfredagen, och den stänger tidigare – kl. 13:00 – dagen efter Thanksgiving och på julafton. Annuals importerar de dagarna som en egen händelsetyp, **Börs**: de är inga helgdagar, så de får en egen kalender (`calendar.annuals_market`), en egen rad i kortets typfilter och en egen formulering.

![Börsdagar på kortet: New York stängd på Thanksgiving Day och stängd från 13:00 dagen efter och på julafton, Sydney som stänger tidigare och London från 12:30 på julafton, och Europeiska centralbanken stängd över julen och på nyårsdagen](../../../assets/docs/annuals-stock-exchange.png)

Välj **”Importera händelser” → ”Börser”** och sedan en av de marknader som biblioteket `holidays` har en kalender för – New York, Nasdaq, Chicago, Toronto, London, Frankfurt, Zürich, Tokyo, Hongkong, Sydney med flera, listade med namn och marknadskod (`New York Stock Exchange (XNYS)`). Där marknaden har något att välja på frågar nästa steg vilka slags dagar som ska importeras och på vilket språk deras namn står. Bara de slag som marknaden har dagar för i år erbjuds – Sydney listar fortfarande dagar utan avveckling men har inte haft några sedan 2017, så där erbjuds bara *Stängd* och *Förkortad handel*:

| Slag | Betydelse |
|---|---|
| Stängd | Marknaden handlar inte. |
| Förkortad handel | Marknaden handlar, men stänger tidigare – dess data anger när, t.ex. `Christmas Eve (markets close at 1:00pm)`. |
| Ingen avveckling | Marknaden handlar, men inget avvecklas den dagen (Buenos Aires). |

En marknad med bara ett slags dag och ett språk – Europeiska centralbankens TARGET-kalender – hoppar över det steget. Det sista steget är samma lista som för helgdagar: varje dag med sitt nästa datum och en kryssruta för var och en.

Varje dag får sitt namn efter vad den är för marknaden – `New York Stock Exchange closed`, `New York Stock Exchange closes at 1:00 PM`, `Australian Securities Exchange closes early` där dess data inte anger någon tid – på det språk Home Assistant körs på när marknaden importeras. Helgdagen den infaller på är dess **anledning**, och det är den kortet visar där en typ annars står: *Thanksgiving Day*, *Christmas Eve*. En rad säger alltså vad som händer även när kortet bara visar namnet, och marknadens dag läses aldrig som helgdagen bredvid. Marknadens kod står där en helgdag har sitt land (`XNYS`). Sensorerna heter `sensor.annuals_market_<code>_<reason>` – `name` är statusen, `reason` helgdagen, `category` är `public`, `half_day` eller `restricted_settlement`, och `country` innehåller marknadskoden – och kalendern listar en dag som `New York Stock Exchange closed (Thanksgiving Day)`. **Ta bort händelser → Börser** tar bort dem igen, en marknad i taget eller alla på en gång.
