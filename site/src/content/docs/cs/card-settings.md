---
title: "Co karta zobrazuje"
description: "Formát data, odpočet, svátky z více míst, úkoly a externí kalendáře."
---

## Formát data

**Formát data** (Nastavení → Obecné) určuje, jak [sloupec Datum](../card-list/#sloupce-řádku) zapisuje datum události. Osm možností, každá je v rozbalovacím seznamu uvedena jako skutečné datum, ne jako název, takže vybíráte pohledem na výsledek:

| Možnost | en-US | de |
|---|---|---|
| Krátký (výchozí) | Aug 11 | 11. Aug. |
| Krátký, rok podle potřeby | Aug 11 / Aug 11, 2027 | 11. Aug. / 11. Aug. 2027 |
| Krátký s dnem v týdnu | Wed, Aug 11 | Mi., 11. Aug. |
| Číselný | 8/11 | 11.8. |
| Číselný s rokem | 8/11/2027 | 11.8.2027 |
| Dlouhý | August 11, 2027 | 11. August 2027 |
| Jen den v týdnu | Wednesday | Mittwoch |
| Úplný | Wed, Aug 11, 2027 | Mi., 11. Aug. 2027 |

Pořadí dne a měsíce, oddělovače i zápis měsíců pocházejí z vlastních jazykových dat prohlížeče, takže každý z 18 jazyků má své vlastní zvyklosti, aniž byste cokoli nastavovali. Druhá možnost přidá rok jen u dat mimo aktuální rok – hodí se na kartu s každoročními událostmi, kde je rok jen šum až do té jedné položky, u které není ([jednorázová událost](../one-time/#na-vlastních-kartách-home-assistantu) za dva roky nebo událost, která se právě přehoupla přes nový rok).

Stejné nastavení řídí zástupný symbol `{date}` ve [sloupcích s vlastním textem](../card-list/#sloupce-řádku) a **Zobrazit datum** v [rozvržení Timeline](../card-timeline/), takže se jedna karta čte jednotně. Úplné datum, které se ukáže po klepnutí na odpočet, je z toho záměrně vyňato: jeho úkolem je vypsat den jednoznačně, ať jsou sloupce nastavené jakkoli.

**Psát „Dnes“** (hned pod tím) určuje, zda sloupec Datum v den samotné události napíše místo data „Dnes“. Ve výchozím stavu zapnuto; vypněte pro kartu, která se má číst jako prostý seznam dat.

## Odpočet v týdnech a měsících

**Odpočet** (Nastavení → Obecné) určuje, jak se zapisuje vzdálenost ve dnech. Výchozí **Týdny, měsíce a roky** ponechá dny pro vše, co je blíž než dva týdny – *dnes*, *zítra*, *za 9 dní* – a odtud dál zaokrouhluje na jednotku, která se čte přirozeně: *za 2 týdny* při 14 dnech, *za 8 týdnů* při 55, *za 2 měsíce* při 60, *za 2 roky* při 730. **Dny** znamenají všude *za 47 dní* a *před 120 dny*, což říkala každá karta, než toto nastavení existovalo. Znění je vlastní znění prohlížeče pro jazyk karty, takže *za 3 tygodnie* počítá týdny tak, jak to dělá polština, aniž by karta musela vědět jak. Platí všude, kde karta počítá: ve sloupci Odpočet, v zástupném symbolu `{when}` a ve větě na [časové ose](../card-timeline/).

## Svátky z více míst

Jakmile karta obsahuje svátky z více než jedné země nebo regionu, rozhodují o tom, jak se to čte, tři nastavení na záložce Nastavení → Události.

**Sloučit svátky společné více zemím** složí jeden svátek dodržovaný na více místech do jediného řádku a místa vypíše za názvem. **Formát regionu** zapisuje region jako `US (California)` místo `US (CA)`; země zůstává v obou případech kódem.

![Svátky z pěti států USA na jedné kartě, společné svátky sloučené do jediného řádku](../../../assets/docs/annuals-card-holiday-joined-2.png)

Celostátní svátky ukazují samotnou zemi (`US`), protože tam platí; sloučený řádek uvádí každé místo, ze kterého pochází (`US (Hawaii) · US (Illinois)`).

**Země a regiony** omezují kartu na část toho, co jste importovali. Vybrané všechny znamená žádný filtr, takže později importovaná země se objeví, aniž byste se k nastavení museli vracet. Pamatujte, že celostátní svátky nenesou žádný region, takže výběr samotného `US (California)` ukáže vlastní svátky Kalifornie bez federálních – přidejte `US`, chcete-li je zpět.

### Kdy ke sloučení nedojde

Slučuje se podle **názvu**, takže dvě místa, která týž den nazývají různě, zůstanou oddělená – `Day After Thanksgiving` a `Friday After Thanksgiving` na snímku výše jsou stejný pátek. Od toho jsou [názvy svátků](../holidays/#názvy-svátků-ve-vašem-jazyce): přejmenujte jeden podle druhého a při dalším vykreslení se sloučí.

Mezi zeměmi je to spíš běžný případ než výjimka, protože knihovna `holidays` vede názvy každé země ve vlastních jazycích této země – a není důvod, aby byl španělský nebo francouzský kalendář přeložen také do němčiny. Importujte 15. srpen z Bavorska, Sárska, Španělska, Francie a Itálie a dostanete `Mariä Himmelfahrt`, `Asunción de la Virgen`, `Assomption` a `Ferragosto`: jeden svátek, pět položek, čtyři různé názvy, takže se sloučí jen ty dvě německé.

Dejte jednou těm třem neněmeckým německý název a celá sada se složí do jednoho řádku:

![Jeden svátek dodržovaný na pěti místech ve čtyřech zemích, sloučený do jediného řádku](../../../assets/docs/annuals-card-holiday-joined.png)

Stejný trik pomůže u země, jejíž jazyk knihovna vůbec nepokrývá: ať se importovala pod čímkoli, můžete jí dát název v každém z 18 jazyků a karta použije ten, který odpovídá jejímu vlastnímu nastavení Jazyk.

## Úkoly

Nastavení → Události → **Úkoly** nasměruje kartu na jeden nebo více vašich stávajících seznamů `todo.*`. Každá událost, která má na některém z nich stále otevřenou položku, dostane na ikonu malý odznak se špendlíkem – připomínku, že u ní ještě zbývá něco udělat, přímo tam, kam se už díváte:

![Odznaky úkolů se špendlíkem v rozvrženích Seznam a Timeline](../../../assets/docs/annuals-card-todo-tasks.png)

Nic není třeba propojovat ručně. Která položka patří ke které události, zjistí karta sama:

- **Nejprve termín**, vždy. Položka bez termínu nebo s termínem v jiný den než událost se nikdy nepřiřadí – ať její text říká cokoli.
- **Pak vlastní text položky**, hodnocený podle **celého jména**, **jména**, **typu** a **čísla výročí** události, v tomto pořadí. „Koupit dárek pro Anna Miller“ tedy porazí prosté „Koupit dárek“, které jen náhodou sdílí datum.
- **Shoda bodů se nechává být.** Pokud se položka hodí stejně dobře ke dvěma událostem toho dne, nepřiřadí se k žádné, místo aby se hádalo – odznak se objeví jen tam, kde si je karta skutečně jistá.

To se přirozeně doplňuje s volitelným sledováním úkolů v přiložené [šabloně připomínek](../blueprint/), která už datum a jméno události do každé položky zapisuje – ale ručně psané položky fungují úplně stejně dobře, pokud je termín správný.

**Dokončit z karty** (ve výchozím stavu zapnuto, stejná sekce): kliknutí na ikonu události s odznakem požádá o potvrzení a pak označí všechny otevřené položky této události jako dokončené. Funguje na ikoně řádku v rozvržení Seznam a na ikoně v záhlaví a v rozbaleném seznamu Podrobnosti v [rozvržení Timeline](../card-timeline/). Vypněte ho, má-li být odznak pouhým ukazatelem. Odznak na bodu časové osy Timeline je v obou případech jen k zobrazení, protože kliknutí na bod už otevírá jeho bublinu nápovědy.

![Kliknutí na ikonu události s odznakem, které dokončí její úkol přímo z karty](/annuals/docs/annuals-card-todo-tasks.gif)

**Pouze otevřené úkoly** (Rozvržení → Obecné → **Zobrazit / Skrýt**) mění totéž přiřazování ve filtr: zobrazí se jen události, které mají stále otevřenou položku. Sousední přepínače **Pouze VIP** / **Pouze Important** zužuje, místo aby se k nim přidal – ty dva se mezi sebou spojují jako „kterýkoli“ a tento se pak použije navíc, takže všechny tři zapnuté znamenají „události VIP nebo Important, u kterých ještě zbývá něco udělat“. Stejně jako ty dva zužuje jen vlastní události Annuals: událost vloženého [externího kalendáře](#externí-kalendáře) nikdy nemůže nést úkol, který by karta viděla, takže zůstává v seznamu, místo aby ji odfiltrovala zkouška, kterou by nikdy nemohla projít.

Ikona a barvy odznaku jsou u ostatních odznaků v Rozvržení → Zvýraznění: přepínač **Otevřené úkoly**, použitá ikona MDI (ve výchozím stavu `mdi:pin`) a samostatné barvy pro Seznam/Timeline (ve výchozím stavu červená z motivu) – přesně stejná sada ovládacích prvků, jakou mají VIP a Important.

## Externí kalendáře

Nastavení → Události → **Externí kalendáře** umožňuje vložit do téže karty vedle vlastních událostí Annuals jednu nebo více vašich stávajících entit Home Assistantu `calendar.*` (Google, CalDAV, pomocník Místní kalendář, kalendář jiné integrace, ...). Na rozdíl od události Annuals leží událost externího kalendáře na svém skutečném datu – ne na každoročně se opakujícím „příštím výskytu“ – a v rámci dne, který sdílí s jinými událostmi, se řadí podle vlastního času (nejprve celodenní události, pak časované od nejranější); událost Annuals se řadí, jako by byla celodenní, pokud to není [jednorázová událost s časem](../one-time/#čas-v-rámci-dne).

Ve výběru entit zvolte libovolný počet kalendářů; události každého z nich v nastaveném okně dnů karty (`days_ahead`/`days_past`/`soon_days`, stejně jako u všeho ostatního) se načtou automaticky – žádný krok importu, žádná samostatná položka a žádný vliv na vlastní filtry Annuals `types`/`categories`/VIP/Important, které se události kalendáře prostě netýkají.

Záznam, který pokrývá několik dní – dovolená ve sdíleném rodinném kalendáři, konference, školní prázdniny – se řídí volbou **Vícedenní události** (Nastavení → Události), stejným nastavením jako [jednorázová událost s datem konce](../one-time/#události-které-trvají-několik-dní): první den, poslední den, obojí, nebo řádek na každý den. Každý řádek říká, která část to je, *Ski trip (start)* / *(end)* / *(day 3)*, ve vlastním jazyce karty. Celodenní záznam se čte tak, jak ho hlásí Home Assistant, u něhož je konec až následující ráno – záznam od pondělí do pátku má tedy pět dní, ne šest – a časovaný záznam, který přesahuje půlnoc, počítá dny, kterých se skutečně dotkne, přičemž čas začátku zůstává na prvním řádku a čas konce na posledním. Obyčejné schůzky, která začíná a končí týž den, se to netýká.

Chcete-li zobrazit časové rozmezí, místo nebo popis události kalendáře:

- **Rozvržení Seznam**: přidejte sloupec **Čas**, **Místo** a/nebo **Popis** ([Sloupce řádku](../card-list/#sloupce-řádku)), nebo použijte stejné tři přepínače přímo u pole Typ (skupina **Pouze externí kalendáře** v části [Sloupce řádku](../card-list/#sloupce-řádku)) – v obou případech jsou prázdné u události, která nic z toho nemá.
- **Rozvržení Timeline**: zapněte **Zobrazit čas** / **Zobrazit místo** / **Zobrazit popis** (Rozvržení → Timeline → Možnosti) – každé se připojí do téže koncové závorky, kterou už používá **Zobrazit datum**, např. „... — za 3 dny (15:00–16:00 · Doma · Týdenní porada)“. Všechny čtyři přepínače jsou nezávislé; zapnutá může být libovolná kombinace (nebo žádný).

Ikona události kalendáře pochází z vlastní ikony zdrojového kalendáře. Barva jejího bodu/textu se řídí vlastní **Barvou kalendáře** tohoto konkrétního kalendáře – každý vložený kalendář si drží vlastní barvu, místo aby jednu sdílely. Jejím textem „typu“ – všude tam, kde by ho řádek nebo věta na časové ose jinak ukazovaly – je ve výchozím stavu vlastní název zdrojového kalendáře, např. „Team meeting - Family“, stejně jako událost Annuals ukazuje „Anna - Narozeniny“ (vypněte to přepínačem **Název kalendáře**, jakmile Čas/Místo/Popis už samy říkají dost).

Čas, Místo a Popis mají každé vlastní řádek v části **Pole externího kalendáře** na záložce Vzhled, ať pole stojí ve vlastním sloupci, nebo přímo ve sloupci Typ, takže dlouhý popis lze zmenšit, aniž by se zmenšil čas nad ním. Všechna tři mají ve výchozím stavu sekundární barvu textu motivu. Odlišit je od polí Annuals kolem nich obvykle stačí k tomu, abyste vložený záznam z kalendáře poznali od události Annuals na první pohled, bez sloupce, který by to říkal. Skupina se objeví, až když je nějaký kalendář skutečně vložen.

## Co je za námi

**Co je za námi, zmizí** (Nastavení → Období) sundá dnešní událost z karty, jakmile uplyne čas jejího konce. Schůzka od 14 do 15 je v 15 pryč a ta, která má začátek, ale ne konec, ve chvíli, kdy začíná. Řádek zmizí sám: karta si na tu minutu nastaví časovač, místo aby čekala, až ji překreslí něco jiného, takže i otevřený ovládací panel drží krok.

Týká se to jen událostí s časem – schůzek z [externího kalendáře](#externí-kalendáře) a události Annuals, které byl zadán **Čas**. Celodenní událost zůstává, dokud den neskončí, jako vždy, a stejně tak vše v jiném dni. Když je přes [Navigaci v kalendáři](../card-navigation/#navigace-v-kalendáři) na obrazovce nějaké období, zobrazuje se tak i tak celé, včetně minulých dnů.

Od začátku zapnuto. Je-li vypnuto, zůstávají dnešní události do půlnoci.
