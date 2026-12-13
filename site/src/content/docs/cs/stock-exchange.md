---
title: "Burzovní dny"
description: "Dny, kdy je burza zavřená nebo zavírá dříve."
---

Burza nezavírá o svátcích své země, má vlastní kalendář. New York Stock Exchange obchoduje na Columbus Day i Veterans Day, ale na Velký pátek má zavřeno, a den po Thanksgiving a na Štědrý den zavírá dříve – ve 13:00. Annuals importuje tyto dny jako samostatný typ události, **Burza**: nejsou to svátky, takže mají vlastní kalendář (`calendar.annuals_market`), vlastní položku ve filtru typů na kartě a vlastní znění.

![Burzovní dny na kartě: New York zavřený na Thanksgiving Day a den poté a na Štědrý den zavřený od 13:00, Sydney zavírající dříve a Londýn na Štědrý den zavřený od 12:30, a Evropská centrální banka zavřená přes Vánoce a na Nový rok](../../../assets/docs/annuals-stock-exchange.png)

Vyberte **„Import událostí“ → „Burzy“** a zvolte jeden z trhů, pro které má knihovna `holidays` kalendář – New York, Nasdaq, Chicago, Toronto, Londýn, Frankfurt, Curych, Tokio, Hongkong, Sydney a další, uvedené názvem s kódem trhu (`New York Stock Exchange (XNYS)`). Kde je u trhu z čeho vybírat, zeptá se další krok, které druhy dnů importovat a v jakém jazyce mají být jejich názvy. Nabízejí se jen druhy, od kterých má trh letos nějaké dny – Sydney sice stále vede dny bez vypořádání, ale od roku 2017 žádný neměla, takže nabízí jen *Zavřeno* a *Zkrácené obchodování*:

| Druh | Význam |
|---|---|
| Zavřeno | Trh neobchoduje. |
| Zkrácené obchodování | Trh obchoduje, ale zavírá dříve – jeho data říkají kdy, např. `Christmas Eve (markets close at 1:00pm)`. |
| Bez vypořádání | Trh obchoduje, ale ten den se nic nevypořádává (Buenos Aires). |

Trh s jediným druhem dnů a jediným jazykem – kalendář TARGET Evropské centrální banky – tento krok přeskočí. Poslední krok je stejný seznam jako u svátků: každý den s příštím datem a zaškrtávacím políčkem.

Každý den je pojmenován podle toho, čím je pro trh – `New York Stock Exchange closed`, `New York Stock Exchange closes at 1:00 PM`, `Australian Securities Exchange closes early`, kde data neuvádějí čas – v jazyce, ve kterém Home Assistant běží v okamžiku importu trhu. Svátek, na který připadá, je jeho **důvod** a ten karta ukazuje tam, kde jinak stojí typ: *Thanksgiving Day*, *Christmas Eve*. Řádek tak říká, co se děje, i když karta ukazuje pouze název, a den trhu se nikdy nečte jako svátek vedle něj. Kód trhu stojí tam, kde má svátek svou zemi (`XNYS`). Senzory jsou `sensor.annuals_market_<code>_<reason>` – `name` je stav, `reason` svátek, `category` je `public`, `half_day` nebo `restricted_settlement` a `country` obsahuje kód trhu – a kalendář uvádí den jako `New York Stock Exchange closed (Thanksgiving Day)`. **Odstranit události → Burzy** je zase odebere, po jednom trhu nebo všechny najednou.
