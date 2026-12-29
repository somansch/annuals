---
title: "Přidání události"
description: "Druhy událostí, jejich pole a data, která se řídí pravidlem nebo intervalem."
---

Přejděte do **Nastavení → Zařízení a služby**, kliknutím na dlaždici integrace **„Annuals“** otevřete seznam stávajících položek a pak klikněte na **Přidat položku** – jednou pro každou událost. (Přes **Přidat integraci** procházíte jen jednou, při [nastavení integrace](../setup/); každá další událost se přidává z dlaždice „Annuals“.)

První obrazovka se ptá, **o jaký druh události jde**, protože odpověď rozhoduje o tom, na co se musí ptát následující formulář:

| | Druh | Zahrnuje |
|---|---|---|
| 🎂 | **Roční datum pro někoho** | Narozeniny, Výročí, Jmeniny, Výročí svatby, Výročí úmrtí, Narozeniny mazlíčka, Pracovní výročí |
| ⏳ | **Jednorázová událost** | Jednorázová událost – jediné datum, po uplynutí se automaticky smaže, pokud ji neponecháte |
| 🗓️ | **Vlastní událost** | Vlastní – vaše vlastní roční datum, v konkrétní den nebo podle [pravidla](#data-která-jsou-pravidlem-ne-dnem) |

Každý druh pak dostane formulář jen se svými vlastními poli, místo jednoho formuláře se všemi poli a popisky vysvětlujícími, pro které typy neplatí. Při pozdější úpravě události se tato obrazovka přeskočí: událost už svůj druh má, takže **Nastavit** otevře rovnou její formulář.

![První obrazovka při přidávání události, která nabízí roční datum pro někoho, jednorázovou událost nebo vlastní událost](../../../assets/docs/annuals-add-event.png)

| Pole | Popis |
|---|---|
| **Jméno** | Čí událost to je (např. „Anna“). Stane se názvem položky a názvem entity (spolu s příjmením, pokud je zadáno). |
| **Příjmení** | Volitelné, u svátků se nenabízí. Umožňuje držet jméno a příjmení odděleně – např. jen jméno pro kompaktní kartu a celé jméno jinde. Je dostupné jako atributy senzoru `last_name` a `full_name` (jméno + příjmení, nebo jen jméno, pokud příjmení není zadáno) a jako zástupné symboly `{last_name}`/`{full_name}` a vlastní typy sloupců ve [vlastní kartě ovládacího panelu](../card/). |
| **Osoba** | Volitelné, jen u sedmi ročních typů. Osoba v Home Assistantu, jejíž fotka zastupuje tuto událost: senzor ji nese jako svůj `entity_picture`, [karta ovládacího panelu](../card/) ji kreslí místo ikony a [šablona připomínek](../blueprint/) ji připojí k push oznámení. Nová fotka u osoby znamená novou fotku i zde. |
| **Typ události** | Typy, které tento druh zahrnuje – každý dostane odpovídající ikonu a vlastní souhrnný kalendář. Jednorázová událost i Vlastní zahrnují po jediném typu, takže jejich rozbalovací seznam říká, který to je, místo aby dával na výběr. Ze stejného důvodu nelze událost změnit z jednoho druhu na jiný; smažte ji a přidejte znovu. |
| **Den** / **Měsíc** | Opakující se datum. Záměrně samostatná pole místo výběru data – ve výběru byste museli klikat zpět měsíc po měsíci až k roku narození, jako je 1970. Události typu **Vlastní** lze místo dne zadat pravidlo – *první neděle v září* – viz [Data, která jsou pravidlem, ne dnem](#data-která-jsou-pravidlem-ne-dnem) níže. |
| **Rok** | Napište ho přímo (pár úhozů místo výběru). U roční nebo vlastní události volitelný – není-li znám, nechte ho prázdný a atribut `occurrence_number` se skryje, protože bez počátečního roku ho nelze spočítat. Povinný u **jednorázové události**, která je jedním přesným datem a nemá žádný neznámý rok, který by šlo nechat prázdný. |
| **Datum konce** | **Jen jednorázové události**, volitelné – viz [Události, které trvají několik dní](../one-time/#události-které-trvají-několik-dní). |
| **Čas** / **Čas konce** | **Jen jednorázové události**, volitelné – viz [Čas v rámci dne](../one-time/#čas-v-rámci-dne). |
| **Ponechat po datu** / **Dní k ponechání** | **Jen jednorázové události**, volitelné – viz [Ponechání události po jejím datu](../one-time/#ponechání-události-po-jejím-datu). |
| **Pořadí v měsíci** / **Den v týdnu** | **Jen vlastní události**, volitelné, obě pole společně – viz [Data, která jsou pravidlem, ne dnem](#data-která-jsou-pravidlem-ne-dnem). |
| **Interval opakování** / **…v měsících nebo letech** | **Jen vlastní události**, volitelné, obě pole společně – viz [Data, která se opakují po několika měsících nebo letech](#data-která-se-opakují-po-několika-měsících-nebo-letech). |
| **Vlastní ikona** | Volitelné. Vestavěný výběr ikon Home Assistantu. Ponechte prázdné, chcete-li použít výchozí ikonu typu. |
| **VIP Annual** | Volitelné, ve výchozím stavu vypnuto. Označí tuto jednu událost jako VIP – nezávisle na typu a čísle výročí, např. narozeniny blízkého člena rodiny, které mají vždy vyniknout. Čistě příznak pro zobrazení: [vlastní karta ovládacího panelu](../card/) umí filtrovat jen VIP a zobrazit zvláštní odznak. |
| **Zemřel(a)** | Volitelné, ve výchozím stavu vypnuto, pro narozeniny, jmeniny, narozeniny mazlíčka a výročí svatby: osoba zemřela. Den zůstane a je označen – senzor nese `deceased: true`, jeho připomínka zní *Bylo by to dnes* a karta říká, co by to byl za den. Viz [Dny lidí, kteří zemřeli](../special-days/#dny-lidí-kteří-zemřeli). |

| Typ | Výchozí ikona |
|---|---|
| Narozeniny | `mdi:cake-variant` |
| Výročí | `mdi:calendar-star` |
| Jmeniny | `mdi:calendar-account` |
| Výročí svatby | `mdi:ring` |
| Výročí úmrtí | `mdi:candle` |
| Narozeniny mazlíčka | `mdi:paw` |
| Pracovní výročí | `mdi:briefcase` |
| Vlastní | `mdi:calendar-heart` |
| Jednorázová událost | `mdi:timer-sand` |

**Jednorázová událost** se liší od všech ostatních typů: nikdy se neopakuje, takže její Rok je povinný (ne volitelný) a nemá číslo výročí ani milník v Nastavení Annual. Jakmile její datum uplyne, následující půlnoc se automaticky smaže – bez ručního úklidu. Je určena pro jedinou věc s datem, ke které chcete odpočítávat, např. zamluvenou rodinnou dovolenou, a která po skončení nemá důvod zůstávat. Pokud ho má – datum, od kterého se počítají uplynulé dny –, zapněte [Ponechat po datu](../one-time/#ponechání-události-po-jejím-datu).

Dva další typy, **Svátek** a **Burza**, tento formulář nenabízí – svátek nemá jeden vlastní den/měsíc/rok (datum státního svátku se liší podle země a roku), takže vzniká jen přes [Import svátků](../holidays/) a den burzy přes [vlastní import](../stock-exchange/).

Chcete-li událost později upravit nebo odebrat, najděte její položku v **Nastavení → Zařízení a služby → Annuals** a použijte **Nastavit** (úprava) nebo nabídku „⋮“ (smazání).

Chcete-li přidat mnoho událostí najednou místo jedné po druhé, viz [Nastavení Annuals](../settings/).

## Data, která jsou pravidlem, ne dnem

Některá data nejsou datem. Den matek je druhá neděle v květnu, takže jeden rok připadá na 10. května a další na 9.; Den otců v Austrálii je první neděle v září. Takové dny jsou spíše významné dny než svátky, takže databáze, o kterou se opírá [Import svátků](../holidays/), je většinou neobsahuje – a pevný den a měsíc by byl správně v jednom roce a špatně ve všech ostatních.

Události typu **Vlastní** lze proto místo dne zadat pravidlo. Její formulář k tomu má dvě pole navíc: **Pořadí v měsíci** (*První*, *Druhý*, *Třetí*, *Čtvrtý* nebo *Poslední*) a **Den v týdnu**. Spolu s polem **Měsíc** nad nimi je to celé pravidlo. Nechte obě prázdná – tak se formulář otevírá – a událost si ponechá prostý den a měsíc, které jste zadali, přesně jako dřív.

Obě pole jsou na formuláři vlastní události a na žádném jiném, a právě to přináší výběr druhu události na začátku. Každý jiný typ je vlastním datem konkrétního člověka: narozeniny jsou v den, kdy nastaly, ne druhou neděli čehokoli.

| Významný den | Pravidlo |
|---|---|
| Den matek (USA a většina zemí) | Druhá neděle v květnu |
| Den otců (USA, Spojené království, Kanada) | Třetí neděle v červnu |
| Den otců (Austrálie, Nový Zéland) | První neděle v září |
| Den přátelství (USA) | První neděle v srpnu |
| Sweetest Day (USA) | Třetí sobota v říjnu |

Několik poznámek k okrajovým případům:

- **Obě pole patří k sobě.** Vyplnit jedno a druhé ne se odmítne, místo aby se použila polovina, takže událost nikdy neskončí na datu, které nikdo nevybral.
- **Pole Den se nečte, dokud je nastavené pravidlo** – zůstane přesně tak, jak jste ho zadali, takže po vymazání pravidla se událost vrátí na toto datum.
- **Žádný *Pátý* neexistuje.** Dva měsíce ze tří pátou neděli nemají, byla by to tedy volba, která většinu let tiše nic nevytvoří. ***Poslední*** je to, co každý, kdo po ní sahá, myslí, a je to samostatné pravidlo: *poslední pondělí v květnu* je v některých letech čtvrté a v jiných páté pondělí.
- **Valentýn mezi ně nepatří**, i když tak vypadá – je to každý rok 14. února. Přidejte ho jako událost typu Vlastní s dnem a měsícem, jako dřív.
- **Dvě podoby, které takové pravidlo vyjádřit neumí**: datum počítané od jiného data (Black Friday je den po Thanksgiving; den voleb v USA je úterý po prvním pondělí v listopadu) a cokoli vázaného na Velikonoce, které se posouvají podle vlastního výpočtu. Obojí stále potřebuje každý rok pevné datum, nebo vlastní kalendář.
- **Svátků, které v databázi svátků *jsou*, se to netýká.** Thanksgiving, Memorial Day a ostatní se pro každý rok určují samy – importujte je jako obvykle a nic z tohoto pro ně neplatí.

Senzor hlásí, kam pravidlo připadlo, v atributu `next_date`, jako u každé události, a samotné pravidlo nese v atributech `weekday` (pondělí = 0) a `nth` (`-1` pro poslední). Událost bez pravidla nemá ani jeden a v ničem se nemění.

## Data, která se opakují po několika měsících nebo letech

Ne vše, k čemu stojí za to odpočítávat, přichází jednou za rok. Zubař vás chce vidět každých šest měsíců, technická kontrola auta je každé dva roky, pas každých deset – a událost ve stylu narozenin, která se opakuje každý rok ve svůj den, to říct neumí. Události typu **Vlastní** lze proto místo toho zadat interval: **Interval opakování** s číslem a vedle něj **…v měsících nebo letech**. Spolu se dnem, měsícem a rokem nad nimi je to celé pravidlo – *od 10. března 2026, každých 6 měsíců* – a událost připadne na 10. září 2026, 10. března 2027 a tak dále; den v měsíci se zachová a v měsíci, který nemá 31., se posune zpět na jeho poslední den.

Co z toho plyne:

- **Rok je potřeba.** Interval se počítá od uloženého data a datum bez roku nemá od čeho počítat – formulář to řekne, místo aby hádal.
- **Číslo výročí počítá kroky**, ne roky: uložené datum je 0, o interval později je 1. Takto se čte odznak na kartě i `occurrence_number` na senzoru a [milníky](../settings/#nastavení-annual-automatické-milníky) pro typ Vlastní na něj platí jako na každé jiné číslo.
- **Ne spolu s pravidlem.** *Každých 6 měsíců* a *první neděle v měsíci* jsou dvě různé podoby opakování; formulář odmítne obě najednou.
- **Kalendář uvádí každý krok v daném rozsahu** – událost po šesti měsících dvakrát za rok, událost po pěti letech většinou vůbec – a [navigace v kalendáři](../card-navigation/#navigace-v-kalendáři) na [kartě ovládacího panelu](../card/) dělá při listování po měsících totéž.
- **CSV ho nese** jako dva sloupce, `interval` a `interval_unit` – viz [Import událostí ze souboru CSV](../import-csv/).

Senzor hlásí `interval` a `interval_unit` jako atributy; u každé události bez intervalu chybí. Necháte-li obě pole prázdná, událost zůstane ve svůj den jednou za rok, přesně jako dřív.
