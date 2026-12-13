---
title: "Karta"
description: "Pridanie karty, jej jazyk, veľkosť a vlastná karta Kalendár z Home Assistant."
---

Annuals prináša vlastnú kartu Lovelace (`custom:annuals-card`). Netreba inštalovať žiadny samostatný balík pre frontend: karta sa dodáva s integráciou a zaregistruje sa automaticky.

Pridajte ju na panel bežným spôsobom - vo výbere karty vyhľadajte „Annuals Card“ - alebo ju pridajte **Podľa entity**. Keď tam vyberiete senzor udalosti Annuals, niektorý z vlastných kalendárov Annuals alebo ktorýkoľvek iný kalendár, karta sa ponúkne medzi návrhmi, už nakonfigurovaná pre to, čo ste vybrali.

Všetko ostatné sa nastavuje vo vizuálnom editore, bez YAML: ktoré typy udalostí zobraziť, časové okno, filtre VIP a Dôležité, vzhľad každého prvku v riadku, ako vyzerajú minulé, dnešné a blízke riadky a voliteľný obrázok alebo farba pozadia. Ak ste importovali skutočný *aj* náhradný dátum sviatku, **Uprednostniť náhradný dátum** (Nastavenia → Udalosti) zlúči dvojicu do jednej položky - odstráni príponu „(observed)“ a skryje duplikát.

Vlastný text rozhrania karty (nie entity ani konfiguračné dialógy integrácie, ktoré sa riadia jazykom servera) sa riadi **jazykom vášho osobného profilu** - poľom **Jazyk** na stránke vášho profilu (kliknite na svoje meno v spodnej časti bočného panela) - a je dostupný v rovnakých 18 jazykoch ako zvyšok integrácie.

Ak to chcete pre jednu kartu zmeniť, nastavte **Jazyk** (Nastavenia → Všeobecné) na jeden z týchto 18 kódov jazyka: karta sa potom číta rovnako pre každého, kto ju vidí, bez ohľadu na to, čí profil sa na ňu pozerá - užitočné pre tablet na stene, spoločný panel domácnosti alebo jednoducho pre kartu, ktorú chcete v určitom jazyku. Zahŕňa vlastný text karty aj formátovanie dátumu/času, takže tieto dve veci nikdy neskončia v rôznych jazykoch. Pri voľbe **Automaticky** vidí každý ďalej svoj vlastný jazyk, presne ako doteraz. *Editor* karty zostáva vždy v jazyku vášho profilu, takže pripnutie karty na jazyk, ktorému nerozumiete, vás nikdy neuväzní vo formulári, z ktorého neviete nájsť cestu von. Chýba nejaký jazyk? Odkaz **„Chýba váš jazyk?“** hneď pod tým otvorí predvyplnenú žiadosť o funkciu.

**Text bez udalostí** (Nastavenia → Všeobecné) je to, čo karta napíše namiesto zoznamu, keď nemá čo zobraziť. Ak zostane prázdny, použije sa vstavaná fráza preložená do jazyka, v ktorom sa karta číta - rovnako ako prázdny **Názov karty** ponechá ten predvolený. Jeho vlastný vzhľad je v časti Rozloženie → **Vzhľad**, v bloku priamo pod Názvom karty: farba, veľkosť a štyri prepínače štýlu ako pri každom inom prvku. Obe rozloženia používajú ten istý riadok, preto je blok uvedený vždy a neriadi sa stĺpcami riadku.

Jedna integrácia, šesť spôsobov, ako čítať tie isté udalosti - Zobrazenie zoznamu, Časová os, kompaktná karta s jedným riadkom, minimálny riadok, úlohy, ktoré karta sleduje, a zoznam v štýle Agenda:

![Šesť podôb tých istých udalostí vedľa seba: zoznam s vyhľadávacím poľom, Časová os, kompaktná karta s jedným riadkom, minimálny riadok, úlohy, ktoré karta sleduje, a Agenda, ktorej lišta navigácie v kalendári stojí nad jedným blokom s dátumom na každý deň](../../../assets/docs/annuals-card-summary.png)

## Veľkosť karty

Karte v zobrazení **sekcie** sa dá meniť veľkosť: otvorte jej editor, vyberte záložku **Rozloženie** a jeden posuvník nastaví šírku v dvanástinách sekcie, druhý výšku v riadkoch po 56 px. Karta zaberie presne to, čo dostane. Výška sa riadi obsahom, kým nepripnete počet riadkov - **automatická výška** - pretože táto karta je práve tým: zoznamom takým dlhým, koľko je v ňom udalostí. Ak ju pripnete na menej, než zaberajú jej udalosti, zoznam sa posúva v rámci výšky, ktorú má.

Najmenej je to **jeden riadok** a v rozložení Zoznam **šesť z dvanástich stĺpcov**: pod približne 240 px začnú riadky presahovať vlastnú šírku a mená sa zalamujú, až je karta dvakrát vyššia. **Časová os** chce štyri, pretože je to jediná vodorovná os, ktorá drží pokope aj pri oveľa menšej šírke.

![Vysoká karta so zoznamom zbalená po piatich udalostiach so šípkou pod nimi, karta Časová os a karta vysoká jeden riadok s jedinou udalosťou](../../../assets/docs/annuals-card-flexible-sizing.png)

**Zbaliť zvyšok** (Rozloženie → **Zobrazenie zoznamu**) zobrazí iba prvých niekoľko udalostí a zvyšok skryje za šípku, pričom **Viditeľné udalosti** určujú, koľko ich stojí pred ňou - tri, ak nepoviete inak. Zvyšok sa vôbec nevytvára, kým na šípku neťuknete, takže dlhý zoznam za ohybom nič nestojí. Šípka je pod zoznamom, nie v ňom, a zostáva na mieste, kým sa zoznam pod ňou posúva. Ťuknutie na ňu je pohľad, nie nastavenie: nikdy sa nezapisuje do panela, takže rozbalenie karty na vašom telefóne ju nerozbalí všetkým ostatným. Iba v rozložení Zoznam - [Časová os](../card-timeline/) už má pod osou vlastné **Podrobnosti**.

**Minimálna (jeden riadok, úzke okraje)** je na tej istej záložke priamo pod voľbou *Kompaktne* a ponúka sa, kým je Kompaktne zapnuté. Zúži vlastné okraje karty zo 16 px na 6 px a vlastné odsadenie riadku zo 6 px na 2 px, vďaka čomu sa jediný riadok zmestí do karty vysokej jeden riadok mriežky - samotné bežné okraje zaberú viac než polovicu a riadok s ikonou potrebuje 42 px z tých 56. Riadok je v zvyšnej výške vycentrovaný a nevisí od horného okraja. Obe úpravy sú určené pre kartu s **jednou udalosťou**: pri viacerých sa zvyšok odreže alebo ho treba posúvať, presne ako doteraz.

## Natívna karta Kalendár

Natívne zobrazenie kalendára získate pridaním **karty Kalendár** nasmerovanej na jednu alebo viac entít `calendar.annuals_<type>`:

![Kalendáre podľa typu](../../../assets/docs/calendars.png)

**Vlastné entity `calendar.annuals_*` z Annuals fungujú presne ako každý iný kalendár Home Assistant** - vložte ich do natívnej karty Kalendár alebo do ktorejkoľvek inej vlastnej karty, ktorá podporuje entity kalendára. **Alebo naopak:** použite vlastnú kartu panela z Annuals a pritiahnite do nej svoje *existujúce* kalendáre (Google, CalDAV, Local Calendar, ...) vedľa udalostí Annuals na tej istej karte - pozri [Externé kalendáre](../card-settings/#externé-kalendáre).
