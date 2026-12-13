---
title: "Giorni di borsa"
description: "I giorni in cui una borsa è chiusa o chiude prima."
---

Una borsa non chiude nelle festività di un paese, ha un calendario proprio. La New York Stock Exchange contratta nel Columbus Day e nel Veterans Day ma chiude il Venerdì santo, e chiude prima - alle 13 - il giorno dopo Thanksgiving e la vigilia di Natale. Annuals importa questi giorni come un tipo di evento a sé, **Borsa**: non sono festività, quindi hanno un calendario proprio (`calendar.annuals_market`), una voce propria nel filtro dei tipi della scheda e una formulazione propria.

![Giorni di borsa sulla scheda: New York chiusa nel Thanksgiving Day e chiusa dalle 13:00 il giorno dopo e la vigilia di Natale, Sydney che chiude prima e Londra alle 12:30 la vigilia di Natale, e la Banca centrale europea chiusa a Natale e a Capodanno](../../../assets/docs/annuals-stock-exchange.png)

Scegli **«Importa eventi» → «Borse»** e seleziona uno dei mercati per cui la libreria `holidays` ha un calendario - New York, Nasdaq, Chicago, Toronto, Londra, Francoforte, Zurigo, Tokyo, Hong Kong, Sydney e altri, elencati per nome con il loro codice di mercato (`New York Stock Exchange (XNYS)`). Dove il mercato offre una scelta, il passaggio successivo chiede quali tipi di giorni importare e la lingua dei loro nomi. Sono offerti solo i tipi di cui il mercato ha giorni quest'anno - Sydney elenca ancora i giorni senza regolamento, ma non ne ha più avuti dal 2017, quindi offre solo *Chiusa* e *Seduta ridotta*:

| Tipo | Significato |
|---|---|
| Chiusa | Il mercato non contratta. |
| Seduta ridotta | Il mercato contratta, ma chiude prima - i suoi dati dicono quando, ad es. `Christmas Eve (markets close at 1:00pm)`. |
| Senza regolamento | Il mercato contratta, ma quel giorno non viene regolato nulla (Buenos Aires). |

Un mercato con un solo tipo di giorno e una sola lingua - il calendario TARGET della Banca centrale europea - salta questo passaggio. L'ultimo passaggio è lo stesso elenco delle festività: ogni giorno con la sua prossima data e una casella di selezione.

Ogni giorno prende il nome da ciò che è per il mercato - `New York Stock Exchange closed`, `New York Stock Exchange closes at 1:00 PM`, `Australian Securities Exchange closes early` dove i dati non indicano un orario - nella lingua in cui gira Home Assistant quando il mercato viene importato. La festività in cui cade è il suo **motivo**, ed è ciò che la scheda mostra al posto del tipo: *Thanksgiving Day*, *Christmas Eve*. Così una riga dice cosa succede anche quando la scheda mostra solo il nome, e il giorno del mercato non si legge mai come la festività accanto. Il codice del mercato sta dove una festività ha il suo paese (`XNYS`). I sensori sono `sensor.annuals_market_<code>_<reason>` - `name` è lo stato, `reason` la festività, `category` è `public`, `half_day` o `restricted_settlement`, e `country` contiene il codice del mercato - e il calendario elenca un giorno come `New York Stock Exchange closed (Thanksgiving Day)`. **Rimuovi eventi → Borse** li toglie di nuovo, un mercato alla volta o tutti insieme.
