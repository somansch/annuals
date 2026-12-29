---
title: "Pridanie udalosti"
description: "Druhy udalostí, ich polia a dátumy, ktoré sa riadia pravidlom alebo intervalom."
---

**Nastavenia → Zariadenia a služby**, kliknite na dlaždicu integrácie **„Annuals“**, aby sa otvoril zoznam existujúcich položiek, a potom na **Pridať položku** - raz pre každú udalosť. (Cez **Pridať integráciu** prechádzate iba raz, počas [nastavenia](../setup/); každá ďalšia udalosť sa pridáva v dlaždici „Annuals“.)

Prvá obrazovka sa pýta, **o aký druh udalosti ide**, pretože od odpovede závisí, na čo sa musí pýtať formulár po nej:

| | Druh | Zahŕňa |
|---|---|---|
| 🎂 | **Ročný dátum pre niekoho** | Narodeniny, Výročie, Meniny, Výročie svadby, Spomienka, Narodeniny domáceho maznáčika, Pracovné výročie |
| ⏳ | **Jednorazová udalosť** | Jednorazová udalosť - jediný dátum, ktorý sa po uplynutí automaticky odstráni, pokiaľ si ho neponecháte |
| 🗓️ | **Vlastná udalosť** | Vlastná udalosť - váš vlastný ročný dátum, v konkrétny deň alebo podľa [pravidla](#dátumy-ktoré-sú-pravidlom-nie-dňom) |

Každý druh potom dostane formulár iba s vlastnými poľami, namiesto jedného formulára so všetkými poľami a popismi, ktorých typov sa netýkajú. Pri neskoršej úprave udalosti sa táto obrazovka preskočí: udalosť už svoj druh má, takže **Konfigurovať** otvorí priamo jej formulár.

![Prvá obrazovka pri pridávaní udalosti ponúka ročný dátum pre niekoho, jednorazovú udalosť alebo vlastnú udalosť](../../../assets/docs/annuals-add-event.png)

| Pole | Popis |
|---|---|
| **Meno** | Koho sa udalosť týka (napr. „Anna“). Stane sa názvom položky a názvom entity (spolu s priezviskom, ak je zadané). |
| **Priezvisko** | Voliteľné, pri sviatkoch sa neponúka. Umožňuje viesť krstné meno a priezvisko oddelene - napr. na kompaktnej karte použiť len krstné meno a inde celé. Je dostupné ako atribúty senzora `last_name` a `full_name` (krstné meno + priezvisko, alebo len krstné meno, ak priezvisko nie je zadané) a ako zástupné znaky `{last_name}`/`{full_name}` a samostatné typy stĺpcov vo [vlastnej karte panela](../card/). |
| **Osoba** | Voliteľné, iba pri siedmich ročných typoch. Osoba v Home Assistant, ktorej fotka zastupuje túto udalosť: senzor ju nesie ako svoj `entity_picture`, [karta panela](../card/) ju kreslí namiesto ikony a [blueprint na pripomienky](../blueprint/) ju pripája k push oznámeniu. Nová fotka pri osobe je nová fotka aj tu. |
| **Typ udalosti** | Typy, ktoré tento druh zahŕňa - každý má zodpovedajúcu ikonu a vlastný súhrnný kalendár. Jednorazová a vlastná udalosť zahŕňajú po jednom type, takže ich rozbaľovacie pole hovorí, ktorý to je, a neponúka výber. Z toho istého dôvodu sa udalosť nedá zmeniť z jedného druhu na druhý; odstráňte ju a pridajte znova. |
| **Deň** / **Mesiac** | Opakujúci sa dátum. Zámerne samostatné polia namiesto výberu dátumu - ten by vás k roku narodenia ako 1970 nútil klikať mesiac po mesiaci dozadu. **Vlastná udalosť** môže namiesto dňa dostať pravidlo - *prvá septembrová nedeľa* - pozri [Dátumy, ktoré sú pravidlom, nie dňom](#dátumy-ktoré-sú-pravidlom-nie-dňom) nižšie. |
| **Rok** | Napíšte ho priamo (rýchlejšie než výber dátumu). Pri ročnej alebo vlastnej udalosti voliteľný - ak je neznámy, nechajte ho prázdny a atribút `occurrence_number` sa skryje, pretože bez počiatočného roka sa nedá vypočítať. Povinný pri **jednorazovej udalosti**, ktorá je jedným presným dátumom a nemá neznámy rok, ktorý by mohol zostať prázdny. |
| **Dátum ukončenia** | **Iba jednorazové udalosti**, voliteľné - pozri [Udalosti na viac dní](../one-time/#udalosti-na-viac-dní). |
| **Čas** / **Čas konca** | **Iba jednorazové udalosti**, voliteľné - pozri [Čas dňa](../one-time/#čas-dňa). |
| **Ponechať po dátume** / **Počet dní ponechania** | **Iba jednorazové udalosti**, voliteľné - pozri [Ponechanie udalosti po dátume](../one-time/#ponechanie-udalosti-po-dátume). |
| **Poradie v mesiaci** / **Deň v týždni** | **Iba vlastné udalosti**, voliteľné, obe spolu - pozri [Dátumy, ktoré sú pravidlom, nie dňom](#dátumy-ktoré-sú-pravidlom-nie-dňom). |
| **Opakuje sa každých** / **…mesiacov alebo rokov** | **Iba vlastné udalosti**, voliteľné, obe spolu - pozri [Dátumy, ktoré sa opakujú každých niekoľko mesiacov alebo rokov](#dátumy-ktoré-sa-opakujú-každých-niekoľko-mesiacov-alebo-rokov). |
| **Vlastná ikona** | Voliteľné. Natívny výber ikon Home Assistant. Ak zostane prázdne, použije sa predvolená ikona typu. |
| **VIP Annual** | Voliteľné, predvolene vypnuté. Označí túto jednu udalosť ako VIP - nezávisle od typu alebo poradového čísla, napr. narodeniny blízkeho člena rodiny, ktoré majú vždy vyniknúť. Je to čisto príznak na zobrazenie: [vlastná karta panela](../card/) dokáže filtrovať iba VIP a zobraziť osobitný odznak. |
| **Zomrel(a)** | Voliteľné, predvolene vypnuté, pre narodeniny, meniny, narodeniny domáceho maznáčika a výročia svadby: osoba zomrela. Deň sa zachová a označí - senzor nesie `deceased: true`, jeho pripomienka znie *Bolo by to dnes* a karta povie, čo by to bol za deň. Pozri [Dni ľudí, ktorí zomreli](../special-days/#dni-ľudí-ktorí-zomreli). |

| Typ | Predvolená ikona |
|---|---|
| Narodeniny | `mdi:cake-variant` |
| Výročie | `mdi:calendar-star` |
| Meniny | `mdi:calendar-account` |
| Výročie svadby | `mdi:ring` |
| Spomienka | `mdi:candle` |
| Narodeniny domáceho maznáčika | `mdi:paw` |
| Pracovné výročie | `mdi:briefcase` |
| Vlastná udalosť | `mdi:calendar-heart` |
| Jednorazová udalosť | `mdi:timer-sand` |

**Jednorazová udalosť** sa líši od všetkých ostatných typov: nikdy sa neopakuje, preto je jej rok povinný (nie voliteľný) a nemá poradové číslo ani míľnik v Nastaveniach výročí. Keď jej dátum uplynie, nasledujúcu polnoc sa automaticky odstráni - netreba nič ručne upratovať. Je určená pre jednu datovanú vec, ku ktorej chcete odpočítavať, napr. zarezervovanú rodinnú dovolenku, a ktorá nemá dôvod zostávať, keď už je po nej. Ak taký dôvod má - dátum, od ktorého sa počítajú dni -, zapnite [Ponechať po dátume](../one-time/#ponechanie-udalosti-po-dátume).

Ďalšie dva typy, **Sviatok** a **Burza**, sa v tomto formulári neponúkajú - sviatok nemá jeden vlastný deň/mesiac/rok (dátum štátneho sviatku sa mení podľa krajiny a roka), takže vzniká vždy iba cez [Import štátnych sviatkov](../holidays/) a deň burzy cez [vlastný import](../stock-exchange/).

Ak chcete udalosť neskôr upraviť alebo odstrániť, nájdite jej položku v časti **Nastavenia → Zariadenia a služby → Annuals** a použite **Konfigurovať** (úprava) alebo ponuku „⋮“ (odstránenie).

Ak chcete pridať veľa udalostí naraz namiesto po jednej, pozrite si [Nastavenia Annuals](../settings/).

## Dátumy, ktoré sú pravidlom, nie dňom

Niektoré dátumy nie sú dátumom. Deň matiek je druhá májová nedeľa, takže jeden rok je to 10. mája a nasledujúci 9. mája; Deň otcov v Austrálii je prvá septembrová nedeľa. Takéto dni sú skôr pamätné dni než štátne sviatky, takže databáza, na ktorej stojí [Import štátnych sviatkov](../holidays/), ich väčšinou neobsahuje - a pevný deň a mesiac by boli v jednom roku správne a vo všetkých ostatných nie.

**Vlastná udalosť** preto môže namiesto dňa dostať pravidlo. Jej formulár má na to ďalšie dve polia: **Poradie v mesiaci** (*Prvý*, *Druhý*, *Tretí*, *Štvrtý* alebo *Posledný*) a **Deň v týždni**. Spolu s poľom **Mesiac** nad nimi je to celé pravidlo. Nechajte obe prázdne - tak sa formulár otvára - a udalosť si ponechá obyčajný deň a mesiac, ktoré ste zadali, presne ako doteraz.

Tieto dve polia sú vo formulári vlastnej udalosti a v žiadnom inom, a práve to je prínos toho, že sa najprv vyberá druh udalosti. Každý iný typ je vlastným dátumom jednej konkrétnej osoby: narodeniny sú v deň, keď sa človek narodil, nie v druhú nedeľu čohokoľvek.

| Pamätný deň | Pravidlo |
|---|---|
| Deň matiek (USA a väčšina krajín) | Druhá májová nedeľa |
| Deň otcov (USA, Spojené kráľovstvo, Kanada) | Tretia júnová nedeľa |
| Deň otcov (Austrália, Nový Zéland) | Prvá septembrová nedeľa |
| Friendship Day (USA) | Prvá augustová nedeľa |
| Sweetest Day (USA) | Tretia októbrová sobota |

Niekoľko poznámok k hraničným prípadom:

- **Obe polia patria k sebe.** Nastavenie jedného bez druhého sa odmietne, namiesto toho, aby sa použilo spolovice, takže udalosť nikdy neskončí na dátume, ktorý nikto nevybral.
- **Pole Deň sa nečíta, kým je nastavené pravidlo** - zostáva presne tak, ako ste ho napísali, takže po vymazaní pravidla sa udalosť vráti na tento dátum.
- **Možnosť *Piaty* neexistuje.** Dva z troch mesiacov nemajú piatu nedeľu, takže by to bola voľba, ktorá vo väčšine rokov potichu nič nevytvorí. ***Posledný*** je to, čo má na mysli každý, kto po nej siaha, a je to samostatné pravidlo: *posledný májový pondelok* je v niektorých rokoch štvrtý pondelok a v iných piaty.
- **Deň svätého Valentína nie je kandidát**, hoci tak vyzerá - je každý rok 14. februára. Pridajte ho ako vlastnú udalosť s dňom a mesiacom, ako doteraz.
- **Dva tvary, ktoré pravidlo tohto druhu nedokáže vyjadriť**: dátum počítaný od iného (Black Friday je deň po Thanksgiving; deň volieb v USA je utorok po prvom novembrovom pondelku) a čokoľvek viazané na Veľkú noc, ktorá sa posúva podľa vlastného výpočtu. Oboje stále potrebuje pevný dátum každý rok alebo vlastný kalendár.
- **Sviatkov, ktoré v databáze sviatkov *sú*, sa to netýka.** Thanksgiving, Memorial Day a ostatné sa už samy určujú pre každý rok - importujte ich ako zvyčajne a nič z tohto pre ne neplatí.

Senzor uvádza, kam pravidlo pripadlo, v `next_date`, rovnako ako pri každej udalosti, a samotné pravidlo nesie ako atribúty `weekday` (pondelok = 0) a `nth` (`-1` pre posledný). Udalosť bez pravidla nemá ani jeden a vo všetkých ohľadoch sa nemení.

## Dátumy, ktoré sa opakujú každých niekoľko mesiacov alebo rokov

Nie všetko, čo si zaslúži odpočet, prichádza raz za rok. Zubár vás chce každých šesť mesiacov, technická kontrola auta je každé dva roky, pas každých desať - a udalosť v podobe narodenín, ktorá sa opakuje vo svoj deň každý rok, to povedať nedokáže. **Vlastná udalosť** preto môže namiesto toho dostať interval: **Opakuje sa každých** s číslom a vedľa neho **…mesiacov alebo rokov**. Spolu s dňom, mesiacom a rokom nad nimi je to celé pravidlo - *od 10. marca 2026, každých 6 mesiacov* - a udalosť pripadne na 10. septembra 2026, 10. marca 2027 a tak ďalej, pričom deň v mesiaci zostáva a v mesiaci, ktorý nemá 31 dní, sa stiahne na jeho posledný deň.

Čo z toho vyplýva:

- **Rok je potrebný.** Interval sa počíta od uloženého dátumu a dátum bez roka nemá od čoho počítať - formulár to povie, namiesto toho, aby hádal.
- **Poradové číslo počíta kroky**, nie roky: uložený dátum je 0, o jeden interval neskôr je 1. Odznak na karte aj `occurrence_number` na senzore sa čítajú takto a [míľniky](../settings/#nastavenia-výročí-automatické-míľniky) pre vlastnú udalosť sa naň vzťahujú ako na každé iné číslo.
- **Nie spolu s pravidlom.** *Každých 6 mesiacov* a *prvá nedeľa v mesiaci* sú dva rôzne tvary opakovania; formulár odmietne oba naraz.
- **Kalendár uvádza každý krok v rozsahu** - polročnú udalosť dvakrát za rok, päťročnú väčšinou vôbec - a [navigácia v kalendári](../card-navigation/#navigácia-v-kalendári) na [karte panela](../card/) robí to isté pri listovaní mesiacmi.
- **CSV ho prenáša** ako dva stĺpce, `interval` a `interval_unit` - pozri [Import udalostí zo súboru CSV](../import-csv/).

Senzor uvádza `interval` a `interval_unit` ako atribúty, ktoré pri každej udalosti bez intervalu chýbajú. Ak obe polia zostanú prázdne, udalosť zostane vo svoj deň raz za rok, presne ako doteraz.
