---
title: "Vizuální editor"
description: "Jak je editor uspořádán a proč vždy ukazuje jen svou část."
---

![Vizuální editor karty Annuals](../../../assets/docs/annuals-card-editor.png)

Editor je rozdělen do dvou panelů. **Nastavení** obsahuje to, co karta zobrazuje – **Obecné** (název, jazyk, formát data), **Události** (které typy zahrnout, svátky, úkoly, externí kalendáře) a **Období** (dny dopředu, dny zpět, práh „brzy“). **Rozvržení** obsahuje to, jak karta vypadá – **Obecné** (seznam nebo časová osa a filtry událostí), **Zobrazení seznamu** (sloupce řádku, oddělovače, akce při klepnutí), **Timeline**, **Vzhled** (jeden blok na prvek: jeho barva, písmo, styl), **Zvýraznění** (odznaky a barvy jednotlivých stavů) a **Pozadí karty**.

To je spousta nastavení a formulář, který by je vypsal všechna najednou, by byl nepoužitelný. Editor proto ukazuje jen to, co vaše karta může skutečně využít, a nic jiného. Na záložkách **Vzhled** a **Zvýraznění** se navíc každý blok sbalí do jediného řádku: záložka vypisuje, co lze nastavit, a kliknutím na řádek ho otevřete – barvu a písmo prvku na záložce Vzhled, barvy typu události nebo vloženého kalendáře níže na téže záložce, ikonu a barvy odznaku nebo vlastní barvy stavu na záložce Zvýraznění. Otevřením jednoho se předchozí zavře. Přepínače na takovém řádku fungují dál jako přepínače, takže odznak se stále zapíná a umísťuje z řádku, který ho jmenuje. Ovládací prvek se objeví, když platí jedna ze dvou věcí:

- **Data existují.** Nastavení Čas, Místo a Popis čekají, dokud není vložen [externí kalendář](../card-settings/#externí-kalendáře); filtr a odznak úkolů čekají na [seznam úkolů](../card-settings/#úkoly); nastavení svátků čekají, dokud nejsou svátky mezi vybranými typy událostí, a každý typ události dostane vlastní blok jen tehdy, když je tento typ vybrán.
- **Funkce je zapnutá.** Pole s barvou se objeví, jakmile je zapnut její vlastní přepínač; blok Barevný proužek se objeví, jakmile je tento sloupec v řádku; tři řádky bloku data se objeví se sloupcem Blok data; každé nastavení jen pro seznam zmizí v rozvržení Timeline a naopak; a celý panel Timeline se sbalí do jednořádkové poznámky, dokud je karta v rozvržení seznamu.

Dvě pravidla brání tomu, aby se skrylo něco, co ještě potřebujete. **Vše, co jste skutečně nastavili, zůstává viditelné**, i když jeho zdroj zmizí – odeberte seznam úkolů a nastavení úkolů, která jste provedli, tam stále jsou, připravená na další. A `{placeholder}` uvnitř [sloupce Vlastní text](../card-list/#sloupce-řádku) se počítá jako použití daného pole, takže `{name} turns {occurrence}` ponechá položky Jméno a Výročí v seznamu na záložce Vzhled.

Každý řádek nese **„i“** s větou o tom, co dělá, takže nic nezávisí na hádání podle samotného popisku.

## Kde co najít

| Kde v editoru | Popsáno v |
| --- | --- |
| Nastavení → **Obecné** | Název karty, sekce **Tlačítka** pro [plus a tužku s košem v řádku](../card-navigation/#přidávání-úpravy-a-mazání-z-karty), pak **Text a formát**: [řádek „žádné události“](../card/), [Formát data](../card-settings/#formát-data), Jazyk a Odpočet |
| Nastavení → **Události** | [Svátky z více míst](../card-settings/#svátky-z-více-míst), [Úkoly](../card-settings/#úkoly), [Externí kalendáře](../card-settings/#externí-kalendáře) |
| Nastavení → **Období** | [**Co je za námi, zmizí**](../card-settings/#co-je-za-námi), dny dopředu, dny zpět a práh „brzy“ – jeden přepínač a tři prostá číselná pole; se zapnutou [Navigací v kalendáři](../card-navigation/#navigace-v-kalendáři) určují seznam, se kterým se karta otevře, a období, ke kterému nalistujete, ignoruje vše kromě prahu |
| Rozvržení → **Obecné** | Přepínač rozvržení a filtry VIP / Important / otevřených úkolů |
| Rozvržení → **Zobrazení seznamu** | [Navigace v kalendáři](../card-navigation/#navigace-v-kalendáři), [Sloupce řádku](../card-list/#sloupce-řádku), [Oddělovače dnů, týdnů a měsíců](../card-list/#oddělovače-dnů-týdnů-a-měsíců), [Chování řádku při kliknutí/klepnutí](../card-list/#chování-řádku-při-kliknutíklepnutí) a sbalení i *Minimální* v části [Velikost karty](../card/#velikost-karty) |
| Rozvržení → **Timeline** | [Rozvržení Timeline](../card-timeline/) |
| Rozvržení → **Vzhled** a **Zvýraznění** | [Barvy řádků](../card-design/#barvy-řádků), [Animace ikon](../card-design/#animace-ikon) – a jejich prostřednictvím vlastní barva a písmo každého prvku, plus blok **Tlačítka** pro [velikost, ikonu a barvu tří tlačítek](../card-navigation/#přidávání-úpravy-a-mazání-z-karty) |
| Rozvržení → **Pozadí karty** | Barva, obrázek, jeho přizpůsobení velikosti a krytí, vše za jedním přepínačem |
