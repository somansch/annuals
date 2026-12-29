---
title: "Dodawanie wydarzenia"
description: "Rodzaje wydarzeń, ich pola oraz daty według reguły lub odstępu."
---

W **Ustawienia → Urządzenia oraz usługi** kliknij kafelek integracji **„Annuals”**, aby otworzyć listę istniejących wpisów, a następnie **Dodaj wpis** – raz na każde wydarzenie. (Przez **Dodaj integrację** przechodzi się tylko raz, podczas [konfiguracji](../setup/); każde kolejne wydarzenie dodaje się z kafelka „Annuals”.)

Pierwszy ekran pyta, **jakiego rodzaju jest to wydarzenie**, bo od odpowiedzi zależy, o co musi zapytać następny formularz:

| | Rodzaj | Obejmuje |
|---|---|---|
| 🎂 | **Coroczna data dla kogoś** | Urodziny, Rocznica, Imieniny, Rocznica ślubu, Rocznica śmierci, Urodziny zwierzaka, Jubileusz pracy |
| ⏳ | **Wydarzenie jednorazowe** | Wydarzenie jednorazowe – pojedyncza data, usuwana automatycznie po upływie, chyba że ją zachowasz |
| 🗓️ | **Inne wydarzenie** | Inne – twoja własna coroczna data, w konkretnym dniu albo według [reguły](#daty-które-są-regułą-a-nie-dniem) |

Każdy rodzaj dostaje formularz tylko z własnymi polami, zamiast jednego formularza ze wszystkimi polami i etykietami wyjaśniającymi, których typów nie dotyczą. Późniejsza edycja wydarzenia pomija ten ekran: rodzaj jest już wybrany, więc **Konfiguruj** otwiera od razu jego formularz.

![Pierwszy ekran przy dodawaniu wydarzenia, z wyborem: coroczna data dla kogoś, wydarzenie jednorazowe lub inne wydarzenie](../../../assets/docs/annuals-add-event.png)

| Pole | Opis |
|---|---|
| **Nazwa** | Czyje to wydarzenie (np. „Anna”). Staje się tytułem wpisu i nazwą encji (razem z nazwiskiem, jeśli je podano). |
| **Nazwisko** | Opcjonalnie, niedostępne dla świąt. Pozwala trzymać imię i nazwisko osobno – np. samo imię na zwięzłej karcie, a pełne imię i nazwisko gdzie indziej. Dostępne jako atrybuty sensora `last_name` i `full_name` (imię + nazwisko albo samo imię, jeśli nazwiska nie podano) oraz jako symbole zastępcze `{last_name}`/`{full_name}` i osobne typy kolumn na [własnej karcie panelu](../card/). |
| **Osoba** | Opcjonalnie, tylko dla siedmiu typów corocznych. Osoba w Home Assistant, której zdjęcie reprezentuje to wydarzenie: sensor ma je jako `entity_picture`, [karta panelu](../card/) rysuje je zamiast ikony, a [schemat przypomnień](../blueprint/) dołącza je do powiadomienia push. Nowe zdjęcie osoby to także nowe zdjęcie tutaj. |
| **Typ wydarzenia** | Typy, które obejmuje ten rodzaj – każdy ma pasującą ikonę i własny zbiorczy kalendarz. Wydarzenie jednorazowe i Inne obejmują po jednym typie, więc ich lista rozwijana tylko go nazywa, zamiast dawać wybór. Z tego samego powodu nie da się zmienić rodzaju wydarzenia; trzeba je usunąć i dodać ponownie. |
| **Dzień** / **Miesiąc** | Powtarzająca się data. Celowo osobne pola zamiast wyboru daty – w nim trzeba by cofać się miesiąc po miesiącu, żeby dojść do roku urodzenia takiego jak 1970. Wydarzenie typu **Inne** może dostać regułę zamiast dnia – *pierwsza niedziela września* – zobacz [Daty, które są regułą, a nie dniem](#daty-które-są-regułą-a-nie-dniem) poniżej. |
| **Rok** | Wpisuje się go bezpośrednio, z klawiatury. Opcjonalny dla wydarzenia corocznego lub typu Inne – gdy jest nieznany, zostaw pole puste, a atrybut `occurrence_number` będzie ukryty, bo bez roku początkowego nie da się go obliczyć. Wymagany dla **wydarzenia jednorazowego**, które jest jedną konkretną datą i nie może mieć nieznanego roku. |
| **Data zakończenia** | **Tylko wydarzenia jednorazowe**, opcjonalnie – zobacz [Wydarzenia trwające kilka dni](../one-time/#wydarzenia-trwające-kilka-dni). |
| **Godzina** / **Godzina zakończenia** | **Tylko wydarzenia jednorazowe**, opcjonalnie – zobacz [Godzina wydarzenia](../one-time/#godzina-wydarzenia). |
| **Zachowaj po dacie** / **Dni przechowywania** | **Tylko wydarzenia jednorazowe**, opcjonalnie – zobacz [Zachowywanie wydarzenia po jego dacie](../one-time/#zachowywanie-wydarzenia-po-jego-dacie). |
| **Pozycja w miesiącu** / **Dzień tygodnia** | **Tylko typ Inne**, opcjonalnie, oba pola razem – zobacz [Daty, które są regułą, a nie dniem](#daty-które-są-regułą-a-nie-dniem). |
| **Powtarza się co** / **…miesięcy lub lat** | **Tylko typ Inne**, opcjonalnie, oba pola razem – zobacz [Daty, które powtarzają się co kilka miesięcy lub lat](#daty-które-powtarzają-się-co-kilka-miesięcy-lub-lat). |
| **Zastąp ikonę** | Opcjonalnie. Wbudowany wybór ikony Home Assistant. Zostaw puste, aby użyć domyślnej ikony typu. |
| **VIP Annual** | Opcjonalnie, domyślnie wyłączone. Oznacza to jedno wydarzenie jako VIP – niezależnie od typu i numeru wystąpienia, np. urodziny kogoś z najbliższej rodziny, które zawsze mają się wyróżniać. To wyłącznie oznaczenie do wyświetlania: [własna karta panelu](../card/) może pokazywać tylko wydarzenia VIP i rysować przy nich osobną odznakę. |
| **Nie żyje** | Opcjonalnie, domyślnie wyłączone, dla urodzin, imienin, urodzin zwierzaka i rocznicy ślubu: osoba zmarła. Dzień zostaje i jest oznaczony – sensor ma `deceased: true`, przypomnienie brzmi *Byłoby to dzisiaj*, a karta mówi, czym ten dzień by był. Zobacz [Dni osób, które zmarły](../special-days/#dni-osób-które-zmarły). |

| Typ | Domyślna ikona |
|---|---|
| Urodziny | `mdi:cake-variant` |
| Rocznica | `mdi:calendar-star` |
| Imieniny | `mdi:calendar-account` |
| Rocznica ślubu | `mdi:ring` |
| Rocznica śmierci | `mdi:candle` |
| Urodziny zwierzaka | `mdi:paw` |
| Jubileusz pracy | `mdi:briefcase` |
| Inne | `mdi:calendar-heart` |
| Wydarzenie jednorazowe | `mdi:timer-sand` |

**Wydarzenie jednorazowe** różni się od wszystkich innych typów: nigdy się nie powtarza, więc rok jest wymagany (nie opcjonalny), nie ma numeru wystąpienia ani progu w Ustawieniach Annual. Gdy jego data minie, zostaje automatycznie usunięte o następnej północy – bez ręcznego sprzątania. Jest przeznaczone dla pojedynczej daty, do której chcesz odliczać, np. zarezerwowanego rodzinnego urlopu, i która nie ma powodu zostawać, gdy już minie. Jeśli jednak taki powód ma – datę, od której liczy się dni – włącz [Zachowaj po dacie](../one-time/#zachowywanie-wydarzenia-po-jego-dacie).

Dwa kolejne typy, **Święto** i **Giełda**, nie są dostępne w tym formularzu – święto nie ma jednego własnego dnia, miesiąca i roku (data święta zmienia się zależnie od kraju i roku), więc powstaje wyłącznie przez [import świąt](../holidays/), a dzień giełdowy przez [własny import](../stock-exchange/).

Aby później edytować lub usunąć wydarzenie, znajdź jego wpis w **Ustawienia → Urządzenia oraz usługi → Annuals** i użyj **Konfiguruj** (edycja) albo menu „⋮” (usunięcie).

Jak dodać wiele wydarzeń naraz zamiast po jednym, opisują [Ustawienia Annuals](../settings/).

## Daty, które są regułą, a nie dniem

Niektóre daty nie są datą. Dzień Matki w USA to druga niedziela maja, więc w jednym roku wypada 10 maja, a w następnym 9 maja; Dzień Ojca w Australii to pierwsza niedziela września. Takie dni są zwyczajowe, a nie ustawowo wolne, więc baza, z której korzysta [import świąt](../holidays/), przeważnie ich nie zawiera – a stały dzień i miesiąc byłyby poprawne w jednym roku, a błędne we wszystkich pozostałych.

Dlatego wydarzenie typu **Inne** może dostać regułę zamiast dnia. Jego formularz ma do tego dwa dodatkowe pola: **Pozycja w miesiącu** (*Pierwszy*, *Drugi*, *Trzeci*, *Czwarty* lub *Ostatni*) oraz **Dzień tygodnia**. Razem z polem **Miesiąc** nad nimi tworzą całą regułę. Zostaw oba puste – tak otwiera się formularz – a wydarzenie zachowa zwykły wpisany dzień i miesiąc, dokładnie jak dotąd.

Te dwa pola są w formularzu typu Inne i w żadnym innym, i właśnie po to najpierw wybiera się rodzaj wydarzenia. Każdy inny typ to własna data konkretnej osoby: urodziny wypadają w dniu, w którym wypadły, a nie w drugą niedzielę czegokolwiek.

| Okazja | Reguła |
|---|---|
| Dzień Matki (USA i większość krajów) | Druga niedziela maja |
| Dzień Ojca (USA, Wielka Brytania, Kanada) | Trzecia niedziela czerwca |
| Dzień Ojca (Australia, Nowa Zelandia) | Pierwsza niedziela września |
| Dzień Przyjaźni (USA) | Pierwsza niedziela sierpnia |
| Sweetest Day (USA) | Trzecia sobota października |

Kilka uwag o przypadkach brzegowych:

- **Oba pola idą w parze.** Ustawienie jednego bez drugiego jest odrzucane, a nie stosowane w połowie, więc wydarzenie nigdy nie trafi na datę, której nikt nie wybrał.
- **Pole Dzień nie jest odczytywane, dopóki ustawiona jest reguła** – zostaje dokładnie takie, jak je wpisano, więc wyczyszczenie reguły przywraca wydarzenie na tę datę.
- **Nie ma opcji *Piąty*.** Dwa miesiące na trzy nie mają piątej niedzieli, więc byłby to wybór, który w większości lat po cichu nie daje nic. Kto po niego sięga, ma na myśli ***Ostatni***, a to pełnoprawna reguła: *ostatni poniedziałek maja* jest w jednych latach czwartym poniedziałkiem, a w innych piątym.
- **Walentynki się tu nie kwalifikują**, choć na to wyglądają – co roku wypadają 14 lutego. Dodaj je jako wydarzenie typu Inne z dniem i miesiącem, jak dotąd.
- **Dwóch rzeczy taka reguła nie wyrazi**: daty liczonej od innej daty (Black Friday to dzień po Thanksgiving; dzień wyborów w USA to wtorek po pierwszym poniedziałku listopada) ani niczego związanego z Wielkanocą, która przesuwa się według własnego rachunku. Jedno i drugie nadal wymaga stałej daty w każdym roku albo własnego kalendarza.
- **Święta, które *są* w bazie świąt, działają bez zmian.** Thanksgiving, Memorial Day i pozostałe same wyliczają się na każdy rok – importuj je jak zwykle, nic z tego ich nie dotyczy.

Sensor podaje, gdzie wypadła reguła, w `next_date`, jak dla każdego wydarzenia, a samą regułę niesie w atrybutach `weekday` (poniedziałek = 0) i `nth` (`-1` oznacza ostatni). Wydarzenie bez reguły nie ma żadnego z nich i pod każdym względem pozostaje bez zmian.

## Daty, które powtarzają się co kilka miesięcy lub lat

Nie wszystko, do czego warto odliczać, zdarza się raz w roku. Dentysta chce cię widzieć co sześć miesięcy, przegląd samochodu jest co dwa lata, paszport co dziesięć – a wydarzenie w stylu urodzin, powtarzające się co roku w swoim dniu, nie potrafi tego wyrazić. Dlatego wydarzenie typu **Inne** może zamiast tego dostać odstęp: **Powtarza się co** z liczbą i **…miesięcy lub lat** obok. Razem z dniem, miesiącem i rokiem nad nimi to cała reguła – *od 10 marca 2026, co 6 miesięcy* – a wydarzenie wypada 10 września 2026, 10 marca 2027 i tak dalej; dzień miesiąca jest zachowywany, a w miesiącu bez 31. dnia cofa się na jego ostatni dzień.

Co z tego wynika:

- **Potrzebny jest rok.** Odstęp liczy się od zapisanej daty, a data bez roku nie ma od czego liczyć – formularz mówi o tym, zamiast zgadywać.
- **Numer wystąpienia liczy kroki**, a nie lata: zapisana data to 0, jeden odstęp później to 1. Tak samo czyta się odznakę na karcie i `occurrence_number` sensora, a [progi](../settings/#ustawienia-annual-automatyczne-progi) dla typu Inne działają na tę liczbę jak na każdą inną.
- **Nie razem z regułą.** *Co 6 miesięcy* i *pierwsza niedziela miesiąca* to dwa różne rodzaje powtarzania; formularz odrzuca oba naraz.
- **Kalendarz pokazuje każdy krok w zakresie** – wydarzenie półroczne dwa razy w roku, pięcioletnie przeważnie wcale – a [nawigacja kalendarza](../card-navigation/#nawigacja-kalendarza) na [karcie panelu](../card/) robi to samo podczas przeglądania miesięcy.
- **CSV zapisuje to** w dwóch kolumnach, `interval` i `interval_unit` – zobacz [Import wydarzeń z pliku CSV](../import-csv/).

Sensor podaje `interval` i `interval_unit` jako atrybuty, których nie ma przy żadnym wydarzeniu bez odstępu. Pozostawienie obu pól pustych zostawia wydarzenie w jego dniu raz w roku, dokładnie jak dotąd.
