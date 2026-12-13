---
title: "Čo karta zobrazuje"
description: "Formát dátumu, odpočet, sviatky z viacerých miest, úlohy a externé kalendáre."
---

## Formát dátumu

**Formát dátumu** (Nastavenia → Všeobecné) určuje, ako [stĺpec Dátum](../card-list/#stĺpce-riadku) píše dátum udalosti. Osem možností, každá je v rozbaľovacom zozname uvedená ako skutočný dátum, nie ako názov, takže vyberáte podľa výsledku:

| Možnosť | en-US | de |
|---|---|---|
| Krátky (predvolený) | Aug 11 | 11. Aug. |
| Krátky, rok podľa potreby | Aug 11 / Aug 11, 2027 | 11. Aug. / 11. Aug. 2027 |
| Krátky s dňom v týždni | Wed, Aug 11 | Mi., 11. Aug. |
| Číselný | 8/11 | 11.8. |
| Číselný s rokom | 8/11/2027 | 11.8.2027 |
| Dlhý | August 11, 2027 | 11. August 2027 |
| Iba deň v týždni | Wednesday | Mittwoch |
| Úplný | Wed, Aug 11, 2027 | Mi., 11. Aug. 2027 |

Poradie dňa a mesiaca, oddeľovače a zápis mesiacov pochádzajú z vlastných jazykových údajov prehliadača, takže každý z 18 jazykov dostane svoje zvyklosti bez akéhokoľvek nastavovania. Druhá možnosť pridá rok iba pri dátumoch mimo aktuálneho roka - hodí sa na karte s každoročnými udalosťami, kde je rok len šum až po tú jednu položku, pri ktorej nie je ([jednorazová udalosť](../one-time/#na-vlastných-kartách-home-assistant) o dva roky alebo udalosť, ktorá práve prekročila Nový rok).

To isté nastavenie riadi zástupný znak `{date}` v [stĺpcoch Vlastný text](../card-list/#stĺpce-riadku) a **Zobraziť dátum** v [rozložení Časová os](../card-timeline/), takže sa jedna karta číta jednotne. Úplný dátum, ktorý odhalí ťuknutie na odpočet, je z toho zámerne vynechaný: jeho úlohou je vypísať deň jednoznačne, nech sú stĺpce nastavené akokoľvek.

**Písať „Dnes“** (hneď pod tým) určuje, či stĺpec Dátum vo vlastný deň udalosti napíše „Dnes“ namiesto dátumu. Predvolene zapnuté; vypnite pre kartu, ktorá sa má čítať ako obyčajný zoznam dátumov.

## Odpočet v týždňoch a mesiacoch

**Odpočet** (Nastavenia → Všeobecné) určuje, ako sa píše vzdialenosť v dňoch. Predvolené **Týždne, mesiace a roky** ponechajú dni pri všetkom bližšom než dva týždne - *dnes*, *zajtra*, *o 9 dní* - a od tej hranice zaokrúhľujú na jednotku, ktorá sa číta prirodzene: *o 2 týždne* pri 14 dňoch, *o 8 týždňov* pri 55, *o 2 mesiace* pri 60, *o 2 roky* pri 730. **Dni** znamenajú všade *o 47 dní* a *pred 120 dňami*, čo hovorila každá karta, kým toto nastavenie neexistovalo. Znenie pochádza z prehliadača pre jazyk karty, takže *za 3 tygodnie* počíta týždne tak, ako to robí poľština, bez toho, aby karta musela vedieť ako. Platí všade, kde karta počíta: v stĺpci Odpočet, v zástupnom znaku `{when}` a vo vete na [Časovej osi](../card-timeline/).

## Sviatky z viacerých miest

Keď karta nesie sviatky z viac ako jednej krajiny alebo regiónu, o tom, ako sa to číta, rozhodujú tri nastavenia na záložke Nastavenia → Udalosti.

**Zlúčiť sviatky spoločné pre viac krajín** zbalí jeden sviatok slávený na viacerých miestach do jediného riadka a miesta vypíše za názvom. **Formát regiónu** píše región ako `US (California)` namiesto `US (CA)`; krajina zostáva v oboch prípadoch kódom.

![Sviatky z piatich štátov USA na jednej karte, so spoločnými sviatkami zlúčenými do jediného riadka](../../../assets/docs/annuals-card-holiday-joined-2.png)

Celoštátne sviatky zobrazujú samotnú krajinu (`US`), pretože platia práve tam; zlúčený riadok uvádza každé miesto, z ktorého pochádza (`US (Hawaii) · US (Illinois)`).

**Krajiny a regióny** obmedzia kartu na časť toho, čo ste importovali. Ak sú vybrané všetky, neplatí žiadny filter, takže neskôr importovaná krajina sa ukáže bez toho, aby ste sa k nastaveniu vracali. Všimnite si, že celoštátne sviatky nemajú región, takže výber samotného `US (California)` zobrazí vlastné sviatky Kalifornie bez tých federálnych - pridajte `US`, ak ich chcete späť.

### Keď sa nezlučuje

Zlučuje sa podľa **názvu**, takže dve miesta, ktoré ten istý deň volajú inak, zostanú oddelené - `Day After Thanksgiving` a `Friday After Thanksgiving` na snímke vyššie sú ten istý piatok. Na to slúžia [názvy sviatkov](../holidays/#názvy-sviatkov-vo-vašom-jazyku): premenujte jeden tak, aby zodpovedal druhému, a pri ďalšom vykreslení sa zlúčia.

Medzi krajinami je to skôr bežný prípad než výnimka, pretože knižnica `holidays` vedie názvy každej krajiny v jej vlastných jazykoch - a niet dôvodu, aby bol španielsky alebo francúzsky kalendár preložený aj do nemčiny. Importujte 15. august z Bavorska, Sárska, Španielska, Francúzska a Talianska a dostanete `Mariä Himmelfahrt`, `Asunción de la Virgen`, `Assomption` a `Ferragosto`: jeden sviatok, päť položiek, štyri rôzne názvy, takže sa zlúčia iba dve nemecké.

Dajte tým trom nenemeckým raz nemecký názov a celá sada sa zbalí do jedného riadka:

![Jeden sviatok slávený na piatich miestach v štyroch krajinách, zlúčený do jediného riadka](../../../assets/docs/annuals-card-holiday-joined.png)

Rovnaký postup pomôže pri krajine, ktorej jazyk knižnica vôbec nepokrýva: nech sa importovalo pod čímkoľvek, môžete tomu dať názov v každom z 18 jazykov a karta použije ten, ktorý zodpovedá jej vlastnému nastaveniu Jazyk.

## Úlohy

Nastavenia → Udalosti → **Úlohy** nasmerujú kartu na jeden alebo viac vašich existujúcich zoznamov `todo.*`. Každá udalosť, ktorá má na niektorom z nich ešte otvorenú položku, dostane na ikonu malý odznak špendlíka - pripomienku, že pri nej treba ešte niečo urobiť, priamo tam, kam sa už pozeráte:

![Odznaky špendlíka úloh v rozloženiach Zoznam a Časová os](../../../assets/docs/annuals-card-todo-tasks.png)

Nič netreba prepájať ručne. Karta sama zistí, ktorá položka patrí ku ktorej udalosti:

- **Najprv termín**, vždy. Položka bez termínu alebo s termínom v iný deň než udalosť sa nikdy nepriradí - nech je jej text akýkoľvek.
- **Potom vlastný text položky**, hodnotený podľa **celého mena**, **mena**, **typu** a **poradového čísla** udalosti, v tomto poradí. Takže „Anna Miller: kúpiť darček“ má prednosť pred obyčajným „Kúpiť darček“, ktorý má náhodou rovnaký dátum.
- **Pri zhode sa nič nerobí.** Ak položka zodpovedá dvom udalostiam v daný deň rovnako dobre, nepriradí sa ani k jednej, namiesto toho, aby sa hádalo - odznak sa objaví vždy iba tam, kde si je karta naozaj istá.

Prirodzene sa to dopĺňa s voliteľným sledovaním úloh v pribalenom [blueprinte na pripomienky](../blueprint/), ktorý dátum a meno udalosti do každej položky už zapisuje - ručne napísané položky však fungujú rovnako dobre, pokiaľ je termín správny.

**Dokončiť z karty** (predvolene zapnuté, tá istá sekcia): kliknutie na ikonu udalosti s odznakom si vyžiada potvrdenie a potom označí všetky otvorené položky tejto udalosti ako dokončené. Funguje na ikone riadka v rozložení Zoznam a na ikone v hlavičke a v rozbalenom zozname Podrobnosti v [rozložení Časová os](../card-timeline/). Vypnite, ak má odznak zostať čisto informatívny. Odznak na bode Časovej osi je v oboch prípadoch iba na zobrazenie, pretože kliknutie na bod už otvára jeho bublinu.

![Kliknutie na ikonu udalosti s odznakom, ktorým sa jej úloha dokončí priamo z karty](/annuals/docs/annuals-card-todo-tasks.gif)

**Iba s otvorenými úlohami** (Rozloženie → Všeobecné → **Zobraziť / Skryť**) urobí z toho istého priraďovania filter: zobrazia sa iba udalosti, ktoré ešte majú otvorenú položku. Zužuje susedné prepínače **Iba VIP** / **Iba dôležité**, namiesto toho, aby sa k nim pridával - tie dva sa navzájom spájajú ako „jedno alebo druhé“ a tento sa potom uplatní navyše, takže všetky tri zapnuté znamenajú „VIP alebo dôležité udalosti, pri ktorých ešte treba niečo urobiť“. Rovnako ako tie dva zužuje iba vlastné udalosti Annuals: udalosť z vloženého [externého kalendára](#externé-kalendáre) nikdy nemôže niesť úlohu, ktorú by karta videla, takže zostane v zozname, namiesto toho, aby ju vyradil test, ktorý nikdy nemôže splniť.

Ikona a farby odznaku sú pri ostatných odznakoch v časti Rozloženie → Zvýraznenie: prepínač **Úlohy**, použitá ikona MDI (predvolene `mdi:pin`) a samostatné farby pre Zoznam/Časovú os (predvolene červená z témy) - presne tá istá sada ovládacích prvkov, akú majú VIP a Dôležité.

## Externé kalendáre

Nastavenia → Udalosti → **Externé kalendáre** vám umožnia vložiť jednu alebo viac existujúcich entít Home Assistant `calendar.*` (Google, CalDAV, pomocník Local Calendar, kalendár inej integrácie, ...) vedľa vlastných udalostí Annuals na tú istú kartu. Na rozdiel od udalosti Annuals pripadá udalosť z externého kalendára na svoj skutočný dátum - nie na každoročne sa opakujúci „najbližší výskyt“ - a v rámci dňa, o ktorý sa delí s inými udalosťami, sa radí podľa vlastného času (najprv celodenné udalosti, potom udalosti s časom od najskoršej); udalosť Annuals sa radí ako celodenná, pokiaľ to nie je [jednorazová udalosť s časom](../one-time/#čas-dňa).

Vo výbere entít zvoľte ľubovoľný počet kalendárov; udalosti každého z nich v nastavenom okne dní karty (`days_ahead`/`days_past`/`soon_days`, rovnako ako všetko ostatné) sa pritiahnu automaticky - bez kroku importu, bez samostatnej položky a bez vplyvu na vlastné filtre Annuals `types`/`categories`/VIP/Dôležité, ktoré sa na udalosť z kalendára jednoducho nevzťahujú.

Záznam, ktorý pokrýva viac dní - dovolenka v spoločnom rodinnom kalendári, konferencia, školské prázdniny - sa riadi nastavením **Viacdňové udalosti** (Nastavenia → Udalosti), tým istým ako [jednorazová udalosť s dátumom ukončenia](../one-time/#udalosti-na-viac-dní): jeho prvý deň, posledný deň, oba alebo jeden riadok na deň. Každý riadok povie, ktorá časť to je, *Lyžovačka (začiatok)* / *(koniec)* / *(deň 3)*, vo vlastnom jazyku karty. Celodenný záznam sa číta tak, ako ho uvádza Home Assistant, kde je koncom nasledujúce ráno - takže záznam od pondelka do piatka má päť dní, nie šesť - a záznam s časom, ktorý prechádza cez polnoc, počíta dni, ktorých sa naozaj dotkne, pričom čas začiatku si ponechá v prvom riadku a čas konca v poslednom. Obyčajného termínu, ktorý sa začína a končí v jeden deň, sa to netýka.

Ak chcete zobraziť vlastný časový rozsah, miesto alebo popis udalosti z kalendára:

- **Rozloženie Zoznam**: pridajte stĺpec **Čas**, **Miesto** a/alebo **Popis** ([Stĺpce riadku](../card-list/#stĺpce-riadku)) alebo použite tie isté tri prepínače priamo v poli Typ (skupina **Iba externé kalendáre** v časti [Stĺpce riadku](../card-list/#stĺpce-riadku)) - v oboch prípadoch zostanú prázdne pri udalosti, ktorá nič z toho nemá.
- **Rozloženie Časová os**: zapnite **Zobraziť čas** / **Zobraziť miesto** / **Zobraziť popis** (Rozloženie → Časová os → Možnosti) - každé sa pripojí do tej istej záverečnej zátvorky, ktorú už používa **Zobraziť dátum**, napr. „... o 3 dni (15:00–16:00 · Home · Weekly sync)“. Všetky štyri sú nezávislé prepínače; naraz môže byť zapnutá ľubovoľná kombinácia (alebo žiadny).

Ikona udalosti z kalendára pochádza z vlastnej ikony zdrojového kalendára. Farba jej bodu/textu sa riadi vlastnou **farbou kalendára** - každý vložený kalendár má svoju, namiesto toho, aby sa delili o jednu. Jej text „typu“ - všade, kde by ho riadok alebo veta na Časovej osi inak zobrazili - je predvolene vlastný názov zdrojového kalendára, napr. „Team meeting - Family“, tak ako udalosť Annuals zobrazuje „Anna - Birthday“ (prepínačom **Názov kalendára** to vypnite, keď Čas/Miesto/Popis už povedia dosť).

Čas, Miesto a Popis majú každý vlastný riadok v časti **Polia externého kalendára** na záložke Vzhľad, nech pole stojí vo vlastnom stĺpci alebo priamo v stĺpci Typ, takže dlhý popis sa dá zmenšiť bez zmenšenia času nad ním. Všetky tri majú predvolene sekundárnu farbu textu témy. Odlíšiť ich od okolitých polí Annuals zvyčajne stačí na to, aby bol záznam z vloženého kalendára na prvý pohľad rozoznateľný od udalosti Annuals, bez stĺpca, ktorý by to hovoril. Skupina sa objaví iba vtedy, keď je kalendár naozaj vložený.

## Čo je za nami

**Čo je za nami, zmizne** (Nastavenia → Časové obdobie) stiahne dnešnú udalosť z karty, keď uplynie jej čas konca. Termín od 14. do 15. hodiny je o 15:00 preč a ten, ktorý má začiatok, ale nemá koniec, zmizne vo chvíli, keď sa začne. Riadok odíde sám: karta si na danú minútu nastaví časovač a nečaká, kým ju prekreslí niečo iné, takže aj panel, ktorý zostal otvorený, drží krok.

Týka sa to iba udalostí s časom dňa - termínov [externého kalendára](#externé-kalendáre) a udalosti Annuals, ktorá dostala **Čas**. Celodenná udalosť zostáva až do konca dňa ako vždy a rovnako všetko v iný deň. Kým je cez [Navigáciu v kalendári](../card-navigation/#navigácia-v-kalendári) na obrazovke nejaké obdobie, zobrazí sa v oboch prípadoch celé, vrátane minulých dní.

Od začiatku zapnuté. Keď je vypnuté, dnešné udalosti zostávajú do polnoci.
