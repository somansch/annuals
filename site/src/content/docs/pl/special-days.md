---
title: "Szczególne dni"
description: "Lata przestępne i dni osób, które zmarły."
---

## Lata przestępne

Integracja uwzględnia lata przestępne (29 lutego) przy obliczaniu liczby dni do następnej rocznicy.

Jeśli twoje urodziny wypadają 29 lutego, są liczone poprawnie i nie przechodzą na 1 marca — w latach nieprzestępnych wypadają zamiast tego 28 lutego.

Konkretnie:
- Rok przestępny (np. 2028): wydarzenie wypada dokładnie 29 lutego.
- Rok nieprzestępny (2025, 2026, 2027, 2029, …): wydarzenie wypada 28 lutego.

To świadoma decyzja projektowa: gwarantuje wystąpienie w każdym roku (a nie tylko raz na cztery lata), a `occurrence_number` (np. „kończy 30 lat”) nadal liczy się poprawnie, ponieważ jest obliczany po prostu jako rok docelowy - rok urodzenia, niezależnie od dokładnego dnia.

## Dni osób, które zmarły

Urodziny często zachowuje się także wtedy, gdy danej osoby już nie ma – żeby pamiętać o tym dniu, a nie po to, by usłyszeć, że ktoś „kończy dziś 90 lat”. Formularz wydarzenia corocznego ma do tego przełącznik **Nie żyje**, przy urodzinach, imieninach, urodzinach zwierzaka i rocznicy ślubu. Podczas dodawania wydarzenia przełącznik widać przy każdym typie, bo typ wybiera się w tym samym formularzu, a formularz nie potrafi ukryć pola zależnie od wartości innego pola; przy pozostałych typach jest ignorowany i formularz o tym mówi. Podczas edycji typ jest już znany, więc przełącznik jest tylko przy tych czterech. Wydarzenie zostaje, razem z rokiem i numerem wystąpienia, a zmieniają się trzy rzeczy:

- Sensor ma `deceased: true`, więc szablon lub automatyzacja może odróżnić taki dzień bez wymieniania kogokolwiek z imienia – `selectattr('attributes.deceased', 'equalto', false)` zostawia żyjących.
- Jego `reminder_message` brzmi *Byłoby to dzisiaj* / *Byłoby to za 7 dni* zamiast *Dzisiaj* / *za 7 dni*, w języku serwera – i tak właśnie mówi powiadomienie z dołączonego schematu przypomnień.
- Karta formułuje zdanie na osi czasu jako *Anna: 90. urodziny — byłoby to dzisiaj*, a wiersz jest domyślnie przygaszony; **Wydarzenia osób zmarłych** w Układ → Ogólne ustawia go jako przygaszony, ukryty albo rysowany jak każde inne wydarzenie. **Tylko zmarli** obok filtrów VIP i Important zawęża kartę do tych dni – osobna karta na dni pamięci.

Oznaczenie nigdy nie jest odgadywane z wpisu typu Rocznica śmierci: dzień śmierci często jest nieznany, a imię to nie tożsamość. Import i eksport CSV przenoszą je w kolumnie `deceased`.

![Karta w układzie Timeline: zdanie nad osią mówi, że jutro byłyby 95. urodziny Matthew, a na liście poniżej to wydarzenie i 5. urodziny zwierzaka Cooper są przygaszone wśród innych wydarzeń, oba opisane słowami „byłoby to”](../../../assets/docs/annuals-card-deceased.png)
