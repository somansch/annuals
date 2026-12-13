---
title: "Blueprint na pripomienky"
description: "Pripomienky vopred, bez písania YAML."
---

[Blueprint](https://github.com/somansch/annuals/blob/main/blueprints/automation/annuals/annual_reminders.yaml) automatizácie pripravený na použitie pokrýva bežný prípad „pripomeň mi to vopred“ bez toho, aby ste sami písali YAML:

[![Otvoriť vašu inštanciu Home Assistant a zobraziť dialóg importu blueprintu s predvyplneným konkrétnym blueprintom.](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fraw.githubusercontent.com%2Fsomansch%2Fannuals%2Fmain%2Fblueprints%2Fautomation%2Fannuals%2Fannual_reminders.yaml)

- **Vyberte** buď ručne zostavený zoznam udalostí, alebo všetky udalosti jedného či viacerých typov (napr. všetky narodeniny a výročia svadby) - netreba vypisovať entity po jednej ani aktualizovať automatizáciu, keď pridáte novú udalosť.
- **Filtrujte** podľa VIP a/alebo Dôležité (Important), každé samostatne nastavené na „musí byť“ (Must be) alebo „NESMIE byť“ (Must NOT be) - a keď sú aktívne obe, zvoľte, či musia platiť spolu (AND), alebo stačí jedno z nich (OR).
- **Viacdňové udalosti (Multi-day events)**: pri jednorazovej udalosti s dátumom ukončenia (dovolenka, konferencia) odpočítavajte do dňa, keď sa začína, do dňa, keď sa končí, alebo do oboch - vždy s rovnakými prahmi „dní vopred“. Pripomienka konca má vlastnú položku v úlohách, takže odškrtnutie „zbaliť kufre“ nepohltí pripomienku o návrate domov.
- **Filtrujte sviatky (Holiday filters)** podľa **kategórie** (Štátny (Public), Školské prázdniny (School), Bankový (Bank), …) a podľa toho, ktorá **časť viacdňových prázdnin** smie pripomínať - začiatok, koniec alebo jednotlivé dni. Čohokoľvek, na čo sa filter nevzťahuje, sa netýka a prejde ním, takže *Štátny + Školské prázdniny (Public + School)* so *Začiatkom prázdnin (Start of the break)* pripomína každý štátny sviatok a školské prázdniny iba v deň, keď sa začínajú, nie všetkých ich štyridsaťpäť dní. Oba sú obyčajné zužujúce filtre a nezasahujú do logiky AND-OR pre VIP/Dôležité.
- **Viac predstihov** naraz, napr. `7,1,0` pre týždeň vopred, deň vopred a samotný deň - každý je jednorazové upozornenie, nie opakované pripomínanie.
- **Oznámenia kamkoľvek**, každý kanál vo vlastnej rozbaľovacej sekcii - ľubovoľne ich kombinujte:
  - **Oznámenie v mobilnej aplikácii (Mobile App Notify)**: push na jedno alebo viac zariadení cez Companion App, každé s tlačidlom „Hotovo“ (Done) - a s fotkou osoby, ak ju udalosť má (pozri **Osoba** v časti [Pridanie udalosti](../events/)).
  - **Oznámenia (Notifications)**: zobrazia sa vo vlastnom zvončeku oznámení Home Assistant a/alebo udržiavajú aktuálny pomocník stavu na paneli (`input_text`) pre kartu Markdown/Entita.
  - **Hlasové oznámenie (Text-to-Speech Announcement)**: prečíta pripomienku na jednom alebo viacerých prehrávačoch médií cez ľubovoľný TTS engine - viac pripomienok v ten istý deň sa ohlási jedna po druhej, nikdy sa neprekrývajú.
  - **Vlastné akcie (Custom Actions)**: čokoľvek iné cez bežný editor akcií - e-mail/SMTP, WhatsApp/Telegram/Signal/ntfy, čokoľvek.
- **Prispôsobiteľný text**: názov a správa oznámenia sú šablóny, ktoré môžete upraviť, s premennými pre meno udalosti, typ, poradové číslo, zostávajúce dni a ďalšie - typ udalosti a fráza odpočtu (`{{ ev_type }}`, `{{ reminder_message }}`) prichádzajú už preložené do nastaveného jazyka Home Assistant.
- **Voliteľné sledovanie v zozname úloh (To-do Tracking)**: z každej splatnej pripomienky sa stane položka v zozname úloh podľa vášho výberu, ktorej textom je vykreslený názov oznámenia - termín (dátum/čas) a popis sa nastavia automaticky z vlastného dátumu udalosti a zo správy oznámenia, takže netreba nič ďalšie vypĺňať. Jej dokončenie (zo zoznamu, tlačidlom „Hotovo“ v mobilnom oznámení alebo priamo z [karty panela](../card-settings/#úlohy)) pripomienku definitívne vybaví: po odškrtnutí túto udalosť preskočí aj každý kanál uvedený vyššie a nevytvorí ju znova ani neskorší predstih, ani ručné spustenie.

Úplné podrobnosti ku každej možnosti nájdete vo vlastných popisoch polí blueprintu (viditeľné pri vytváraní automatizácie z neho).
