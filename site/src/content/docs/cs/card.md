---
title: "Karta"
description: "Přidání karty, její jazyk, její velikost a vestavěná karta Kalendář v Home Assistantu."
---

Annuals obsahuje vlastní kartu Lovelace (`custom:annuals-card`). Není třeba instalovat žádný samostatný balíček pro frontend: dodává se s integrací a zaregistruje se automaticky.

Přidejte ji na ovládací panel obvyklým způsobem – ve výběru karet vyhledejte „Annuals Card“ – nebo ji přidejte **podle entity**. Když tam vyberete senzor události Annuals, některý z vlastních kalendářů Annuals nebo jakýkoli jiný kalendář, karta se nabídne mezi návrhy, už nastavená pro to, co jste vybrali.

Vše další se nastavuje ve vizuálním editoru, bez YAML: které typy událostí zobrazovat, časové okno, filtry VIP a Important, vzhled každého prvku v řádku, jak vypadají minulé, dnešní a brzké řádky, a volitelný obrázek nebo barva pozadí. Pokud jste u svátku importovali skutečné *i* náhradní datum, **Upřednostnit náhradní datum** (Nastavení → Události) složí dvojici do jedné položky – vypustí příponu „(observed)“ a duplikát skryje.

Vlastní texty karty (ne entity a konfigurační formuláře integrace, které se řídí nastavením jazyka serveru) se řídí **jazykem vašeho osobního profilu** – položkou **Jazyk** na stránce vašeho profilu (klikněte na své jméno dole v postranním panelu) – a jsou dostupné ve stejných 18 jazycích jako zbytek integrace.

Chcete-li to u jednotlivé karty změnit, nastavte **Jazyk** (Nastavení → Obecné) na jeden z těchto 18 kódů jazyků: karta se pak čte stejně pro každého, kdo ji vidí, bez ohledu na to, čí profil se dívá – hodí se to pro tablet na zdi, sdílený ovládací panel domácnosti nebo prostě kartu, kterou chcete v konkrétním jazyce. Zahrnuje vlastní texty karty i formátování data a času, takže se obojí nikdy neocitne v různých jazycích. Při volbě **Automaticky** vidí každý dál svůj vlastní jazyk, přesně jako dřív. *Editor* karty zůstává vždy v jazyce vašeho vlastního profilu, takže zafixování karty na jazyk, kterému nerozumíte, vás nikdy neuvězní ve formuláři, ze kterého byste nenašli cestu zpět. Chybí nějaký jazyk? Odkaz **„Chybí váš jazyk?“** hned pod tím otevře předvyplněný požadavek na jeho doplnění.

**Text bez událostí** (Nastavení → Obecné) je to, co karta napíše místo seznamu, když nemá co zobrazit. Prázdné pole ponechá vestavěnou větu, přeloženou do jazyka, ve kterém se karta čte – stejně jako prázdný **Název karty** ponechá výchozí název. Jeho vlastní vzhled je v Rozvržení → **Vzhled**, v bloku přímo pod Názvem karty: barva, velikost a čtyři přepínače stylu, jako u každého jiného prvku. K témuž řádku se uchylují obě rozvržení, proto je blok uveden vždy a neřídí se sloupci řádku.

Jedna integrace, šest způsobů, jak číst tytéž události – zobrazení seznamu, Timeline, kompaktní jednořádková karta, minimální řádek, úkoly, které karta sleduje, a seznam ve stylu diáře:

![Šest podob týchž událostí vedle sebe: seznam s vyhledávacím polem, Timeline, kompaktní jednořádková karta, minimální řádek, úkoly, které karta sleduje, a diář, jehož lišta navigace v kalendáři stojí nad jedním blokem data pro každý den](../../../assets/docs/annuals-card-summary.png)

## Velikost karty

Kartě v zobrazení **sekce** lze měnit velikost: otevřete její editor, vyberte záložku **Rozložení** a jeden posuvník nastaví šířku ve dvanáctinách sekce, druhý výšku v řádcích po 56px. Karta zabere přesně to, co dostane. Výška se řídí obsahem, dokud počet řádků nezafixujete – **automatická výška** – protože taková tato karta je: seznam dlouhý podle událostí v něm. Je-li zafixována na méně, než kolik události potřebují, seznam se posouvá uvnitř výšky, kterou má.

Spodní mez je **jeden řádek** a v rozvržení Seznam **šest z dvanácti sloupců**: pod asi 240px začnou řádky přetékat vlastní šířku a jména se zalamují, až je karta dvakrát vyšší. **Timeline** si žádá čtyři, protože je to jediná vodorovná osa, která drží pohromadě i mnohem užší.

![Vysoká karta se seznamem sbaleným po pěti událostech se šipkou pod nimi, karta Timeline a karta vysoká jeden řádek, která ukazuje jedinou událost](../../../assets/docs/annuals-card-flexible-sizing.png)

**Sbalit zbytek** (Rozvržení → **Zobrazení seznamu**) ukáže jen několik prvních událostí a zbytek schová za šipku; **Viditelné události** říkají, kolik jich stojí před ní – tři, pokud neurčíte jinak. Zbytek se vůbec nesestavuje, dokud na šipku neklepnete, takže dlouhý seznam za sbalením nic nestojí. Šipka je pod seznamem, ne v něm, a zůstává na místě, když se seznam pod ní posouvá. Klepnutí na ni je pohled, ne nastavení: nikdy se nezapisuje do ovládacího panelu, takže rozbalení karty na vašem telefonu ji nerozbalí všem ostatním. Jen v rozvržení Seznam – [Timeline](../card-timeline/) už má pod osou vlastní **Podrobnosti**.

**Minimální (jeden řádek, úzké okraje)** je na téže záložce přímo pod volbou *Kompaktní* a nabízí se, když je Kompaktní zapnuté. Zmenší vlastní okraje karty ze 16px na 6px a vlastní mezery řádku ze 6px na 2px, díky čemuž se jediný řádek vejde do karty vysoké jeden řádek mřížky – už jen obvyklé okraje z ní zaberou víc než polovinu a řádek s ikonou potřebuje 42px z 56. Řádek je ve zbývající výšce vystředěn, místo aby visel od horního okraje. Obojí zmenšení je pro kartu ukazující **jednu událost**: při více se zbytek ořízne nebo je nutné ho posouvat, přesně jako dřív.

## Vestavěná karta Kalendář

Přidejte **kartu Kalendář** nasměrovanou na jednu nebo více entit `calendar.annuals_<type>` a získáte vestavěné zobrazení kalendáře:

![Kalendáře jednotlivých typů](../../../assets/docs/calendars.png)

**Vlastní entity `calendar.annuals_*` integrace Annuals fungují přesně jako jakýkoli jiný kalendář Home Assistantu** – vložte je do vestavěné karty Kalendář nebo do kterékoli jiné vlastní karty, která podporuje entity kalendáře. **Nebo to obraťte:** použijte vlastní kartu Annuals a přidejte do ní vedle událostí Annuals své *stávající* kalendáře (Google, CalDAV, Místní kalendář, ...) – viz [Externí kalendáře](../card-settings/#externí-kalendáře).
