---
title: "Kolory i animacje"
description: "Kolory według elementu, typu wydarzenia i statusu oraz animacje ikon."
---

## Kolory wierszy

Bez żadnych zmian kolor wiersza mówi, jak blisko jest jego wydarzenie: zwykłe wiersze mają kolor **Akcent**, dzisiejsze **Dzisiaj**, a najbliższe dni **Wkrótce**. Wszystko poniżej to łańcuch, w którym każdy krok nadpisuje poprzedni, więc możesz dojść tak daleko, jak chcesz, i tam się zatrzymać:

1. **Wartości domyślne karty** – w nich rysowana jest karta, której nie zmieniano.
2. **Wygląd** – kolor każdego elementu wiersza (Układ → Wygląd): blok Ikona, Pasek akcentu, nazwa, typ, odliczanie i tak dalej. Ustawiony tutaj, dotyczy każdego wiersza.
3. **Typy wydarzeń** – włącz **Formatuj wiersze według typu wydarzenia** (Układ → Wygląd), a każdy typ nadpisze Wygląd dla własnych wierszy.
4. **Status wydarzenia** – bloki **Minione wydarzenia**, **Dzisiaj** i **Wkrótce** (Układ → Wyróżnienie) nadpisują oba, dla wierszy w tym stanie.

**Formatuj wiersze według typu wydarzenia** daje każdemu typowi wydarzenia – i każdemu [osadzonemu kalendarzowi](../card-settings/#kalendarze-zewnętrzne), którego wydarzenia należą do niego, a nie do wspólnego typu – własny blok, zwinięty do wiersza z jego nazwą. W układzie Lista każdy blok ma cztery ustawienia, każde za własnym przełącznikiem – **Ikona**, **Pasek akcentu** i **Cały wiersz**, które otwierają blok, każdy z **i** mówiącym, co koloruje, i każdy z własnym wierszem koloru pojawiającym się bezpośrednio pod nim – więc blok jest tak krótki, jak to, czego rzeczywiście używasz:

| Ustawienie | Koloruje |
| --- | --- |
| **Kolor całego wiersza** | tekst wiersza, jego ikonę i pasek akcentu razem |
| **Kolor paska akcentu** | tylko kolumnę [Pasek akcentu](../card-list/#kolumny-wiersza) – na liście, gdy ta kolumna jest w użyciu |
| **Kolor ikony** | tylko ikonę na początku wiersza |
| **Animacja ikony** | ikony tego typu – Pulsowanie, Odbijanie, Trzęsienie, Obracanie lub Miganie |

Układ Timeline nie ma wiersza do zabarwienia ani paska do pokolorowania, więc jego bloki mają **Kolor tekstu wpisu** (zdanie w nagłówku i wiersz wydarzenia na liście Szczegóły), **Kolor ikony** (punkt oraz symbole w nagłówku i na liście Szczegóły) i tę samą **Animację ikony**.

Każde pole koloru jest domyślnie puste, co oznacza „własny kolor tego typu” – ten, w którym Timeline rysuje jego punkty – a próbka przy każdym polu pokazuje ten kolor, więc już niezmieniony wiersz pokazuje, jak będzie wyglądał. Każdy osadzony kalendarz zaczyna od koloru, który sam Home Assistant przechowuje dla tej encji kalendarza, więc dwa kalendarze da się odróżnić, zanim cokolwiek skonfigurujesz.

**Status wydarzenia** (Układ → Wyróżnienie) ma ostatnie słowo. Trzy bloki – **Minione wydarzenia**, **Dzisiaj**, **Wkrótce** – każdy z opcjami **Kolor tła** (zabarwienie całego wiersza), **Kolor całego tekstu**, **Kolor paska akcentu**, **Kolor ikony** i **Animacja ikony**. Każda z czterech ostatnich ma zwykły przełącznik: wyłączona zwija się, a wiersz przyjmuje to, co obowiązywało wcześniej – kolor typu wydarzenia, gdy włączone jest *Formatuj wiersze według typu wydarzenia*, a w przeciwnym razie wartość domyślną z Wyglądu. Dzisiaj i Wkrótce mają kolory nadpisane od początku i dlatego się wyróżniają; Minione wydarzenia niczego nie nadpisują, a żaden status nie zaczyna z animacją, bo każda animacja zaczyna od *Brak*, a otwarte pole, które nic nie zmienia, tylko przeszkadza. Timeline ma te same bloki bez *Kolor tła* i *Kolor paska akcentu* – nie ma ani jednego, ani drugiego.

## Animacje ikon

Ikona może mieć zapętloną animację – **Pulsowanie**, **Odbijanie**, **Trzęsienie**, **Obracanie** lub **Miganie** – i obowiązuje ją ten sam łańcuch co kolory, więc możesz ustawić jedną dla całej karty, a potem nadpisać ją tam, gdzie to ważne:

1. **Układ → Wygląd → Ikona → Animacja** ustawia jedną animację dla wszystkich ikon karty.
2. Każdy **typ wydarzenia** może ją nadpisać, we własnym wierszu *Animacja ikony* w [Formatuj wiersze według typu wydarzenia](#kolory-wierszy) – podobnie każdy [osadzony kalendarz](../card-settings/#kalendarze-zewnętrzne), w tym samym wierszu.
3. Każdy **status wydarzenia** może nadpisać oba, we własnym wierszu *Animacja ikony* w Układ → Wyróżnienie.

Wszystkie trzy działają zarówno w układzie Lista, jak i Timeline. Każdy krok zaczyna od *Brak*, więc nic się nie animuje, dopóki o to nie poprosisz – przydatne, aby dzisiejsze lub nadchodzące wydarzenia rzucały się w oczy:

![Pulsująca animacja ikony przy nadchodzącym święcie](/annuals/docs/holiday_small_animated.gif)

## Przykład

Wszystko, co rysuje karta, można ustawić w jej edytorze, element po elemencie: kolory nazwy, typu, odznaki, daty i ikony wiersza, rozmiary ich czcionek oraz pogrubienie, kursywę, podkreślenie i wielkie litery, zabarwienia dla minionych, dzisiejszych i bliskich, tło samej karty, z jakich kolumn i w jakiej kolejności składa się wiersz, a potem to samo dla Timeline, terminarza i wiersza minimalnego. Bez YAML, bez card-mod, bez CSS – a to, czego karta nie ustawia, podąża za motywem twojego Home Assistant, więc niezmieniona karta sama się dopasowuje.

![Pięć odsłon w całości przestylizowanych w edytorze – lista, terminarz, wiersz minimalny, Timeline i wiersz kompaktowy, każda z własnymi kolorami, czcionkami, odznakami i wyróżnieniami – z animowanymi ikonami wydarzeń](/annuals/docs/annuals-card-presets-custom.gif)

Pięć odsłon, te same wydarzenia, nic wspólnego poza danymi. Aby nadać wygląd całemu panelowi naraz, a nie karcie po karcie, każde z tych ustawień jest też [zmienną CSS](../card-css/).
