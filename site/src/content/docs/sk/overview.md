---
title: "Prehľad"
description: "Čo Annuals robí a na čo je dobrá."
---

![Šesť podôb tých istých udalostí vedľa seba: zoznam s vyhľadávacím poľom, Časová os, kompaktná karta s jedným riadkom, minimálny riadok, úlohy, ktoré karta sleduje, a Agenda, ktorej lišta navigácie v kalendári stojí nad jedným blokom s dátumom na každý deň](../../../assets/docs/annuals-card-summary.png)

Sledovať narodeniny, sviatky, výročia a ďalšie ročné dátumy zvyčajne znamená buď samostatnú aplikáciu, na ktorej kontrolu musíte pamätať, alebo záznam v kalendári, ktorý hovorí len „Annine narodeniny“ a nepovie vám, že tento rok sú tridsiate. Annuals to prináša do Home Assistant, takže sa to môže zobraziť na vašom paneli, napájať vaše existujúce automatizácie s oznámeniami a odpovedať na otázku „koľko dní zostáva do X a koľké v poradí to je“ bez každoročnej ručnej evidencie.

## Na čo je dobrá

- **Už nikdy nezmeškajte narodeniny ani výročie** - dostanete oznámenie ráno v daný deň alebo upozornenie týždeň pred míľnikom, cez vaše existujúce oznámenia (mobilná aplikácia, Alexa, TTS, čokoľvek už máte) alebo cez pribalený [blueprint na pripomienky](blueprint/), ktorý vám to nastaví bez YAML.
- **Na prvý pohľad viete, koľký výskyt to je** - „Anna má 30 rokov“ namiesto obyčajných „Annine narodeniny“, vypočítané automaticky z roku, ktorý ste raz zadali.
- **Sledujte viac než narodeniny** - sviatky, meniny, výročia svadby, spomienky, narodeniny domácich maznáčikov, pracovné výročia alebo čokoľvek vlastné, každé s vlastnou ikonou a súhrnným kalendárom.
- **Importujte štátne sviatky celej krajiny** na pár kliknutí, zatriedené do kategórií (štátne, bankové, školské prázdniny, náboženské, ...) - a vyberte presne tie, ktoré chcete.
- **Vedzte, kedy je burza zatvorená** - importujte dni, keď je New York, Londýn, Frankfurt, Tokio alebo iný trh zatvorený alebo zatvára skôr, ako [burzové dni](stock-exchange/) s vlastným kalendárom: *New York Stock Exchange zatvorená od 13:00* v deň po Dni vďakyvzdania (Thanksgiving).
- **Zvýraznite tie najdôležitejšie** - označte blízku rodinu ako **VIP**, aby vždy vynikla, a okrúhle míľniky (18., 30., 50., ...) nechajte automaticky označiť ako **dôležité**, na pribalenej karte panela aj vo vlastných automatizáciách.
- **Prineste naraz celý zoznam kontaktov** cez import CSV, kalendára ICS alebo vCard, namiesto pridávania záznamov po jednom.
- **Odpočítavajte k jedinému dátumu, ktorý sa nebude opakovať** - zarezervovaná dovolenka, termín, dátum doručenia - s **jednorazovou udalosťou**, ktorá po sebe deň po uplynutí automaticky uprace.
- **Vidíte, čo ešte treba urobiť** - nasmerujte kartu na svoje zoznamy úloh a každá udalosť s otvorenou položkou dostane na ikonu odznak špendlíka, na ktorý môžete kliknúť a položku odškrtnúť ([Úlohy](card-settings/#úlohy)).
- **Majte všetko na jednom mieste** - vložte svoje existujúce kalendáre Home Assistant (Google, CalDAV, Local Calendar, ...) vedľa vlastných udalostí Annuals do tej istej karty panela, ako zoznam riadkov, kompaktnú jednoriadkovú vetu alebo vodorovnú časovú os.

## Ako to funguje

Annuals sleduje každoročne sa opakujúce udalosti - narodeniny, sviatky, výročia, meniny, výročia svadby, spomienky alebo čokoľvek vlastné - a pri každej uvádza, koľko dní zostáva do jej najbližšieho výskytu a aké bude jeho poradové číslo (napr. niečie 30. narodeniny).

Každá udalosť je samostatná položka konfigurácie, podľa rovnakého vzoru, aký Home Assistant používa pre integrácie typu „pomocník“ (Generic Thermostat, Threshold, Derivative, ...). Na neskoršie vyhľadanie a úpravu konkrétnej udalosti tak netreba vlastný výber v tejto integrácii - **Nastavenia → Zariadenia a služby** už vyhľadávacie pole má a kliknutie na **Konfigurovať** pri položke otvorí predvyplnený formulár tejto jednej udalosti, pripravený na úpravu.

**Máte otázky, spätnú väzbu alebo len chcete vidieť, čo s tým robia ostatní?** Pridajte sa k diskusii vo [vlákne Home Assistant Community](https://community.home-assistant.io/t/annuals-more-than-just-a-birthday-tracker/1017120).
