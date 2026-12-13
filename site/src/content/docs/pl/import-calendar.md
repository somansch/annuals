---
title: "Import kalendarza lub kontaktów"
description: "Wczytywanie wydarzeń z kalendarza ICS lub pliku vCard."
---

## Kalendarz ICS

1. **Prześlij** plik `.ics`. Odczytywane są tylko wpisy całodniowe; wpisy z godziną (inne niż w stylu urodzin) są automatycznie pomijane.
2. **Ustawienia** – trzy, wszystkie opcjonalne:
   - **Zamień miejscami imię i nazwisko we wszystkich wpisach** naraz, dla kalendarza źródłowego, który podaje najpierw nazwisko.
   - **Użyj roku znalezionego w opisie każdego wpisu zamiast jego daty początkowej.** Wiele wyeksportowanych kalendarzy „Urodziny” ustawia wszystkie wydarzenia na jeden stały rok zastępczy, a prawdziwy rok urodzenia kryje w tekście opisu, np. „born 1985”. Ta opcja szuka tam wiarygodnego roku i używa go, gdy go znajdzie; w przeciwnym razie bierze rok z daty początkowej.
   - **Typ wydarzenia**, jako który importować – domyślnie Urodziny.
3. **Przegląd** – każdy wpis, przy dużych listach kontaktów strona po stronie, z proponowanym podziałem na imię i nazwisko (dzielonym na ostatniej spacji, np. „Anna Maria Miller” → imię „Anna Maria”, nazwisko „Miller”) i samą datą urodzin, wszystko wstępnie wypełnione i edytowalne, oraz polem wyboru, którym można pominąć niechciany wpis. Pole **Wróć do poprzedniej strony** na górze prowadzi do poprzedniej strony, a z pierwszej strony do kroku ustawień, bez utraty tego, co już wpisano. Etykiety pól na tej stronie są wyłącznie po angielsku, niezależnie od ustawień języka.

Jeśli dzień i miesiąc oraz nazwa wpisu pokrywają się z wydarzeniem (tego samego typu), które już masz, wpis jest już w kroku przeglądu oznaczony jako możliwy duplikat, z nazwą istniejącego wpisu – pozostaw pole „utwórz jako nowy” odznaczone, aby zaktualizować istniejący wpis zamiast dodawać drugi, albo zaznacz je, aby mieć oba obok siebie.

Tak jak przy imporcie CSV, późniejsze ponowne uruchomienie dla tego samego kalendarza aktualizuje dokładnie pasujące wpisy w miejscu (po typie + dniu i miesiącu + nazwie), zamiast tworzyć duplikaty – a wszystko, co umknęło w kroku przeglądu, można zawsze poprawić później przyciskiem **Konfiguruj** danego wpisu, tak jak przy każdym wydarzeniu dodanym ręcznie.

## Plik vCard (.vcf)

Znajdź **wpis centrum „Ustawienia Annuals”**, kliknij **Konfiguruj** i wybierz **„Importuj wydarzenia” → „vCard”** – najpierw pojawi się wybór między dwiema ścieżkami:

- **Importuj urodziny** – kreator jest taki sam jak przy imporcie ICS: przesłanie pliku, potem ustawienia (zamiana imienia i nazwiska, wybór typu wydarzenia), a następnie stronicowany przegląd z edytowalną nazwą i datą, wykrywaniem duplikatów, wyborem „utwórz jako nowy lub zaktualizuj istniejący” oraz polem **Wróć do poprzedniej strony**. Odczytywane są tylko kontakty z ustawioną datą urodzin – wszystkie inne są pomijane.
- **Importuj inne daty (rocznice, ...)** – odczytuje każdą datę kontaktu *oprócz* urodzin: standardowe pole „Rocznica” oraz każdą datę z własną etykietą, którą twoja aplikacja kontaktów pozwala dodać do kontaktu (np. „Rocznica”, „Inne” lub etykieta wpisana ręcznie). Ponieważ nie są to wydarzenia jednego rodzaju, nie ma jednego typu do wybrania z góry – krok ustawień oferuje tylko zamianę imienia i nazwiska, a każdy wpis w przeglądzie ma własny wybór typu wydarzenia, domyślnie Rocznica ślubu dla wszystkiego z etykietą „Rocznica”, a w pozostałych przypadkach Inne (wykryta etykieta jest pokazana przy każdym wpisie, więc błędny domysł łatwo zauważyć i poprawić).

Późniejsze ponowne uruchomienie dowolnej z tych ścieżek dla tych samych kontaktów lub dat aktualizuje dokładnie pasujące wpisy w miejscu, tak samo jak import ICS i CSV.
