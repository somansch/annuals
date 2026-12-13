---
title: "Farby a animácie"
description: "Farby podľa prvku, typu udalosti a stavu a animácie ikon."
---

## Farby riadkov

Bez akéhokoľvek nastavenia hovorí farba riadka, ako blízko je jeho udalosť: bežné riadky majú farbu **Akcentová**, dnešné **Dnes** a nasledujúcich niekoľko dní **Čoskoro**. Všetko nižšie je reťaz, v ktorej každý krok prebíja ten predchádzajúci, takže môžete zájsť tak ďaleko, ako chcete, a zastaviť:

1. **Vlastné predvolené hodnoty karty** - v čom sa vykreslí nedotknutá karta.
2. **Vzhľad** - farba každého prvku v riadku (Rozloženie → Vzhľad): blok Ikona, Farebný prúžok, meno, typ, odpočet a tak ďalej. Nastavená tu platí pre každý riadok.
3. **Typy udalostí** - zapnite **Vzhľad riadkov podľa typu udalosti** (Rozloženie → Vzhľad) a každý typ prebije Vzhľad pre svoje vlastné riadky.
4. **Stav udalosti** - bloky **Minulé udalosti**, **Dnes** a **Čoskoro** (Rozloženie → Zvýraznenie) prebijú oboje pre riadky v danom stave.

**Vzhľad riadkov podľa typu udalosti** dáva každému typu udalosti - a každému [vloženému kalendáru](../card-settings/#externé-kalendáre), ktorý patrí svojmu kalendáru a nie spoločnému typu - vlastný blok zbalený do riadka, ktorý ho pomenúva. V rozložení Zoznam nesie každý blok štyri nastavenia, každé za vlastným prepínačom - **Ikona**, **Farebný prúžok** a **Celý riadok**, ktoré blok otvárajú, každé s **i**, ktoré hovorí, čo farbí, a každé zobrazí vlastný riadok farby priamo pod sebou - takže blok zostáva taký krátky, ako to, čo naozaj používate:

| Nastavenie | Farbí |
| --- | --- |
| **Farba celého riadku** | text riadka, jeho ikonu a jeho farebný prúžok spolu |
| **Farba farebného prúžku** | iba stĺpec [Farebný prúžok](../card-list/#stĺpce-riadku) - uvedené, kým sa tento stĺpec používa |
| **Farba ikony** | iba úvodnú ikonu riadka |
| **Animácia ikony** | ikony daného typu - Pulzovanie, Poskakovanie, Trasenie, Otáčanie alebo Blikanie |

Rozloženie Časová os nemá riadok, ktorý by sa podfarbil, ani prúžok, ktorý by sa zafarbil, preto jeho bloky nesú **Farbu textu záznamu** (veta v hlavičke a riadok udalosti v zozname Podrobnosti), **Farbu ikony** (bod a znaky v hlavičke a v zozname Podrobnosti) a tú istú **Animáciu ikony**.

Každé pole farby je predvolene prázdne, čo znamená „vlastná farba tohto typu“ - tá, ktorou Časová os kreslí jeho body - a vzorka každého poľa ukazuje náhľad tejto farby, takže aj nedotknutý riadok už ukazuje, ako sa vykreslí. Každý vložený kalendár začína farbou, ktorú si pre danú entitu kalendára ukladá samotný Home Assistant, takže dva kalendáre sú rozlíšené skôr, než sa čokoľvek nakonfiguruje.

**Stav udalosti** (Rozloženie → Zvýraznenie) má posledné slovo. Tri bloky - **Minulé udalosti**, **Dnes**, **Čoskoro** - každý s **Farbou pozadia** (podfarbenie cez celý riadok), **Farbou celého textu**, **Farbou farebného prúžku**, **Farbou ikony** a **Animáciou ikony**. Každé z posledných štyroch má obyčajný prepínač: keď je vypnutý, nastavenie sa zbalí a riadok prevezme to, čo platilo predtým - farbu typu udalosti tam, kde je zapnutý *Vzhľad riadkov podľa typu udalosti*, a predvolené nastavenie zo Vzhľadu tam, kde nie je. Dnes a Čoskoro začínajú s prebitými farbami, a práve preto vynikajú; Minulé udalosti neprebíjajú nič a žiadny stav nezačína s animáciou, pretože každá animácia začína na *Žiadna* a otvorené pole, ktoré nič nemení, je len riadok, ktorý zavadzia. Časová os dostane tie isté bloky bez *Farby pozadia* a *Farby farebného prúžku* - nemá ani jedno.

## Animácie ikon

Ikona môže niesť opakujúcu sa animáciu - **Pulzovanie**, **Poskakovanie**, **Trasenie**, **Otáčanie** alebo **Blikanie** - a tá sa riadi tou istou reťazou ako farby, takže môžete nastaviť jednu pre celú kartu a prebiť ju tam, kde na tom záleží:

1. **Rozloženie → Vzhľad → Ikona → Animácia** nastaví jednu animáciu pre každú ikonu na karte.
2. Každý **typ udalosti** ju môže prebiť vo vlastnom riadku *Animácia ikony* v časti [Vzhľad riadkov podľa typu udalosti](#farby-riadkov) - rovnako ako každý [vložený kalendár](../card-settings/#externé-kalendáre) v tom istom riadku.
3. Každý **stav udalosti** môže prebiť oboje vo vlastnom riadku *Animácia ikony* v časti Rozloženie → Zvýraznenie.

Všetky tri platia v rozloženiach Zoznam aj Časová os. Každý krok začína na *Žiadna*, takže sa nič nehýbe, kým o to nepožiadate - hodí sa na to, aby dnešné alebo blížiace sa udalosti vynikli na prvý pohľad:

![Pulzujúca animácia ikony na blížiacom sa sviatku](/annuals/docs/holiday_small_animated.gif)

## Príklad

Všetko, čo karta kreslí, sa dá nastaviť v jej editore, prvok po prvku: farby mena, typu, odznaku, dátumu a ikony riadka, ich veľkosti písma a štýly tučné/kurzíva/podčiarknuté/veľké písmená, podfarbenia pre minulé, dnešné a blízke udalosti, vlastné pozadie karty, z ktorých stĺpcov sa riadok skladá a v akom poradí, a to isté znova pre Časovú os, Agendu a minimálny riadok. Bez YAML, bez card-mod, bez CSS - a čo karta nenastaví, to sa riadi vašou témou Home Assistant, takže nedotknutá karta zapadne sama od seba.

![Päť podôb preštylizovaných výlučne v editore - zoznam, agenda, minimálny riadok, Časová os a kompaktný riadok, každá s vlastnými farbami, písmami, odznakmi a zvýrazneniami - s animovanými ikonami udalostí](/annuals/docs/annuals-card-presets-custom.gif)

Päť podôb, tie isté udalosti, nič spoločné okrem údajov. Ak chcete obliecť celý panel naraz namiesto jednej karty po druhej, každé z týchto nastavení je aj [premennou CSS](../card-css/).
