---
title: "Nastavení Annuals"
description: "Milníky, seznamy úkolů, import, export a odstranění na jednom místě."
---

Hrstka nástrojů společných pro všechny události – prahy milníků, párování se seznamy úkolů, hromadný import/export, překlady názvů svátků a hromadné odstranění – je na jednom místě, oddělená od jednotlivých událostí: **položka hubu „Nastavení Annuals“**, vytvořená při [prvním nastavení](../setup/). Najdete ji v **Nastavení → Zařízení a služby → Annuals**; klikněte na **Nastavit**:

![Nabídka hubu Nastavení Annuals](../../../assets/docs/annuals-settings-summary.png)

## Nastavení Annual (automatické milníky)

Kromě ručního příznaku **VIP Annual** ([Přidání události](../events/)) umí Annuals událost automaticky označit jako **Important** podle jejího nadcházejícího čísla výročí – např. 18., 30. nebo 50. narozeniny nebo 25. výročí svatby. Počítá se to pro každý typ události ze seznamu významných čísel výročí, který lze upravit v **Nastavení Annuals → Nastavit → Nastavení Annual**.

Každý typ události má vlastní seznam čísel výročí oddělených čárkami (např. `18,21,30,40,50,60,65,70,75,80,85,90,95,100` pro narozeniny), předvyplněný rozumnými kulturními výchozími hodnotami – kulatá čísla a tradiční „zvláštní“ narozeniny, u pracovních výročí kroky po 5 letech a podobně. Úpravou pole změníte jeho milníky, úplným vymazáním rozpoznávání „Important“ pro tento typ vypnete. Jmeniny a události typu Vlastní žádnou kulturní zvyklost nemají, proto jsou ve výchozím stavu prázdné (nikdy automaticky „Important“), dokud si nenastavíte vlastní seznam.

`vip` i `important` jsou dostupné jako atributy senzoru (viz [Vytvořené entity](../entities/)) a oba vstupují do filtrů a odznaků [vlastní karty ovládacího panelu](../card/) – VIP je ruční, trvalý příznak jedné události; Important je automatický a platí jen v tom roce, kdy je milníku dosaženo.

Tentýž formulář končí polem **Seznamy úkolů**, kterým se vybírají seznamy `todo.*`, jejichž dosud otevřené položky mají událost označit. Každý senzor události pak nese atribut `todo` (viz [Vytvořené entity](../entities/)) – `true`, dokud je k němu přiřazena alespoň jedna otevřená položka, jinak `false` – takže šablona, automatizace nebo jakákoli jiná karta může reagovat na „u této události ještě zbývá něco udělat“, aniž by šla přes kartu Annuals. Položka se přiřazuje stejně, jako ji přiřazuje [karta ovládacího panelu](../card-settings/#úkoly): nejprve podle termínu, pak podle toho, zda její vlastní text událost jmenuje (celé jméno, jméno, typ, číslo výročí), přičemž položka, která se stejně dobře hodí ke dvěma událostem, zůstane nepřiřazená. Atribut se aktualizuje, kdykoli se některý z vybraných seznamů změní, a znovu po půlnoci, když se příští datum každé události posune; ponechte pole prázdné, chcete-li ho vypnout, a `todo` je prostě všude `false`.

Toto pole je záměrně oddělené od vlastní volby **Úkoly** na kartě: toto je na straně serveru a sdílí ho vše, co senzor čte, zatímco volba karty platí pro jednotlivou kartu a předává jí i samotné položky, které potřebuje, aby mohla nabídnout jejich odškrtnutí. Obvykle se nastavují na stejné seznamy, ale jedno nevyžaduje druhé.

## Import událostí

![Výběr zdroje pro import událostí](../../../assets/docs/annuals-settings-import.png)

Vyberte zdroj, ze kterého chcete importovat – hodí se k přenesení celého seznamu kontaktů, kalendáře nebo svátků země najednou místo přidávání událostí jedné po druhé:

- **[CSV](../import-csv/)** – obyčejný tabulkový soubor, jeden řádek na událost.
- **[Kalendář ICS](../import-calendar/#kalendář-ics)** – exportovaný kalendář „Narozeniny“.
- **[vCard](../import-calendar/#soubor-vcard-vcf)** – exportovaná vizitka kontaktu, buď narozeniny, nebo všechna ostatní data kontaktu (výročí, ...).
- **[Svátky](../holidays/)** – svátky celé země (a případně kraje/provincie).
- **[Burzy](../stock-exchange/)** – dny, kdy je burza zavřená, a dny, kdy zavírá dříve.

## Exportovat události do CSV

Vytvoří CSV se všemi událostmi, které jste přidali nebo importovali ze souboru CSV, ICS nebo vCard, připravené k opětovnému importu beze změny nebo k uchování jako záloha – viz [Export událostí](../export/).

## Odstranit události

Odstraní jen události, které konkrétní zdroj skutečně vytvořil – **Importované z ICS**, **Importované z vCard**, **Svátky** nebo **Burzy** – aniž by se dotklo událostí přidaných ručně, událostí importovaných z CSV nebo událostí z jakéhokoli jiného zdroje. Vlastní volbu odstranění vysvětluje v souvislostech stránka každého importu. Svátky lze odstranit po dávkách podle země/regionu, několik najednou, nebo všechny naráz.

## Smazat všechna data Annuals

Trvale odstraní všechny položky událostí, sdílené kalendáře i samotný hub – celou integraci a vše, co vytvořila. Než se cokoli smaže, je nutné potvrdit obrazovku s varováním; nelze to vrátit zpět.
