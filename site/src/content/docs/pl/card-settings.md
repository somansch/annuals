---
title: "Co pokazuje karta"
description: "Format daty, odliczanie, święta z kilku miejsc, zadania i kalendarze zewnętrzne."
---

## Format daty

**Format daty** (Ustawienia → Ogólne) decyduje, jak [kolumna Data](../card-list/#kolumny-wiersza) zapisuje datę wydarzenia. Osiem opcji, z których każda jest na liście rozwijanej pokazana jako rzeczywista data, a nie nazwa, więc wybierasz, patrząc na wynik:

| Opcja | en-US | de |
|---|---|---|
| Krótki (domyślny) | Aug 11 | 11. Aug. |
| Krótki, z rokiem w razie potrzeby | Aug 11 / Aug 11, 2027 | 11. Aug. / 11. Aug. 2027 |
| Krótki z dniem tygodnia | Wed, Aug 11 | Mi., 11. Aug. |
| Liczbowy | 8/11 | 11.8. |
| Liczbowy z rokiem | 8/11/2027 | 11.8.2027 |
| Długi | August 11, 2027 | 11. August 2027 |
| Tylko dzień tygodnia | Wednesday | Mittwoch |
| Pełny | Wed, Aug 11, 2027 | Mi., 11. Aug. 2027 |

Kolejność dnia i miesiąca, separatory i pisownia miesięcy pochodzą z własnych danych językowych przeglądarki, więc każdy z 18 języków ma swoje zwyczaje bez żadnej konfiguracji. Druga opcja dodaje rok tylko do dat spoza bieżącego roku – przydatne na karcie z wydarzeniami corocznymi, gdzie rok jest zbędny aż do tego jednego wpisu, przy którym nie jest ([wydarzenie jednorazowe](../one-time/#na-własnych-kartach-home-assistant) za dwa lata albo wydarzenie, które właśnie przeszło przez Nowy Rok).

To samo ustawienie steruje symbolem `{date}` w [kolumnach własnego tekstu](../card-list/#kolumny-wiersza) oraz opcją **Pokaż datę** w [układzie Timeline](../card-timeline/), więc jedna karta czyta się spójnie. Pełna data pokazywana po dotknięciu odliczania celowo jest z tego wyłączona: ma jednoznacznie podać dzień, niezależnie od ustawienia kolumn.

**Pisz „Dzisiaj”** (tuż poniżej) określa, czy w dniu wydarzenia kolumna Data pisze „Dzisiaj” zamiast daty. Domyślnie włączone; wyłącz dla karty, która ma się czytać jak zwykła lista dat.

## Odliczanie w tygodniach i miesiącach

**Odliczanie** (Ustawienia → Ogólne) decyduje, jak zapisywana jest odległość w dniach. **Tygodnie, miesiące i lata**, wartość domyślna, zachowuje dni dla wszystkiego bliższego niż dwa tygodnie – *dzisiaj*, *jutro*, *za 9 dni* – a od tego miejsca zaokrągla do jednostki, która czyta się naturalnie: *za 2 tygodnie* przy 14 dniach, *za 8 tygodni* przy 55, *za 2 miesiące* przy 60, *za 2 lata* przy 730. **Dni** to wszędzie *za 47 dni* i *120 dni temu*, czyli to, co mówiła każda karta, zanim to ustawienie istniało. Sformułowanie pochodzi z przeglądarki, dla języka karty, więc *za 3 tygodnie* odmienia tygodnie tak, jak robi to polszczyzna, a karta nie musi wiedzieć jak. Dotyczy to każdego miejsca, w którym karta liczy: kolumny Odliczanie, symbolu `{when}` i zdania w układzie [Timeline](../card-timeline/).

## Święta z kilku miejsc

Gdy karta zawiera święta z więcej niż jednego kraju lub regionu, o tym, jak się to czyta, decydują trzy ustawienia na karcie Ustawienia → Wydarzenia.

**Scal święta wspólne dla wielu krajów** zwija jedno święto obchodzone w kilku miejscach do jednego wiersza i wymienia te miejsca po nazwie. **Format regionu** zapisuje region jako `US (California)` zamiast `US (CA)`; kraj w obu przypadkach pozostaje kodem.

![Święta z pięciu stanów USA na jednej karcie, wspólne święta scalone w jeden wiersz](../../../assets/docs/annuals-card-holiday-joined-2.png)

Święta ogólnokrajowe pokazują sam kraj (`US`), bo tam obowiązują; scalony wiersz wymienia każde miejsce, z którego pochodzi (`US (Hawaii) · US (Illinois)`).

**Kraje i regiony** ogranicza kartę do części tego, co zaimportowano. Wszystkie zaznaczone oznacza brak filtra, więc kraj zaimportowany później pojawi się bez wracania do tego ustawienia. Zwróć uwagę, że święta ogólnokrajowe nie mają regionu, więc wybranie samego `US (California)` pokazuje własne święta Kalifornii bez federalnych – dodaj `US`, aby je przywrócić.

### Kiedy scalanie nie następuje

Scalanie porównuje **nazwę**, więc dwa miejsca, które ten sam dzień nazywają inaczej, pozostają osobno – `Day After Thanksgiving` i `Friday After Thanksgiving` na powyższym zrzucie ekranu to ten sam piątek. Do tego właśnie służą [nazwy świąt](../holidays/#nazwy-świąt-w-twoim-języku): zmień jedną tak, aby pasowała do drugiej, a przy następnym rysowaniu zostaną scalone.

Między krajami to norma, a nie wyjątek, bo biblioteka `holidays` zawiera nazwy każdego kraju w jego własnych językach – i nie ma powodu, by hiszpański lub francuski kalendarz był też przetłumaczony na niemiecki. Zaimportuj 15 sierpnia z Bawarii, Saary, Hiszpanii, Francji i Włoch, a dostaniesz `Mariä Himmelfahrt`, `Asunción de la Virgen`, `Assomption` i `Ferragosto`: jedno święto, pięć wpisów, cztery różne nazwy, więc scalają się tylko dwa niemieckie.

Nadaj trzem nieniemieckim raz niemiecką nazwę, a cały zestaw zwinie się w jeden wiersz:

![Jedno święto obchodzone w pięciu miejscach w czterech krajach, scalone w jeden wiersz](../../../assets/docs/annuals-card-holiday-joined.png)

Ten sam sposób działa dla kraju, którego języka biblioteka w ogóle nie obejmuje: niezależnie od nazwy, pod którą go zaimportowano, możesz nadać świętu nazwę w każdym z 18 języków, a karta użyje tej, która pasuje do jej własnego ustawienia Język.

## Zadania

Ustawienia → Wydarzenia → **Zadania** wskazuje karcie jedną lub kilka twoich istniejących list `todo.*`. Każde wydarzenie, które ma na jednej z nich wciąż otwarte zadanie, dostaje na ikonie małą odznakę z pinezką – przypomnienie, że coś jeszcze zostało do zrobienia, dokładnie tam, gdzie i tak już patrzysz:

![Odznaki zadań z pinezką w układach Lista i Timeline](../../../assets/docs/annuals-card-todo-tasks.png)

Niczego nie trzeba łączyć ręcznie. Karta sama ustala, które zadanie należy do którego wydarzenia:

- **Najpierw termin**, zawsze. Zadanie bez terminu albo z terminem w innym dniu niż wydarzenie nigdy nie jest dopasowywane – niezależnie od tego, co mówi jego treść.
- **Potem treść zadania**, oceniana według **pełnego imienia i nazwiska**, **imienia**, **typu** i **numeru wystąpienia** wydarzenia, w tej kolejności. „Kupić prezent dla: Anna Miller” wygrywa więc ze zwykłym „Kupić prezent”, które przypadkiem ma tę samą datę.
- **Remis pozostaje bez zmian.** Jeśli zadanie pasuje równie dobrze do dwóch wydarzeń tego dnia, nie jest przypisywane do żadnego, zamiast zgadywać – odznaka pojawia się tylko tam, gdzie karta jest naprawdę pewna.

Dobrze łączy się to z opcjonalnym śledzeniem zadań w dołączonym [schemacie przypomnień](../blueprint/), który już zapisuje datę i nazwę wydarzenia w każdym zadaniu – ale zadania wpisane ręcznie działają równie dobrze, o ile termin się zgadza.

**Odhaczanie z karty** (domyślnie włączone, w tej samej sekcji): kliknięcie ikony wydarzenia z odznaką prosi o potwierdzenie, a następnie oznacza wszystkie otwarte zadania tego wydarzenia jako ukończone. Działa na ikonie wiersza w układzie Lista oraz na ikonie nagłówka i rozwiniętej liście Szczegóły w [układzie Timeline](../card-timeline/). Wyłącz, aby odznaka pozostała samym oznaczeniem. Odznaka na punkcie osi Timeline służy zawsze tylko do wyświetlania, bo kliknięcie punktu otwiera już jego dymek.

![Kliknięcie ikony wydarzenia z odznaką, aby ukończyć jego zadanie z poziomu karty](/annuals/docs/annuals-card-todo-tasks.gif)

**Tylko otwarte zadania** (Układ → Ogólne → **Pokaż / Ukryj**) zmienia to samo dopasowanie w filtr: pokazywane są tylko wydarzenia z wciąż otwartym zadaniem. Zawęża sąsiednie przełączniki **Tylko VIP** / **Tylko Important**, zamiast się z nimi łączyć – tamte dwa łączą się ze sobą jako „którykolwiek”, a ten działa dodatkowo, więc wszystkie trzy włączone oznaczają „wydarzenia VIP lub Important, przy których jest jeszcze coś do zrobienia”. Jak tamte dwa, zawęża tylko własne wydarzenia Annuals: wydarzenie z osadzonego [kalendarza zewnętrznego](#kalendarze-zewnętrzne) nigdy nie może mieć zadania, które karta widzi, więc pozostaje na liście, zamiast zostać odfiltrowane przez test, którego nie mogłoby przejść.

Ikona i kolory odznaki są razem z innymi odznakami w Układ → Wyróżnienie: przełącznik **Zadania do zrobienia**, używana ikona MDI (domyślnie `mdi:pin`) oraz osobne kolory dla Listy i Timeline (domyślnie czerwień motywu) – dokładnie ten sam zestaw co dla VIP i Important.

## Kalendarze zewnętrzne

Ustawienia → Wydarzenia → **Kalendarze zewnętrzne** pozwala osadzić na tej samej karcie, obok własnych wydarzeń Annuals, jedną lub kilka istniejących encji `calendar.*` z Home Assistant (Google, CalDAV, pomocnik kalendarza lokalnego, kalendarz innej integracji, ...). Inaczej niż wydarzenie Annuals, wydarzenie z kalendarza zewnętrznego trafia na własną, prawdziwą datę – nie na coroczne „następne wystąpienie” – a w dniu dzielonym z innymi wydarzeniami jest sortowane według własnej godziny (najpierw całodniowe, potem z godziną, od najwcześniejszego); wydarzenie Annuals jest sortowane tak, jakby było całodniowe, chyba że jest to [wydarzenie jednorazowe z godziną](../one-time/#godzina-wydarzenia).

Wybierz dowolną liczbę kalendarzy w wyborze encji; wydarzenia każdego z nich w ustawionym oknie dni karty (`days_ahead`/`days_past`/`soon_days`, tak samo jak wszystko inne) są pobierane automatycznie – bez kroku importu, bez osobnego wpisu i bez wpływu na własne filtry Annuals `types`/`categories`/VIP/Important, które po prostu nie dotyczą wydarzenia z kalendarza.

Wpis obejmujący kilka dni – urlop we wspólnym kalendarzu rodzinnym, konferencja, przerwa szkolna – stosuje się do ustawienia **Wydarzenia wielodniowe** (Ustawienia → Wydarzenia), tego samego co [wydarzenie jednorazowe z datą zakończenia](../one-time/#wydarzenia-trwające-kilka-dni): pierwszy dzień, ostatni dzień, oba albo jeden wiersz na dzień. Każdy wiersz mówi, którą częścią jest, *Wyjazd na narty (początek)* / *(koniec)* / *(dzień 3)*, w języku karty. Wpis całodniowy jest odczytywany tak, jak podaje go Home Assistant, z końcem następnego ranka – więc wpis od poniedziałku do piątku to pięć dni, a nie sześć – a wpis z godziną, który przechodzi przez północ, liczy dni, których rzeczywiście dotyka, z godziną początku w pierwszym wierszu i godziną końca w ostatnim. Zwykłe spotkanie, zaczynające się i kończące jednego dnia, pozostaje bez zmian.

Aby pokazać przedział godzin, lokalizację lub opis wydarzenia z kalendarza:

- **Układ Lista**: dodaj kolumnę **Godzina**, **Lokalizacja** i/lub **Opis** ([Kolumny wiersza](../card-list/#kolumny-wiersza)) albo użyj tych samych trzech przełączników bezpośrednio przy polu Typ (grupa **Tylko kalendarze zewnętrzne** w [Kolumny wiersza](../card-list/#kolumny-wiersza)) – w obu przypadkach są puste przy wydarzeniu, które nie ma żadnej z tych informacji.
- **Układ Timeline**: włącz **Pokaż godzinę** / **Pokaż lokalizację** / **Pokaż opis** (Układ → Timeline → Opcje) – każda dopisuje do tego samego nawiasu na końcu, którego używa już **Pokaż datę**, np. „... — za 3 dni (15:00–16:00 · Dom · Spotkanie tygodniowe)”. Wszystkie cztery to niezależne przełączniki; naraz może być włączona dowolna ich kombinacja (albo żaden).

Ikona wydarzenia z kalendarza pochodzi z ikony kalendarza źródłowego. Kolor punktu i tekstu podąża za własnym **kolorem kalendarza** tego konkretnego kalendarza – każdy osadzony kalendarz zachowuje własny kolor, zamiast dzielić jeden wspólny. Tekst „typu” – wszędzie tam, gdzie wiersz lub zdanie Timeline normalnie go pokazuje – to domyślnie nazwa kalendarza źródłowego, np. „Spotkanie zespołu - Rodzina”, tak samo jak wydarzenie Annuals pokazuje „Anna - Urodziny” (wyłącz to przełącznikiem **Nazwa kalendarza**, gdy Godzina/Lokalizacja/Opis mówią już wystarczająco dużo).

Godzina, Lokalizacja i Opis mają po jednym wierszu w grupie **Pola kalendarza zewnętrznego** na karcie Wygląd, niezależnie od tego, czy pole jest w osobnej kolumnie, czy bezpośrednio w kolumnie Typ, więc długi opis można zmniejszyć bez zmniejszania godziny nad nim. Wszystkie trzy mają domyślnie drugorzędny kolor tekstu motywu. Odróżnienie ich od pól Annuals wokół zwykle wystarcza, aby na pierwszy rzut oka odróżnić wpis z osadzonego kalendarza od wydarzenia Annuals, bez dodawania kolumny, która o tym mówi. Grupa pojawia się dopiero, gdy kalendarz rzeczywiście jest osadzony.

## Co już minęło

**Co minęło, znika** (Ustawienia → Okres) zdejmuje dzisiejsze wydarzenie z karty, gdy minie jego godzina zakończenia. Spotkanie od 14 do 15 znika o 15, a takie z początkiem bez końca w chwili, gdy się zaczyna. Wiersz znika sam: karta ustawia na tę minutę zegar, zamiast czekać, aż coś innego ją przerysuje, więc panel pozostawiony otwarty jest na bieżąco.

Dotyczy to tylko wydarzeń z godziną – spotkań z [kalendarza zewnętrznego](#kalendarze-zewnętrzne) i wydarzenia Annuals, któremu podano pole **Godzina**. Wydarzenie całodniowe zostaje do końca dnia, jak zawsze, i tak samo wszystko w innym dniu. Gdy przez opcję [Nawigacja kalendarza](../card-navigation/#nawigacja-kalendarza) wyświetlany jest okres, i tak jest on pokazany w całości, razem z minionymi dniami.

Włączone od początku. Po wyłączeniu dzisiejsze wydarzenia zostają do północy.
