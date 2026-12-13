---
title: "Edytor wizualny"
description: "Jak zbudowany jest edytor i dlaczego pokazuje tylko część siebie."
---

![Edytor wizualny karty Annuals](../../../assets/docs/annuals-card-editor.png)

Edytor jest podzielony na dwa obszary. **Ustawienia** określają, co pokazuje karta – **Ogólne** (tytuł, język, format daty), **Wydarzenia** (które typy uwzględnić, święta, zadania, kalendarze zewnętrzne) i **Okres** (dni naprzód, dni wstecz, próg „wkrótce”). **Układ** określa, jak wygląda – **Ogólne** (lista lub oś czasu oraz filtry wydarzeń), **Widok listy** (kolumny wiersza, separatory, akcje dotknięcia), **Timeline**, **Wygląd** (jeden blok na element: kolor, czcionka, styl), **Wyróżnienie** (odznaki i kolory poszczególnych statusów) i **Tło karty**.

To dużo ustawień, a formularz z wszystkimi naraz byłby bezużyteczny. Edytor pokazuje więc tylko to, czego twoja karta rzeczywiście może użyć, i nic więcej. Na kartach **Wygląd** i **Wyróżnienie** każdy blok zwija się też do jednego wiersza: karta wymienia, co można ustawić, a kliknięcie wiersza go otwiera – w Wyglądzie kolor i czcionkę elementu, a niżej na tej samej karcie kolory typu wydarzenia lub osadzonego kalendarza, w Wyróżnieniu ikonę i kolory odznaki albo własne kolory statusu. Otwarcie jednego zamyka poprzedni. Przełączniki w takim wierszu nadal działają jako przełączniki, więc odznakę włącza się i umieszcza wprost z wiersza, który ją nazywa. Element sterujący pojawia się, gdy spełniony jest jeden z dwóch warunków:

- **Dane istnieją.** Ustawienia Godzina, Lokalizacja i Opis czekają, aż osadzony zostanie [kalendarz zewnętrzny](../card-settings/#kalendarze-zewnętrzne); filtr i odznaka zadań czekają na [listę zadań](../card-settings/#zadania); ustawienia świąt czekają, aż święta znajdą się wśród wybranych typów wydarzeń, a każdy typ wydarzenia ma własny blok tylko wtedy, gdy jest wybrany.
- **Funkcja jest włączona.** Pole koloru pojawia się, gdy włączony jest jego przełącznik; blok paska akcentu, gdy ta kolumna jest w wierszu; trzy wiersze bloku daty razem z kolumną Blok daty; wszystkie ustawienia dotyczące tylko listy znikają w układzie Timeline i odwrotnie; a cały obszar Timeline zwija się do jednowierszowej uwagi, dopóki karta jest w układzie listy.

Dwie zasady sprawiają, że nie ukrywa to niczego, czego jeszcze potrzebujesz. **Wszystko, co rzeczywiście skonfigurowano, pozostaje widoczne**, nawet gdy zniknie źródło – usuń listę zadań, a ustawione opcje zadań nadal tam są, gotowe na następną. A `{placeholder}` w [kolumnie Własny tekst](../card-list/#kolumny-wiersza) liczy się jako użycie danego pola, więc `{name} turns {occurrence}` zostawia pozycje Nazwa i Wystąpienie na liście w Wyglądzie.

Każdy wiersz ma **„i”** ze zdaniem o tym, co robi, więc nic nie zależy od zgadywania z samej etykiety.

## Gdzie co znaleźć

| Miejsce w edytorze | Opisane w |
| --- | --- |
| Ustawienia → **Ogólne** | Tytuł karty, sekcja **Przyciski** dla [plusa oraz ołówka i kosza w wierszu](../card-navigation/#dodawanie-edycja-i-usuwanie-z-poziomu-karty), a potem **Tekst i format**: [tekst przy braku wydarzeń](../card/), [Format daty](../card-settings/#format-daty), Język i Odliczanie |
| Ustawienia → **Wydarzenia** | [Święta z kilku miejsc](../card-settings/#święta-z-kilku-miejsc), [Zadania](../card-settings/#zadania), [Kalendarze zewnętrzne](../card-settings/#kalendarze-zewnętrzne) |
| Ustawienia → **Okres** | [**Co minęło, znika**](../card-settings/#co-już-minęło), dni naprzód, dni wstecz i próg „wkrótce” – jeden przełącznik i trzy zwykłe pola liczbowe; przy włączonej opcji [Nawigacja kalendarza](../card-navigation/#nawigacja-kalendarza) kształtują listę, z którą karta się otwiera, a okres, do którego przewinięto, pomija wszystkie poza progiem |
| Układ → **Ogólne** | Przełącznik układu oraz filtry VIP / Important / otwarte zadania |
| Układ → **Widok listy** | [Nawigacja kalendarza](../card-navigation/#nawigacja-kalendarza), [Kolumny wiersza](../card-list/#kolumny-wiersza), [Separatory dni, tygodni i miesięcy](../card-list/#separatory-dni-tygodni-i-miesięcy), [Kliknięcie i dotknięcie wiersza](../card-list/#kliknięcie-i-dotknięcie-wiersza) oraz zwijanie i *Minimalna* w sekcji [Rozmiar karty](../card/#rozmiar-karty) |
| Układ → **Timeline** | [Układ Timeline](../card-timeline/) |
| Układ → **Wygląd** i **Wyróżnienie** | [Kolory wierszy](../card-design/#kolory-wierszy), [Animacje ikon](../card-design/#animacje-ikon) – a przez nie własny kolor i czcionka każdego elementu oraz blok **Przyciski** dla [rozmiaru, ikony i koloru trzech przycisków](../card-navigation/#dodawanie-edycja-i-usuwanie-z-poziomu-karty) |
| Układ → **Tło karty** | Kolor, obraz, jego dopasowanie i nieprzezroczystość, wszystko za jednym przełącznikiem |
