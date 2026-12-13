---
title: "Barvy a animace"
description: "Barvy podle prvku, typu události a stavu a animace ikon."
---

## Barvy řádků

Bez jakéhokoli nastavení říká barva řádku, jak blízko je jeho událost: obyčejné řádky mají barvu **Akcent**, dnešní řádky **Dnes** a několik nejbližších dnů **Brzy**. Vše níže je řetěz, v němž každý krok přepisuje ten předchozí, takže můžete jít tak daleko, jak chcete, a zastavit se:

1. **Vlastní výchozí hodnoty karty** – v čem se vykresluje karta, na kterou jste nesáhli.
2. **Vzhled** – barva každého prvku v řádku (Rozvržení → Vzhled): blok Ikona, Barevný proužek, jméno, typ, odpočet a tak dále. Co nastavíte zde, platí pro každý řádek.
3. **Typy událostí** – zapněte **Formátovat řádky podle typu události** (Rozvržení → Vzhled) a každý typ přepíše Vzhled pro své vlastní řádky.
4. **Stav události** – bloky **Minulé události**, **Dnes** a **Brzy** (Rozvržení → Zvýraznění) přepisují obojí, pro řádky v daném stavu.

**Formátovat řádky podle typu události** dá každému typu události – a každému [vloženému kalendáři](../card-settings/#externí-kalendáře), který patří ke svému kalendáři, ne ke společnému typu – vlastní blok, sbalený do řádku, který ho jmenuje. V rozvržení Seznam nese každý blok čtyři nastavení, každé za vlastním přepínačem – **Ikona**, **Barevný proužek** a **Celý řádek**, které blok uvozují, každý s **i**, jež říká, co obarvuje, a každý otevírá vlastní řádek s barvou hned pod sebou – takže blok zůstává tak krátký, jak málo toho skutečně používáte:

| Nastavení | Obarvuje |
| --- | --- |
| **Barva celého řádku** | text řádku, jeho ikonu a barevný proužek společně |
| **Barva barevného proužku** | jen sloupec [Barevný proužek](../card-list/#sloupce-řádku) – uvedeno, dokud se tento sloupec používá |
| **Barva ikony** | jen úvodní ikonu řádku |
| **Animace ikony** | ikony daného typu – Pulzování, Poskakování, Třesení, Otáčení nebo Blikání |

Rozvržení Timeline nemá řádek, který by se dal podbarvit, ani proužek k obarvení, takže jeho bloky nesou **Barvu textu položky** (věta v záhlaví a řádek události v seznamu Podrobnosti), **Barvu ikony** (bod a symboly v záhlaví a v seznamu Podrobnosti) a stejnou **Animaci ikony**.

Každé pole s barvou je ve výchozím stavu prázdné, což znamená „vlastní barva tohoto typu“ – ta, kterou Timeline kreslí své body – a vzorek u každého pole tuto barvu ukazuje, takže i nedotčený řádek už ukazuje, jak se vykreslí. Každý vložený kalendář začíná na barvě, kterou pro danou entitu kalendáře ukládá sám Home Assistant, takže dva kalendáře rozeznáte dřív, než cokoli nastavíte.

**Stav události** (Rozvržení → Zvýraznění) má poslední slovo. Tři bloky – **Minulé události**, **Dnes**, **Brzy** – každý s **Barvou pozadí** (podbarvení celého řádku), **Barvou celého textu**, **Barvou barevného proužku**, **Barvou ikony** a **Animací ikony**. Každé z posledních čtyř má prostý přepínač zapnuto/vypnuto: je-li vypnutý, nastavení se sbalí a řádek převezme to, co platilo před ním – barvu typu události, kde je zapnuto *Formátovat řádky podle typu události*, výchozí hodnotu ze záložky Vzhled, kde ne. Dnes a Brzy začínají s přepsanými barvami, a proto vynikají; Minulé události nepřepisují nic a žádný stav nezačíná s animací, protože každá animace začíná na *Žádná* a otevřené pole, které nic nemění, je jen řádek, který překáží. Timeline má stejné bloky bez *Barvy pozadí* a *Barvy barevného proužku* – nemá ani jedno.

## Animace ikon

Ikona může nést opakující se animaci – **Pulzování**, **Poskakování**, **Třesení**, **Otáčení** nebo **Blikání** – a řídí se stejným řetězem jako barvy, takže můžete nastavit jednu pro celou kartu a pak ji přepsat tam, kde na tom záleží:

1. **Rozvržení → Vzhled → Ikona → Animace** nastaví jednu animaci pro každou ikonu na kartě.
2. Každý **typ události** ji může přepsat na vlastním řádku *Animace ikony* v části [Formátovat řádky podle typu události](#barvy-řádků) – stejně jako každý [vložený kalendář](../card-settings/#externí-kalendáře) na stejném řádku.
3. Každý **stav události** může přepsat obojí na vlastním řádku *Animace ikony* v Rozvržení → Zvýraznění.

Vše platí v rozvržení Seznam i Timeline. Každý krok začíná na *Žádná*, takže se nic nehýbe, dokud o to nepožádáte – hodí se to, aby dnešní nebo nadcházející události na první pohled vynikly:

![Pulzující animace ikony u nadcházejícího svátku](/annuals/docs/holiday_small_animated.gif)

## Příklad

Vše, co karta kreslí, lze nastavit v jejím editoru, prvek po prvku: barvy jména, typu, odznaku, data a ikony v řádku, velikosti jejich písma a styly tučné/kurzíva/podtržené/velká písmena, podbarvení pro minulé, dnešní a brzké, vlastní pozadí karty, ze kterých sloupců se řádek skládá a v jakém pořadí, a totéž znovu pro Timeline, Diář a minimální řádek. Bez YAML, bez card-mod, bez CSS – a co karta nenastavuje, řídí se vaším motivem Home Assistantu, takže karta, na kterou jste nesáhli, sama zapadne.

![Pět podob zcela přetvořených v editoru – seznam, diář, minimální řádek, Timeline a kompaktní řádek, každá s vlastními barvami, písmy, odznaky a zvýrazněním – s animovanými ikonami událostí](/annuals/docs/annuals-card-presets-custom.gif)

Pět podob, stejné události, společná jsou jen data. Chcete-li obléknout celý ovládací panel najednou místo kartu po kartě, je každé z těchto nastavení také [proměnnou CSS](../card-css/).
