---
title: "Import kalendáře nebo kontaktů"
description: "Přenesení událostí z kalendáře ICS nebo souboru vCard."
---

## Kalendář ICS

1. **Nahrajte** soubor `.ics`. Čtou se jen celodenní záznamy; časované záznamy (které nevypadají jako narozeniny) se automaticky přeskočí.
2. **Nastavení** – tři, všechna volitelná:
   - **Prohodit jméno/příjmení u všech záznamů** najednou, pro zdrojový kalendář, který uvádí příjmení jako první.
   - **Použít rok nalezený v popisu každého záznamu místo jeho počátečního data.** Mnoho exportovaných kalendářů „Narozeniny“ nastaví každé události pevný zástupný rok a skutečný rok narození schová do popisu jako text, např. „born 1985“. Tato volba tam hledá věrohodný rok a použije ho, kdykoli ho najde; jinak se vrátí k roku počátečního data.
   - **Typ události**, jako který se má importovat – ve výchozím stavu Narozeniny.
3. **Kontrola** – každý záznam, u velkých seznamů kontaktů po stránkách, s navrženým rozdělením na jméno a příjmení (dělí se u poslední mezery, např. „Anna Maria Miller“ → jméno „Anna Maria“, příjmení „Miller“) a samotnými narozeninami, vše předvyplněné a upravitelné, a k tomu zaškrtávací políčko pro vynechání záznamů, které nechcete. Pole **Vrátit se na předchozí stránku** nahoře vede zpět na předchozí stránku, z první stránky na krok Nastavení, aniž by se ztratilo cokoli už zadaného. Popisky polí jsou na této stránce zobrazeny jen v angličtině, bez ohledu na nastavení jazyka.

Pokud se den/měsíc a jméno záznamu kryjí s událostí, kterou už máte (stejného typu), označí se přímo v kroku kontroly jako možný duplikát, se jménem stávající položky – nechte políčko „vytvořit jako nový“ nezaškrtnuté, chcete-li stávající položku aktualizovat místo přidání druhé, nebo ho zaškrtněte, chcete-li mít obě vedle sebe.

Stejně jako u importu CSV se při pozdějším opakování pro stejný kalendář přesně odpovídající položky aktualizují na místě (podle typu + dne/měsíce + jména), místo aby vznikaly duplicity – a cokoli, co krok kontroly nezachytil, lze vždy dodatečně opravit tlačítkem **Nastavit** u dané položky, stejně jako u každé ručně přidané události.

## Soubor vCard (.vcf)

Najděte **položku hubu „Nastavení Annuals“**, klikněte na **Nastavit** a vyberte **„Import událostí“ → „vCard“** – nejprve se otevře volba mezi dvěma větvemi:

- **Import narozenin** – průvodce je stejný jako u importu ICS – nahrání, pak nastavení (prohození jména a příjmení, výběr typu události), pak kontrola po stránkách s upravitelným jménem/datem, rozpoznáváním duplikátů, volbou „vytvořit jako nový, nebo aktualizovat stávající“ a polem **Vrátit se na předchozí stránku**. Čtou se jen kontakty s vyplněnými narozeninami – vše ostatní se přeskočí.
- **Import ostatních dat (výročí, ...)** – přečte každé datum kontaktu *kromě* narozenin: standardní pole „Výročí“ a také každé datum s vlastním popiskem, které vaše aplikace pro kontakty dovoluje ke kontaktu přidat (např. „Výročí“, „Ostatní“ nebo ručně napsaný popisek). Protože to nejsou události jednoho druhu, nevybírá se předem žádný společný typ události – krok nastavení nabízí jen přepínač pro prohození jmen a každý záznam dostane při kontrole vlastní výběr typu události, ve výchozím stavu Výročí svatby pro vše s popiskem „Výročí“ a jinak Vlastní (rozpoznaný popisek se zobrazuje u každého záznamu, takže chybný odhad snadno poznáte a opravíte).

Když kteroukoli větev později spustíte znovu pro stejné kontakty/data, přesně odpovídající položky se aktualizují na místě, stejně jako u importu ICS/CSV.
