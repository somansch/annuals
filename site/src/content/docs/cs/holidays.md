---
title: "Svátky"
description: "Import svátků a školních prázdnin některé země a názvy ve vašem jazyce."
---

Najděte **položku hubu „Nastavení Annuals“** v **Nastavení → Zařízení a služby → Annuals**, klikněte na **Nastavit** a vyberte **„Import událostí“ → „Svátky“**. Annuals používá pythonovou knihovnu [`holidays`](https://pypi.org/project/holidays/) – už je závislostí této integrace, nestahuje se zvlášť – která pokrývá **více než 250 zemí a území a více než 150 jazyků** pro názvy svátků, takže svátky většiny zemí jsou k dispozici rovnou. Výběr nabízí 249 z nich, které zná vlastní výběr zemí Home Assistantu – Spojené království se objevuje jako `GB` (jeho kód ISO), ne jako alias knihovny `UK`, a Kosovo k dispozici není, protože nemá žádný oficiální dvoupísmenný kód.

Průvodce má tři kroky:

1. **Země** – vyberte z úplného seznamu, který knihovna `holidays` podporuje.
2. **Co pro tuto zemi importovat** – pět voleb:
   - **Které datum**: **skutečné datum** každého svátku, jeho prakticky dodržované **náhradní datum**, nebo obě jako samostatné události. Ve výchozím stavu jen skutečné. Mnoho zemí posouvá svátek, který připadne na víkend, na blízký pracovní den – federální svátek USA připadající na sobotu se drží v předchozí pátek.
   - **Které části vícedenních prázdnin**, u zemí, které je mají – viz [Školní prázdniny](#školní-prázdniny-a-další-vícedenní-prázdniny) níže.
   - **Kraje/provincie**: ponechte prázdné jen pro celostátní svátky; vyberete-li některé, přidají se navíc vlastní svátky těchto regionů.
   - **Kategorie** jako `public`, `bank`, `school` nebo `catholic`. Které se nabízejí, závisí zcela na tom, co poskytují data o svátcích dané země – viz tabulka níže.
   - **Jazyk** názvů svátků, také závislý na zemi.

   Některé kategorie existují jen pro některé regiony – indická *Volitelný (pro ženy)* patří pouze státu Himáčalpradéš, německé školní prázdniny jsou podle spolkových zemí. Vyberete-li je bez některého z těchto regionů, krok to řekne a vyjmenuje regiony, které nějaké mají, místo aby pokračoval a neimportoval nic.
3. **Které svátky** – každý svátek, který z těchto voleb vyplývá, vždy s příštím datem (`Thanksgiving Day - 26.11.2026`), v pořadí, v jakém přicházejí, a se zaškrtávacím políčkem. Importují se jen zaškrtnuté. Je-li vybráno více kategorií, následuje kategorie každého svátku v závorce. Zrušení zaškrtnutí u svátku, který už v Annuals je, ho ponechá beze změny; k odebírání slouží **Odstranit události → Svátky**.

Svátek, který drží celá země, se uloží **jednou**, bez regionu, bez ohledu na to, kolik regionů této země importujete; podle regionů se uchovávají jen svátky, které má region sám pro sebe. Import Kalifornie a Utahu vám tedy dá jeden Thanksgiving a k tomu Cesar Chavez Day pro Kalifornii a Pioneer Day pro Utah.

| Kategorie | Význam |
|---|---|
| Státní | Zákonné celostátní svátky |
| Bankovní | Výslovně bankovní svátky |
| Úřední | Státní a správní úřady mají zavřeno |
| Školní prázdniny | Školní volno/prázdniny (vícedenní, např. letní prázdniny – viz [Školní prázdniny](#školní-prázdniny-a-další-vícedenní-prázdniny)) |
| Volitelný | Volitelné svátky |
| Volitelný (pro ženy) | Volitelné svátky jen pro zaměstnankyně (Indie: Himáčalpradéš – Raksha Bandhan, Karwa Chouth, Bhai Duj) |
| Neoficiální | Dodržované, ale bez opory v zákoně |
| De facto | Prakticky dodržované v celé zemi, bez formálního právního postavení (např. Švýcarsko, Švédsko) |
| Půlden | Půldenní svátek |
| Ozbrojené síly | Svátky a dny týkající se armády |
| Pracovní den | Pracovní den, přestože leží poblíž svátku (napracovávaný den) |
| Katolický / Křesťanský / Protestantský / Pravoslavný / Židovský / Islámský / Hinduistický / Sabejský / Jezídský | Náboženské svátky |
| Albánský / Arménský / Bosenský / Romský / Srbský / Turecký / Vlašský | Svátky etnických a menšinových komunit (většinou z mnohonárodnostního kalendáře Severní Makedonie) |

Které kategorie se pro danou zemi nabízejí, závisí zcela na tom, co poskytují data knihovny `holidays` pro tuto zemi – většina má jen Státní (a případně Bankovní/Školní prázdniny); etnické a menšinové kategorie výše jsou vzácné výjimky jednotlivých zemí.

Když průvodce později spustíte znovu pro stejnou zemi (a region), zaškrtnuté události, které už existují, se aktualizují, místo aby vznikly duplicity. Svátek, který země mezitím přidala, se v seznamu objeví nezaškrtnutý – zaškrtněte ho, chcete-li ho přidat. Výsledek říká, co je co, např. `16 holiday event(s) queued for US (7 new, 9 updated)`. Svátek se páruje podle názvu ve výchozím jazyce samotné knihovny, bez ohledu na velikost písmen – knihovna totiž občas změní v názvu jen velká písmena a nic jiného (takto se mezi dvěma vydáními změnilo pět z deseti nizozemských státních svátků), kvůli čemuž opakovaný import dříve přidal druhou kopii každého z nich. Kde už taková dvojice existuje, první spuštění po aktualizaci na v3.2.0 ponechá zápis s velkými písmeny, přesune na něj všechny názvy svátků, které jste zadali, a druhý odstraní; oba přitom jmenuje v protokolu.

Výběr **několika kategorií najednou vždy vytvořil jednu položku na svátek** tam, kde pokrývají stejné datum – knihovna řadí zákonný svátek zároveň pod *public* i *government*, často v každé pod jiným názvem. Od v3.2.0 to platí i tehdy, když se kategorie importují jedna po druhé, a napříč kategoriemi, které už importované jsou: **public má přednost**. Státní svátek nahradí cokoli jiného, co na jeho datu stojí, import jiné kategorie se přeskočí tam, kde už datum něco pokrývá, a mezi dvěma kategoriemi jinými než public zůstává ta, která byla importována první. Vícedenních školních prázdnin se to netýká a stejně tak ani položky svátku s označením *(observed)*, která je od té doslovné záměrně oddělená.

## Školní prázdniny a další vícedenní prázdniny

![Karta uvádějící začátek a konec školních prázdnin dvou německých spolkových zemí a také začátek a konec vícedenní dovolené](../../../assets/docs/annuals-card-holiday-school-and-vacation.png)

Většina svátků je jediný den. Školní prázdniny ne, a import s nimi zachází jako s prázdninami, kterými jsou. Tři zaškrtávací políčka rozhodují, co dostanete, v libovolné kombinaci:

| Volba | Vytvoří | Výchozí |
|---|---|---|
| **Importovat první den prázdnin** | `Summer Break (start)` | Zapnuto |
| **Importovat poslední den prázdnin** | `Summer Break (end)` | Vypnuto |
| **Importovat každý den prázdnin** | `Summer Break (day 1)` … `(day 45)`, každý jako jedna událost | Vypnuto |

Tyto přípony se překládají do vlastního jazyka Home Assistantu – německý server píše `(Beginn)`, `(Ende)`, `(Tag 3)`. Znění se určí při vytvoření položky, takže pozdější přepnutí jazyka serveru události, které už máte, nepřejmenuje.

Volby se objeví jen u zemí, jejichž data o svátcích takové prázdniny skutečně obsahují – v praxi u hrstky zemí s kategorií **Školní prázdniny**. Vše ostatní se importuje přesně jako dřív.

**První a poslední den se počítají, neberou se z dat.** Školní kalendář uvádí jen školní dny: bavorské podzimní prázdniny 2026 jsou uvedeny jako po 2. listopadu až pá 6. listopadu. Škola však končí v pátek před nimi a začíná v pondělí po nich, takže prázdniny ve skutečnosti trvají od so 31. října do ne 8. listopadu – a právě to se importuje. První den se najde počítáním zpět přes víkend a sousední svátky, poslední den stejným počítáním dopředu. Víkend vychází ze samotné země, nepředpokládá se, že je to sobota a neděle, takže správná data dává i izraelský víkend pátek/sobota. Přibere se i svátek vedle prázdnin: berlínské volno uvedené jako jediný pátek po Nanebevstoupení Páně se importuje jako čt až ne, protože ten čtvrtek je Nanebevstoupení Páně.

**Jeden název může pokrývat několikery prázdniny.** Bavorsko vede své únorové i velikonoční prázdniny jako `Oster-/Frühjahrsferien`; každá německá spolková země vede konec jedněch vánočních prázdnin a začátek dalších jako `Weihnachtsferien`. Prázdniny se proto hledají jako řady po sobě jdoucích dnů, ne podle názvu, a prázdniny přes Nový rok zůstávají jedněmi prázdninami, místo aby se 1. ledna rozdělily. Nerozdělí je ani svátek *uvnitř* prázdnin, i když to není školní den, a proto není uveden – velikonoční prázdniny v Bádensku-Württembersku mají uprostřed Velký pátek, víkend a Velikonoční pondělí. Teprve obyčejný pracovní den mezi nimi z nich udělá dvoje prázdniny.

**Spojené názvy se rozdělí.** Kde dvoje prázdniny sdílejí jeden složený název, dostanou každé svůj vlastní: z `Oster-/Frühjahrsferien` se stane `Osterferien` a `Frühjahrsferien` a v angličtině z `Easter/Spring Break` `Easter Break` a `Spring Break`. Která polovina patří ke kterým prázdninám, se rozhoduje podle svátků, které prázdniny skutečně obsahují, nikdy podle pořadí, v jakém jsou poloviny zapsány – Bavorsko píše Velikonoce první, ale velikonoční jsou jeho *pozdější* prázdniny a jarní ty únorové. Prázdniny, které neobsahují vůbec žádný svátek, dostanou polovinu, kterou žádný svátek nikam neukotvuje; proto vyjdou únorové prázdniny v Bavorsku i březnové v Hamburku jako `Frühjahrsferien`. Kde jazyk tvoří složeninu opačně – ukrajinština a thajština dávají společné slovo první a lomítkem dělí konec – ponechá se název celý, místo aby se rozdělil špatně. Prázdniny, které takto nelze odlišit, si ponechají spojený název s číslem `(2)`, `(3)`.

Snímek obrazovky výše je jedna karta, která to vše ukazuje najednou – školní prázdniny Bavorska a Bádenska-Württemberska importované se zaškrtnutým **prvním dnem** a **posledním dnem**, k tomu vícedenní dovolená ([Události, které trvají několik dní](../one-time/#události-které-trvají-několik-dní)) a u *Vacation* obyčejná jednodenní jednorázová událost, která žádnou příponu nenese, protože není co rozlišovat. Dvě podrobnosti stojí za zmínku:

- **Obě spolkové země se liší tam, kde se skutečně liší.** Jejich podzimní prázdniny začínají s týdenním odstupem (24. října a 31. října) a vánoční s odstupem jednoho dne (23. prosince a 24. prosince), takže zůstávají samostatnými řádky. Oboje vánoční prázdniny však *končí* stejnou neděli a se zapnutou volbou *Sloučit svátky společné více zemím* uvádí tento jeden řádek obě místa: `DE (Baden-Württemberg) · DE (Bayern)`. Slučuje se podle jednotlivých částí prázdnin, ne podle celých prázdnin.
- **Každé datum je vypočítané, žádné není uvedené.** So 24. října, so 31. října, ne 1. listopadu, ne 8. listopadu – samé víkendové dny, žádný z nich není školní den a žádný není v databázi svátků. Jsou to dny, kdy škola skutečně končí a kdy volno skutečně končí.

> **Poznámka:** Pokud jste školní prázdniny importovali v dřívější verzi, importujte stejnou zemi a region znovu: tyto položky se aktualizují na místě a přesunou se z prvního uvedeného školního dne na den, kdy škola skutečně končí. Nic se nezdvojí a nic není třeba předem odstraňovat.

## Názvy svátků ve vašem jazyce

Každý importovaný svátek si ponechává název, pod kterým byl importován. Kde knihovna `holidays` nemá překlad pro váš jazyk – nebo kde prostě chcete jiné znění – klikněte u daného svátku na **Nastavit** a vyberte **Název a překlady**: zvolte jazyk, napište název, hotovo. Upravit lze i importovaný název, takže z `Assumption Day` se může stát `Assumption of Mary`.

Burzovní den tam má dvě pole, jedno pro každé znění: svůj **Název**, stav trhu (`European Central Bank closed`), předvyplněný tak, jak ho Annuals formuluje v jazyce, který jste vybrali, a svůj **Důvod**, svátek, na který připadá (`New Year's Day`). Karta ukazuje obojí v jazyce toho, kdo se dívá, pokud jste ho v něm napsali.

Tyto názvy lze přenášet tam a zpět ve vlastním CSV, odděleném od exportu událostí: **Nastavit → Překlady svátků**. Objeví se v něm jen svátky, kterým jste název skutečně dali. Jeho sloupce jsou `country,subdivision,category,holiday_key,observed,language,name,status` – u burzovního dne je `name` jeho důvod a `status` jeho vlastní název, u svátku zůstává `status` prázdný. Soubor z doby, kdy `status` ještě neexistoval, se importuje tak jako vždy.

Dáte-li verzím téhož svátku z několika zemí stejný název, může je karta také sloučit do jediného řádku – viz [Svátky z více míst](../card-settings/#svátky-z-více-míst).
