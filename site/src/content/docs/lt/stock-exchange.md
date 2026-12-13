---
title: "Biržų dienos"
description: "Dienos, kai birža uždaryta arba užsidaro anksčiau."
---

Birža neužsidaro per šalies valstybines šventes – ji turi savo kalendorių. Niujorko vertybinių popierių biržoje (New York Stock Exchange) prekiaujama per Columbus Day ir Veterans Day, bet ji uždaryta per Good Friday, o dieną po Thanksgiving ir per Christmas Eve ji užsidaro anksčiau – 13 val. Annuals importuoja šias dienas kaip atskirą įvykių tipą **Birža**: tai nėra šventės, todėl jos turi savo kalendorių (`calendar.annuals_market`), savo įrašą kortelės tipų filtre ir savo formuluotę.

![Biržų dienos kortelėje: Niujorkas uždarytas per Thanksgiving Day ir užsidaro 13:00 kitą dieną bei per Christmas Eve, Sidnėjus užsidaro anksčiau, Londonas – 12:30 per Christmas Eve, o Europos Centrinis Bankas uždarytas per Kalėdas ir New Year's Day](../../../assets/docs/annuals-stock-exchange.png)

Pasirinkite **„Importuoti įvykius“ → „Biržos“** ir vieną iš rinkų, kurioms biblioteka `holidays` turi kalendorių – Niujorkas, Nasdaq, Čikaga, Torontas, Londonas, Frankfurtas, Ciurichas, Tokijas, Honkongas, Sidnėjus ir kitos, išvardytos pagal pavadinimą su rinkos kodu (`New York Stock Exchange (XNYS)`). Jei rinka leidžia rinktis, kitame žingsnyje klausiama, kokių rūšių dienas importuoti ir kokia kalba jas pavadinti. Siūlomos tik tos rūšys, kurių dienų rinka šiais metais turi – Sidnėjaus sąraše dar yra dienos be atsiskaitymo, bet nuo 2017 m. nė vienos tokios nebuvo, todėl siūloma tik *Uždaryta* ir *Ankstesnis uždarymas*:

| Rūšis | Reikšmė |
|---|---|
| Uždaryta | Biržoje neprekiaujama. |
| Ankstesnis uždarymas | Biržoje prekiaujama, bet ji užsidaro anksčiau – laikas nurodytas jos duomenyse, pvz., `Christmas Eve (markets close at 1:00pm)`. |
| Nėra atsiskaitymo | Biržoje prekiaujama, bet tą dieną neatsiskaitoma (Buenos Airės). |

Rinka, turinti tik vienos rūšies dienas ir vieną kalbą – Europos Centrinio Banko TARGET kalendorius – šį žingsnį praleidžia. Paskutinis žingsnis yra toks pat sąrašas kaip ir švenčių: kiekviena diena su savo kita data ir žymimuoju langeliu.

Kiekviena diena pavadinama pagal tai, ką ji reiškia rinkai – `New York Stock Exchange closed`, `New York Stock Exchange closes at 1:00 PM`, `Australian Securities Exchange closes early`, kai duomenyse laikas nenurodytas – ta kalba, kuria veikia Home Assistant, kai rinka importuojama. Šventė, į kurią ji patenka, yra jos **priežastis**, ir būtent ją kortelė rodo ten, kur paprastai rašomas tipas: *Thanksgiving Day*, *Christmas Eve*. Todėl eilutė pasako, kas vyksta, net jei kortelė rodo tik pavadinimą, o biržos diena niekada neatrodo kaip šalia esanti šventė. Ten, kur šventė turi šalį, rašomas rinkos kodas (`XNYS`). Jutikliai yra `sensor.annuals_market_<code>_<reason>` – `name` yra būsena, `reason` – šventė, `category` yra `public`, `half_day` arba `restricted_settlement`, o `country` laiko rinkos kodą – ir kalendorius dieną rodo kaip `New York Stock Exchange closed (Thanksgiving Day)`. **Pašalinti įvykius → Biržos** jas vėl pašalina, po vieną rinką arba visas iš karto.
