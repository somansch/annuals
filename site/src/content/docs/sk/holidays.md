---
title: "Štátne sviatky"
description: "Import sviatkov krajiny, školských prázdnin a názvov vo vašom jazyku."
---

Nájdite **centrálnu položku „Nastavenia Annuals“** v časti **Nastavenia → Zariadenia a služby → Annuals**, kliknite na **Konfigurovať** a vyberte **„Importovať udalosti“ → „Sviatky“**. Annuals používa knižnicu Pythonu [`holidays`](https://pypi.org/project/holidays/) - tá je už závislosťou tejto integrácie, nie samostatným stiahnutím - ktorá pokrýva **viac ako 250 krajín a území a viac ako 150 jazykov** názvov sviatkov, takže sviatky väčšiny krajín sú k dispozícii hneď. Výber ponúka 249 z nich, ktoré pozná vlastný výber krajín Home Assistant - Spojené kráľovstvo sa uvádza ako `GB` (svojím kódom ISO), nie pod aliasom knižnice `UK`, a Kosovo nie je dostupné, pretože vôbec nemá oficiálny dvojpísmenový kód.

Sprievodca má tri kroky:

1. **Krajina** - vyberte z úplného zoznamu, ktorý knižnica `holidays` podporuje.
2. **Čo pre túto krajinu importovať** - päť volieb:
   - **Ktorý dátum**: **skutočný dátum** každého sviatku, jeho **náhradný dátum**, keď sa voľno naozaj drží, alebo oba ako samostatné udalosti. Predvolene iba skutočný. Mnohé krajiny presúvajú sviatok, ktorý pripadne na víkend, na blízky pracovný deň - federálny sviatok USA v sobotu sa drží v predchádzajúci piatok.
   - **Ktoré časti viacdňových prázdnin**, pri krajinách, ktoré ich majú - pozri [Školské prázdniny](#školské-prázdniny-a-iné-viacdňové-prázdniny) nižšie.
   - **Územné jednotky** (kraje/štáty): nechajte prázdne, ak chcete iba celoštátne sviatky; výber niektorých pridá navyše vlastné sviatky týchto regiónov.
   - **Kategórie** ako `public`, `bank`, `school` alebo `catholic`. Ktoré sa ponúkajú, závisí výlučne od toho, čo údaje o sviatkoch danej krajiny obsahujú - pozri tabuľku nižšie.
   - **Jazyk** názvov sviatkov, tiež závislý od krajiny.

   Niektoré kategórie existujú iba pre niektoré regióny - indický *Nepovinný sviatok (pre ženy)* patrí iba Himáčalpradéšu, školské prázdniny Nemecka sa líšia podľa spolkovej krajiny. Ak ich vyberiete bez niektorého z týchto regiónov, krok to povie a vymenuje regióny, ktoré nejaké majú, namiesto toho, aby pokračoval a nič neimportoval.
3. **Ktoré sviatky** - každý sviatok, ktorý z týchto volieb vyplýva, s najbližším dátumom (`Thanksgiving Day - 26.11.2026`), v poradí, v akom prídu, a so začiarkavacím políčkom. Importujú sa iba začiarknuté. Ak je vybraných viac kategórií, kategória každého sviatku nasleduje v zátvorke. Zrušenie začiarknutia sviatku, ktorý už v Annuals je, ho ponechá bez zmeny; na odstránenie slúži **Odstrániť udalosti → Sviatky**.

Sviatok, ktorý slávi celá krajina, sa uloží **raz**, bez regiónu, nech importujete koľkokoľvek regiónov tejto krajiny; podľa regiónov sa vedú iba sviatky, ktoré má región sám pre seba. Import Kalifornie a Utahu vám teda dá jeden Thanksgiving plus Cesar Chavez Day pre Kaliforniu a Pioneer Day pre Utah.

| Kategória | Význam |
|---|---|
| Štátny sviatok | Zákonom stanovené celoštátne sviatky |
| Bankový sviatok | Osobitne sviatky bánk |
| Vládny sviatok | Zatvorené vládne/správne úrady |
| Školské prázdniny | Školské sviatky/prázdniny (viacdňové, napr. letné prázdniny - pozri [Školské prázdniny](#školské-prázdniny-a-iné-viacdňové-prázdniny)) |
| Nepovinný sviatok | Nepovinné/voliteľné sviatky |
| Nepovinný sviatok (pre ženy) | Nepovinné sviatky iba pre zamestnankyne (India: Himáčalpradéš - Raksha Bandhan, Karwa Chouth, Bhai Duj) |
| Neoficiálny sviatok | Slávi sa, ale nie je stanovený zákonom |
| De facto | V praxi sa drží v celej krajine bez formálneho právneho postavenia (napr. Švajčiarsko, Švédsko) |
| Pol dňa voľna | Poldenný sviatok |
| Ozbrojené sily | Vojenské pamätné dni |
| Pracovný deň | Pracovný deň napriek tomu, že je blízko sviatku (nadpracovanie) |
| Katolícky / Kresťanský / Protestantský / Pravoslávny / Židovský / Islamský / Hinduistický / Sabiánsky / Jazídsky | Náboženské sviatky |
| Albánsky / Arménsky / Bosniacky / Rómsky / Srbský / Turecký / Valašský | Sviatky etnických/menšinových spoločenstiev (väčšinou mnohonárodnostný kalendár Severného Macedónska) |

Ktoré kategórie sa pre danú krajinu ponúkajú, závisí výlučne od toho, čo o nej obsahujú údaje knižnice `holidays` - väčšina má iba Štátny sviatok (a prípadne Bankový sviatok/Školské prázdniny); etnické a menšinové kategórie vyššie sú zriedkavé výnimky jednotlivých krajín.

Neskoršie opätovné spustenie sprievodcu pre tú istú krajinu (a územnú jednotku) aktualizuje začiarknuté udalosti, ktoré už existujú, namiesto vytvárania duplikátov. Sviatok, ktorý krajina medzičasom pridala, sa v zozname ukáže nezačiarknutý - začiarknutím ho pridáte. Výsledok povie, čo je čo, napr. `16 holiday event(s) queued for US (7 new, 9 updated)`. Sviatok sa priraďuje podľa názvu vo vlastnom predvolenom jazyku knižnice bez ohľadu na veľkosť písmen - knižnica občas zmení veľké písmená názvu a nič iné (medzi dvoma vydaniami sa tak zmenilo päť z desiatich holandských štátnych sviatkov), čo pri opätovnom importe kedysi pridalo druhú kópiu každého z nich. Ak takáto dvojica už existuje, prvé spustenie po aktualizácii na v3.2.0 ponechá podobu s veľkými písmenami, presunie na ňu názvy sviatkov, ktoré ste napísali, a druhú odstráni, pričom obe uvedie v denníku.

Výber **viacerých kategórií naraz vždy vytvoril jednu položku na sviatok** tam, kde pokrývajú ten istý dátum - knižnica zaraďuje zákonný sviatok pod *public* aj *government*, v každej často pod iným názvom. Od v3.2.0 to platí aj vtedy, keď sa kategórie importujú jedna po druhej, a naprieč už importovanými kategóriami: **public vyhráva**. Štátny sviatok nahradí čokoľvek iné, čo stojí na jeho dátume, import inej kategórie sa preskočí tam, kde už dátum niečo pokrýva, a medzi dvoma kategóriami inými než public zostane tá, ktorá bola importovaná prvá. Viacdňových školských prázdnin sa to netýka a ani položky sviatku s označením *(observed)*, ktorá je zámerne oddelená od tej skutočnej.

## Školské prázdniny a iné viacdňové prázdniny

![Karta uvádzajúca začiatok a koniec školských prázdnin dvoch nemeckých spolkových krajín a začiatok a koniec viacdňovej dovolenky](../../../assets/docs/annuals-card-holiday-school-and-vacation.png)

Väčšina sviatkov má jediný deň. Školské prázdniny nie a import s nimi zaobchádza ako s prázdninami, ktorými sú. O tom, čo dostanete, rozhodujú tri začiarkavacie políčka v ľubovoľnej kombinácii:

| Možnosť | Vytvorí | Predvolené |
|---|---|---|
| **Importovať prvý deň prázdnin** | `Summer Break (start)` | Zapnuté |
| **Importovať posledný deň prázdnin** | `Summer Break (end)` | Vypnuté |
| **Importovať každý deň prázdnin** | `Summer Break (day 1)` … `(day 45)`, po jednej udalosti | Vypnuté |

Tieto prípony sa prekladajú do vlastného jazyka Home Assistant - nemecký server píše `(Beginn)`, `(Ende)`, `(Tag 3)`. Znenie sa určí pri vytvorení položky, takže neskoršia zmena jazyka servera nepremenuje udalosti, ktoré už máte.

Tieto možnosti sa objavia iba pri krajinách, ktorých údaje o sviatkoch takéto prázdniny naozaj obsahujú - v praxi pri tých niekoľkých s kategóriou **Školské prázdniny**. Všetko ostatné sa importuje presne ako doteraz.

**Prvý a posledný deň sa počítajú, nepreberajú sa z údajov.** Školský kalendár uvádza iba školské dni: jesenné prázdniny 2026 v Bavorsku sú uvedené od pondelka 2. novembra do piatka 6. novembra. Škola sa však končí už v predchádzajúci piatok a začína sa v nasledujúci pondelok, takže prázdniny v skutočnosti trvajú od soboty 31. októbra do nedele 8. novembra - a to sa aj importuje. Prvý deň sa nájde počítaním dozadu cez víkend a priľahlé štátne sviatky, posledný deň rovnako počítaním dopredu. Víkend sa berie zo samotnej krajiny a nepredpokladá sa, že je to sobota a nedeľa, takže aj izraelský víkend piatok/sobota dá správne dátumy. Pritiahne sa aj štátny sviatok vedľa prázdnin: berlínske prázdniny uvedené ako jediný piatok po Nanebovstúpení Pána sa importujú od štvrtka do nedele, pretože ten štvrtok je Nanebovstúpenie Pána.

**Jeden názov môže pokrývať viac prázdnin.** Bavorsko vedie februárové aj veľkonočné prázdniny ako `Oster-/Frühjahrsferien`; každá nemecká spolková krajina vedie koniec jedných vianočných prázdnin a začiatok ďalších ako `Weihnachtsferien`. Prázdniny sa preto hľadajú ako súvislé rady po sebe idúcich dní, nie podľa názvu, a prázdniny, ktoré prechádzajú cez Nový rok, zostanú jedinými prázdninami a nerozdelia sa 1. januárom. Nerozdelí ich ani štátny sviatok *vnútri* prázdnin, hoci to nie je školský deň, a preto nie je uvedený - veľkonočné prázdniny Bádenska-Württemberska majú uprostred Veľký piatok, víkend a Veľkonočný pondelok. Až obyčajný pracovný deň medzi nimi z nich urobí dvoje prázdnin.

**Spojené názvy sa rozdelia.** Ak dvoje prázdnin zdieľa jeden zložený názov, každé dostanú vlastný: z `Oster-/Frühjahrsferien` sa stane `Osterferien` a `Frühjahrsferien` a v angličtine z `Easter/Spring Break` sa stane `Easter Break` a `Spring Break`. O tom, ktorá polovica patrí ku ktorým prázdninám, rozhodujú štátne sviatky, ktoré prázdniny naozaj obsahujú, nikdy nie poradie, v akom sú polovice napísané - Bavorsko píše Veľkú noc ako prvú, ale veľkonočné sú jeho *neskoršie* prázdniny a februárové sú jarné. Prázdniny bez akéhokoľvek štátneho sviatku dostanú polovicu, ktorú nikde neukotvuje žiadny sviatok; tak sa februárové prázdniny Bavorska aj marcové prázdniny Hamburgu stanú `Frühjahrsferien`. Ak jazyk skladá názov opačne - ukrajinčina a thajčina dávajú spoločné slovo na začiatok a lomkou delia koniec - názov zostane celý, namiesto toho, aby sa rozdelil nesprávne. Prázdniny, ktoré sa takto nedajú rozlíšiť, si ponechajú spojený názov s číslom `(2)`, `(3)`.

Snímka obrazovky vyššie je jedna karta, ktorá toto všetko ukazuje naraz - školské prázdniny Bavorska a Bádenska-Württemberska importované so začiarknutým **prvým dňom** a **posledným dňom**, k tomu viacdňová dovolenka ([Udalosti na viac dní](../one-time/#udalosti-na-viac-dní)) a pri *Vacation* obyčajná jednodňová jednorazová udalosť, ktorá nemá príponu, pretože niet čo rozlišovať. Dva detaily stoja za zmienku:

- **Tieto dve spolkové krajiny sa líšia tam, kde sa naozaj líšia.** Ich jesenné prázdniny sa začínajú s odstupom týždňa (24. októbra a 31. októbra) a vianočné s odstupom dňa (23. decembra a 24. decembra), takže tie zostávajú samostatnými riadkami. Oboje vianočné prázdniny sa však *končia* v tú istú nedeľu a so zapnutou voľbou *Zlúčiť sviatky spoločné pre viac krajín* tento jeden riadok uvádza obe miesta: `DE (Baden-Württemberg) · DE (Bayern)`. Zlučuje sa po častiach prázdnin, nie po celých prázdninách.
- **Každý dátum je vypočítaný, žiadny nie je uvedený.** Sobota 24. októbra, sobota 31. októbra, nedeľa 1. novembra, nedeľa 8. novembra - samé víkendové dni, žiadny z nich nie je školský deň a žiadny nie je v databáze sviatkov. Sú to dni, keď sa škola naozaj končí a začína.

> **Poznámka:** Ak ste školské prázdniny importovali v staršej verzii, znova importujte tú istú krajinu a región: tieto položky sa aktualizujú na mieste a presunú sa z prvého uvedeného školského dňa na deň, keď sa škola naozaj končí. Nič sa nezduplikuje a nič netreba vopred odstraňovať.

## Názvy sviatkov vo vašom jazyku

Každý importovaný sviatok si ponecháva názov, pod ktorým bol importovaný. Ak knižnica `holidays` nemá preklad do vášho jazyka - alebo jednoducho chcete iné znenie - otvorte pri sviatku **Konfigurovať** a vyberte **Názov a preklady**: zvoľte jazyk, napíšte názov, hotovo. Upraviť sa dá aj importovaný názov, takže z `Assumption Day` sa môže stať `Assumption of Mary`.

Burzový deň tam má dve polia, jedno pre každé znenie: svoj **Názov**, stav trhu (`European Central Bank closed`), predvyplnený tým, ako ho Annuals formuluje vo vybranom jazyku, a svoj **Dôvod**, sviatok, na ktorý pripadá (`New Year's Day`). Karta zobrazuje oboje v jazyku používateľa, pokiaľ ste ho v ňom napísali.

Tieto názvy majú vlastné CSV na export a import, oddelené od exportu udalostí: **Konfigurovať → Preklady sviatkov**. Nachádzajú sa v ňom iba sviatky, ktorým ste naozaj dali názov. Jeho stĺpce sú `country,subdivision,category,holiday_key,observed,language,name,status` - pri burzovom dni je `name` jeho dôvod a `status` jeho vlastný názov, pri sviatku zostáva `status` prázdny. Súbor z času, keď `status` ešte neexistoval, sa importuje tak ako vždy.

Ak dáte verziám jedného sviatku z viacerých krajín rovnaký názov, karta ich môže zbaliť do jediného riadka - pozri [Sviatky z viacerých miest](../card-settings/#sviatky-z-viacerých-miest).
