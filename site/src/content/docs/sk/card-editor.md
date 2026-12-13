---
title: "Vizuálny editor"
description: "Ako je editor usporiadaný a prečo zobrazuje iba časť seba."
---

![Vizuálny editor karty Annuals](../../../assets/docs/annuals-card-editor.png)

Editor je rozdelený na dva panely. **Nastavenia** obsahujú to, čo karta zobrazuje - **Všeobecné** (názov, jazyk, formát dátumu), **Udalosti** (ktoré typy zahrnúť, sviatky, úlohy, externé kalendáre) a **Časové obdobie** (dni dopredu, dni dozadu, prah pre „čoskoro“). **Rozloženie** obsahuje to, ako karta vyzerá - **Všeobecné** (zoznam alebo časová os a filtre udalostí), **Zobrazenie zoznamu** (stĺpce riadku, oddeľovače, akcie pri kliknutí), **Časová os**, **Vzhľad** (jeden blok na prvok: jeho farba, písmo, štýl), **Zvýraznenie** (odznaky a farby podľa stavu) a **Pozadie karty**.

To je veľa nastavení a formulár, ktorý by ich vypísal všetky naraz, by bol nepoužiteľný. Editor preto zobrazuje iba to, čo vaša karta naozaj môže použiť, a nič iné. Na záložkách **Vzhľad** a **Zvýraznenie** sa navyše každý blok zbalí do jediného riadka: záložka vypíše, čo sa dá nastaviť, a kliknutím na riadok sa otvorí - farba a písmo prvku vo Vzhľade, farby typu udalosti alebo vloženého kalendára nižšie na tej istej záložke, ikona a farby odznaku alebo vlastné farby stavu v časti Zvýraznenie. Otvorením jedného sa zatvorí predchádzajúci. Prepínače, ktoré na takom riadku sedia, fungujú ďalej ako prepínače, takže odznak sa stále zapína a umiestňuje z riadka, ktorý ho pomenúva. Ovládací prvok sa objaví, keď platí jedna z dvoch vecí:

- **Údaje existujú.** Nastavenia Čas, Miesto a Popis čakajú, kým sa vloží [externý kalendár](../card-settings/#externé-kalendáre); filter a odznak úloh čakajú na [zoznam úloh](../card-settings/#úlohy); nastavenia sviatkov čakajú, kým budú sviatky medzi vybranými typmi udalostí, a každý typ udalosti má vlastný blok iba dovtedy, kým je tento typ vybraný.
- **Funkcia je zapnutá.** Pole farby sa objaví, keď je zapnutý jeho vlastný prepínač; blok Farebný prúžok sa objaví, keď je tento stĺpec v riadku; tri riadky bloku s dátumom sa objavia spolu so stĺpcom Blok s dátumom; každé nastavenie určené iba pre zoznam zmizne v rozložení Časová os a naopak; a celý panel Časová os sa zbalí na jednoriadkovú poznámku, kým je karta v rozložení Zoznam.

Dve pravidlá bránia tomu, aby sa skrylo niečo, čo ešte potrebujete. **Čokoľvek, čo ste naozaj nakonfigurovali, zostane viditeľné**, aj keď jeho zdroj zmizne - odstráňte zoznam úloh a nastavenia úloh, ktoré ste zadali, tam stále sú, pripravené pre ďalší. A `{placeholder}` v stĺpci [Vlastný text](../card-list/#stĺpce-riadku) sa počíta ako použitie daného poľa, takže `{name} turns {occurrence}` ponechá položky Meno a Poradie vypísané vo Vzhľade.

Každý riadok nesie **„i“** s vetou o tom, čo robí, takže nič nezávisí od hádania podľa samotného popisu.

## Kde čo nájdete

| Kde v editore | Opísané v |
| --- | --- |
| Nastavenia → **Všeobecné** | Názov karty, sekcia **Tlačidlá** pre [+ a ceruzku a kôš v riadku](../card-navigation/#pridávanie-úprava-a-odstraňovanie-z-karty), potom **Text a formát**: [riadok „žiadne udalosti“](../card/), [Formát dátumu](../card-settings/#formát-dátumu), Jazyk a Odpočet |
| Nastavenia → **Udalosti** | [Sviatky z viacerých miest](../card-settings/#sviatky-z-viacerých-miest), [Úlohy](../card-settings/#úlohy), [Externé kalendáre](../card-settings/#externé-kalendáre) |
| Nastavenia → **Časové obdobie** | [**Čo je za nami, zmizne**](../card-settings/#čo-je-za-nami), dni dopredu, dni dozadu a prah pre „čoskoro“ - jeden prepínač a tri obyčajné číselné polia; so zapnutou [Navigáciou v kalendári](../card-navigation/#navigácia-v-kalendári) určujú zoznam, s ktorým sa karta otvorí, a obdobie, na ktoré nalistujete, ignoruje všetko okrem prahu |
| Rozloženie → **Všeobecné** | Prepínač rozloženia a filtre VIP / Dôležité / otvorené úlohy |
| Rozloženie → **Zobrazenie zoznamu** | [Navigácia v kalendári](../card-navigation/#navigácia-v-kalendári), [Stĺpce riadku](../card-list/#stĺpce-riadku), [Oddeľovače dní, týždňov a mesiacov](../card-list/#oddeľovače-dní-týždňov-a-mesiacov), [Správanie pri kliknutí/ťuknutí na riadok](../card-list/#správanie-pri-kliknutíťuknutí-na-riadok) a zbalenie aj *Minimálna* v časti [Veľkosť karty](../card/#veľkosť-karty) |
| Rozloženie → **Časová os** | [Rozloženie Časová os](../card-timeline/) |
| Rozloženie → **Vzhľad** a **Zvýraznenie** | [Farby riadkov](../card-design/#farby-riadkov), [Animácie ikon](../card-design/#animácie-ikon) - a cez ne vlastná farba a písmo každého prvku, plus blok **Tlačidlá** pre [veľkosť, ikonu a farbu troch tlačidiel](../card-navigation/#pridávanie-úprava-a-odstraňovanie-z-karty) |
| Rozloženie → **Pozadie karty** | Farba, obrázok, jeho veľkosť a krytie, všetko za jedným prepínačom |
