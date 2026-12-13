---
title: "Karta"
description: "Dodawanie karty, jej język, jej rozmiar i wbudowana karta Kalendarz Home Assistant."
---

Annuals zawiera własną kartę Lovelace (`custom:annuals-card`). Nie ma osobnego pakietu frontendu do zainstalowania: karta jest dostarczana z integracją i rejestruje się automatycznie.

Dodaj ją do panelu w zwykły sposób – wyszukaj „Annuals Card” w wyborze kart – albo dodaj ją **Według encji**. Gdy wybierzesz tam sensor wydarzenia Annuals, jeden z kalendarzy Annuals lub dowolny inny kalendarz, karta pojawi się wśród propozycji, już skonfigurowana dla tego, co wybrano.

Wszystko dalej ustawia się w edytorze wizualnym, bez YAML: które typy wydarzeń pokazywać, okres, filtry VIP i Important, wygląd każdego elementu wiersza, wygląd wierszy minionych, dzisiejszych i bliskich oraz opcjonalny obraz lub kolor tła. Jeśli zaimportowano zarówno rzeczywistą, *jak i* zastępczą datę święta, **Preferuj datę zastępczą** (Ustawienia → Wydarzenia) składa tę parę w jeden wpis – usuwa dopisek „(observed)” i ukrywa duplikat.

Własne teksty karty (nie encje ani formularze integracji, które podążają za językiem serwera) są w **języku twojego profilu** – ustawienie **Język** na stronie profilu (kliknij swoje imię na dole paska bocznego) – i są dostępne w tych samych 18 językach co reszta integracji.

Aby zmienić to dla jednej karty, ustaw **Język** (Ustawienia → Ogólne) na jeden z tych 18 kodów języka: karta wygląda wtedy tak samo dla wszystkich, którzy ją widzą, niezależnie od tego, czyj profil na nią patrzy – przydatne na tablecie na ścianie, na wspólnym panelu domowym albo po prostu dla karty, którą chcesz mieć w konkretnym języku. Obejmuje to zarówno teksty karty, jak i formatowanie dat i godzin, więc te dwie rzeczy nigdy nie są w różnych językach. Przy ustawieniu **Automatycznie** każdy nadal widzi własny język, dokładnie jak dotąd. *Edytor* karty zawsze pozostaje w języku twojego profilu, więc ustawienie karty na język, którego nie znasz, nigdy nie zostawi cię w formularzu, z którego nie umiesz wyjść. Brakuje języka? Link **„Brakuje Twojego języka?”** tuż poniżej otwiera wypełnioną prośbę o jego dodanie.

**Tekst przy braku wydarzeń** (Ustawienia → Ogólne) to tekst, który karta pisze w miejscu listy, gdy nie ma nic do pokazania. Pozostawiony pusty oznacza wbudowane zdanie, przetłumaczone na język, w którym czytana jest karta – tak samo jak pusty **Tytuł karty** zachowuje tytuł domyślny. Jego wygląd ustawia się w Układ → **Wygląd**, w bloku bezpośrednio pod tytułem karty: kolor, rozmiar i cztery przełączniki stylu, jak przy każdym innym elemencie. Oba układy korzystają z tego samego tekstu, więc blok jest zawsze na liście i nie zależy od kolumn wiersza.

Jedna integracja, sześć sposobów czytania tych samych wydarzeń – widok listy, Timeline, jednowierszowa karta kompaktowa, wiersz minimalny, śledzone zadania oraz lista w stylu terminarza:

![Sześć odsłon tych samych wydarzeń obok siebie: lista z polem wyszukiwania, Timeline, jednowierszowa karta kompaktowa, wiersz minimalny, śledzone zadania oraz terminarz, którego pasek nawigacji kalendarza stoi nad blokami daty, po jednym na każdy dzień](../../../assets/docs/annuals-card-summary.png)

## Rozmiar karty

Rozmiar karty w widoku **sekcji** można zmienić: otwórz jej edytor i wybierz kartę **Układ**; jeden suwak ustawia szerokość w dwunastych częściach sekcji, a drugi wysokość w wierszach po 56px. Karta zajmuje dokładnie to, co dostała. Wysokość dopasowuje się do zawartości, dopóki nie ustawisz liczby wierszy – **automatyczna wysokość** – bo taka właśnie jest ta karta: lista tak długa jak wydarzenia, które zawiera. Gdy ustawisz ją niżej, niż wymagają wydarzenia, lista przewija się w obrębie swojej wysokości.

Minimum to **jeden wiersz** oraz **sześć z dwunastu kolumn** w układzie Lista: poniżej mniej więcej 240px wiersze zaczynają wychodzić poza własną szerokość, a nazwy zawijają się, aż karta staje się dwa razy wyższa. **Timeline** potrzebuje czterech, bo jako pojedyncza pozioma oś trzyma się razem także znacznie węziej.

![Wysoka karta z listą zwiniętą po pięciu wydarzeniach i strzałką pod nimi, karta Timeline oraz karta o wysokości jednego wiersza z pojedynczym wydarzeniem](../../../assets/docs/annuals-card-flexible-sizing.png)

**Zwiń resztę** (Układ → **Widok listy**) pokazuje tylko pierwsze wydarzenia, a resztę chowa za strzałką; **Widoczne wydarzenia** określa, ile stoi przed nią – trzy, o ile nie ustawisz inaczej. Reszta w ogóle nie jest budowana, dopóki nie dotkniesz strzałki, więc długa lista za zwinięciem nic nie kosztuje. Strzałka jest pod listą, a nie w niej, i zostaje na miejscu, gdy lista się nad nią przewija. Dotknięcie jej to widok, a nie ustawienie: nigdy nie jest zapisywane w panelu, więc rozwinięcie karty na twoim telefonie nie rozwija jej wszystkim innym. Tylko w układzie Lista – [Timeline](../card-timeline/) ma już własne **Szczegóły** pod osią.

**Minimalna (jeden wiersz, wąskie marginesy)** znajduje się na tej samej karcie edytora bezpośrednio pod opcją *Kompaktowy* i jest dostępna, gdy ta jest włączona. Zmniejsza marginesy karty z 16px do 6px, a odstęp samego wiersza z 6px do 2px, dzięki czemu pojedynczy wiersz mieści się w karcie o wysokości jednego wiersza siatki – same zwykłe marginesy zajmują ponad jej połowę, a wiersz z ikoną potrzebuje 42px z 56. Wiersz jest wyśrodkowany w pozostałej wysokości, zamiast wisieć przy górnej krawędzi. Oba zmniejszenia są przeznaczone dla karty pokazującej **jedno wydarzenie**: przy większej liczbie reszta zostaje ucięta albo trzeba ją przewijać, dokładnie jak dotąd.

## Wbudowana karta Kalendarz

Dodaj kartę **Kalendarz** z jedną lub kilkoma encjami `calendar.annuals_<type>`, aby uzyskać wbudowany widok kalendarza:

![Kalendarze poszczególnych typów](../../../assets/docs/calendars.png)

**Własne encje `calendar.annuals_*` działają dokładnie tak jak każdy inny kalendarz Home Assistant** – umieść je we wbudowanej karcie Kalendarz albo w dowolnej innej karcie niestandardowej, która obsługuje encje kalendarza. **Albo odwrotnie:** użyj własnej karty panelu Annuals i dołącz do niej swoje *istniejące* kalendarze (Google, CalDAV, kalendarz lokalny, ...) obok wydarzeń Annuals – zobacz [Kalendarze zewnętrzne](../card-settings/#kalendarze-zewnętrzne).
