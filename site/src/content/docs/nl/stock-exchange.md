---
title: "Beursdagen"
description: "De dagen waarop een beurs gesloten is of eerder sluit."
---

Een beurs sluit niet op de feestdagen van een land, ze heeft haar eigen kalender. De New York Stock Exchange handelt op Columbus Day en Veterans Day, maar is gesloten op Goede Vrijdag, en sluit eerder - om 13:00 uur - op de dag na Thanksgiving en op kerstavond. Annuals importeert die dagen als een eigen evenementtype, **Beurs**: het zijn geen feestdagen, dus ze krijgen een eigen kalender (`calendar.annuals_market`), een eigen vermelding in het typefilter van de kaart en een eigen formulering.

![Beursdagen op de kaart: New York gesloten op Thanksgiving Day en gesloten vanaf 13:00 op de dag erna en op kerstavond, Sydney dat op kerstavond eerder sluit en Londen om 12:30, en de Europese Centrale Bank gesloten met Kerstmis en op nieuwjaarsdag](../../../assets/docs/annuals-stock-exchange.png)

Kies **"Evenementen importeren" → "Beurzen"** en kies een van de beurzen waarvoor de bibliotheek `holidays` een kalender heeft - New York, Nasdaq, Chicago, Toronto, Londen, Frankfurt, Zürich, Tokio, Hongkong, Sydney en meer, vermeld op naam met hun beurscode (`New York Stock Exchange (XNYS)`). Waar de beurs een keuze biedt, vraagt de volgende stap welke soorten dagen je wilt importeren en in welke taal hun namen staan. Alleen de soorten waarvan de beurs dit jaar dagen heeft, worden aangeboden - Sydney kent nog steeds dagen zonder afwikkeling, maar heeft er sinds 2017 geen meer gehad, dus daar staan alleen *Gesloten* en *Verkorte handel*:

| Soort | Betekenis |
|---|---|
| Gesloten | De beurs handelt niet. |
| Verkorte handel | De beurs handelt, maar sluit eerder - de gegevens zeggen wanneer, bijv. `Christmas Eve (markets close at 1:00pm)`. |
| Geen afwikkeling | De beurs handelt, maar er wordt die dag niets afgewikkeld (Buenos Aires). |

Een beurs met maar één soort dag en één taal - de TARGET-kalender van de Europese Centrale Bank - slaat die stap over. De laatste stap is dezelfde lijst als bij feestdagen: elke dag met de eerstvolgende datum en een selectievakje.

Elke dag heet naar wat hij voor de beurs is - `New York Stock Exchange closed`, `New York Stock Exchange closes at 1:00 PM`, `Australian Securities Exchange closes early` waar de gegevens geen tijd noemen - in de taal waarin Home Assistant draait op het moment dat de beurs wordt geïmporteerd. De feestdag waarop hij valt, is de **reden**, en die toont de kaart waar anders een type staat: *Thanksgiving Day*, *Christmas Eve*. Een rij zegt dus wat er gebeurt, zelfs als de kaart alleen de naam toont, en de beursdag leest nooit als de feestdag ernaast. De code van de beurs staat waar een feestdag zijn land heeft (`XNYS`). De sensoren zijn `sensor.annuals_market_<code>_<reason>` - `name` is de status, `reason` de feestdag, `category` is `public`, `half_day` of `restricted_settlement`, en `country` bevat de beurscode - en de kalender toont een dag als `New York Stock Exchange closed (Thanksgiving Day)`. **Evenementen verwijderen → Beurzen** verwijdert ze weer, per beurs of allemaal tegelijk.
