---
title: "Burzové dni"
description: "Dni, keď je burza zatvorená alebo zatvára skôr."
---

Burza nezatvára v štátne sviatky krajiny, má vlastný kalendár. New York Stock Exchange obchoduje na Columbus Day a Veterans Day, ale na Veľký piatok (Good Friday) je zatvorená, a skôr - o 13:00 - zatvára v deň po Thanksgiving a na Štedrý deň (Christmas Eve). Annuals tieto dni importuje ako samostatný typ udalosti **Burza**: nie sú to sviatky, preto majú vlastný kalendár (`calendar.annuals_market`), vlastnú položku vo filtri typov na karte a vlastné znenie.

![Burzové dni na karte: New York zatvorený na Thanksgiving Day a zatvorený od 13:00 nasledujúci deň a na Štedrý deň, Sydney zatvára skôr a Londýn o 12:30 na Štedrý deň a Európska centrálna banka zatvorená cez Vianoce a na Nový rok](../../../assets/docs/annuals-stock-exchange.png)

Vyberte **„Importovať udalosti“ → „Burzy“** a zvoľte jeden z trhov, pre ktoré má knižnica `holidays` kalendár - New York, Nasdaq, Chicago, Toronto, Londýn, Frankfurt, Zürich, Tokio, Hongkong, Sydney a ďalšie, uvedené názvom s kódom trhu (`New York Stock Exchange (XNYS)`). Ak má trh na výber, ďalší krok sa pýta, ktoré druhy dní importovať a v akom jazyku majú byť ich názvy. Ponúkajú sa iba druhy, ktorých dni trh v tomto roku má - Sydney stále uvádza dni bez vyrovnania, ale od roku 2017 žiadny nemala, preto ponúka iba *Zatvorená* a *Skrátené obchodovanie*:

| Druh | Význam |
|---|---|
| Zatvorená | Trh neobchoduje. |
| Skrátené obchodovanie | Trh obchoduje, ale zatvára skôr - kedy, hovoria jeho údaje, napr. `Christmas Eve (markets close at 1:00pm)`. |
| Bez vyrovnania | Trh obchoduje, ale v ten deň sa nič nevyrovnáva (Buenos Aires). |

Trh s jediným druhom dní a jediným jazykom - kalendár TARGET Európskej centrálnej banky - tento krok preskočí. Posledný krok je rovnaký zoznam ako pri sviatkoch: každý deň s najbližším dátumom a začiarkavacím políčkom.

Každý deň je pomenovaný podľa toho, čo znamená pre trh - `New York Stock Exchange closed`, `New York Stock Exchange closes at 1:00 PM`, `Australian Securities Exchange closes early` tam, kde údaje neuvádzajú čas - v jazyku, v ktorom Home Assistant beží v čase importu trhu. Sviatok, na ktorý pripadá, je jeho **Dôvod** a práve ten karta zobrazuje tam, kde inak stojí typ: *Thanksgiving Day*, *Christmas Eve*. Riadok tak povie, čo sa deje, aj keď karta zobrazuje len názov, a deň trhu sa nikdy nečíta ako sviatok vedľa neho. Kód trhu stojí tam, kde má sviatok svoju krajinu (`XNYS`). Senzory sú `sensor.annuals_market_<code>_<reason>` - `name` je stav, `reason` sviatok, `category` je `public`, `half_day` alebo `restricted_settlement` a `country` obsahuje kód trhu - a kalendár uvádza deň ako `New York Stock Exchange closed (Thanksgiving Day)`. **Odstrániť udalosti → Burzy** ich znova odstráni, po jednom trhu alebo všetky naraz.
