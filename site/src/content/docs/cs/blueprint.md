---
title: "Šablona připomínek"
description: "Připomínky předem, bez psaní YAML."
---

Hotová [šablona automatizace (blueprint)](https://github.com/somansch/annuals/blob/main/blueprints/automation/annuals/annual_reminders.yaml) pokrývá běžný případ „připomeň mi to předem“, aniž byste sami psali jakýkoli YAML:

[![Otevřít vaši instanci Home Assistantu a zobrazit dialog importu šablony s předvyplněnou konkrétní šablonou.](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fraw.githubusercontent.com%2Fsomansch%2Fannuals%2Fmain%2Fblueprints%2Fautomation%2Fannuals%2Fannual_reminders.yaml)

- **Vyberte** buď ručně sestavený seznam událostí, nebo všechny události jednoho či více typů (např. všechny narozeniny a výročí svatby) – není třeba vypisovat entity jednu po druhé ani automatizaci upravovat, když přidáte novou událost.
- **Filtrujte** podle VIP a/nebo Important, každé nastavitelné zvlášť na „musí být“ (Must be) nebo „NESMÍ být“ (Must NOT be) – a jsou-li aktivní obě, zvolte, zda musí platit společně (AND), nebo stačí kterékoli z nich (OR).
- **Vícedenní události (Multi-day events)**: u jednorázové události s datem konce (dovolená, konference) odpočítávejte ke dni, kdy začíná, ke dni, kdy končí, nebo k oběma – vždy se stejnými prahy „dní předem“. Připomínka konce dostane vlastní úkol, takže odškrtnutí „sbalit kufry“ nepohltí připomínku o návratu domů.
- **Filtrujte svátky** podle **kategorie** (Státní, Školní prázdniny, Bankovní, …) a podle toho, která **část vícedenních prázdnin** smí připomínat – začátek, konec nebo jednotlivé dny. Cokoli, na co se filtr nevztahuje, jím projde, takže *Státní (Public) + Školní prázdniny (School)* se *začátkem prázdnin (Start of the break)* připomene každý státní svátek a školní prázdniny jen v den, kdy začínají, ne ve všech pětačtyřiceti dnech. Obojí jsou prosté zužující filtry a do logiky AND-OR pro VIP/Important nezasahují.
- **Více předstihů** najednou, např. `7,1,0` pro týden předem, den předem a samotný den – každý je jednorázové upozornění, ne opakované připomínání.
- **Oznámení kamkoli**, každé ve vlastní rozbalovací sekci – libovolně kombinujte:
  - **Oznámení v mobilní aplikaci (Mobile App Notify)**: push na jedno nebo více zařízení přes Companion App, vždy s tlačítkem „Hotovo“ (Done) ke klepnutí – a s fotkou osoby, pokud ji událost má (viz **Osoba** v části [Přidání události](../events/)).
  - **Oznámení (Notifications)**: zobrazí se ve vlastním zvonku oznámení Home Assistantu a/nebo průběžně aktualizuje stavového pomocníka pro ovládací panel (`input_text`) pro kartu Markdown/Entita.
  - **Hlasové oznámení (Text-to-Speech Announcement)**: přečte připomínku na jednom nebo více přehrávačích médií přes libovolný modul TTS – několik připomínek ve stejný den se ohlásí jedna po druhé, nikdy se nepřekrývají.
  - **Vlastní akce (Custom Actions)**: cokoli dalšího přes běžný editor akcí – e-mail/SMTP, WhatsApp/Telegram/Signal/ntfy, cokoli.
- **Přizpůsobitelný text**: název a text oznámení jsou šablony, které můžete upravit, s proměnnými pro název události, typ, číslo výročí, počet zbývajících dní a další – typ události a znění odpočtu (`{{ ev_type }}`, `{{ reminder_message }}`) přicházejí už přeložené do jazyka nastaveného v Home Assistantu.
- **Volitelné sledování v seznamu úkolů**: každá připomínka, na kterou přijde řada, se stane položkou v seznamu úkolů podle vašeho výběru a jejím textem je vykreslený název oznámení – termín a popis se nastaví automaticky z vlastního data události a textu oznámení, takže není třeba nic dalšího vyplňovat. Dokončením (v seznamu, tlačítkem „Hotovo“ v mobilním oznámení nebo přímo z [karty ovládacího panelu](../card-settings/#úkoly)) je připomínka vyřízena nadobro: po odškrtnutí přeskočí tuto událost i všechny kanály výše a pozdější předstih ani ruční spuštění ji znovu nevytvoří.

Úplné podrobnosti ke každé volbě najdete v popisech polí samotné šablony (viditelných při vytváření automatizace z ní).
