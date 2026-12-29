---
title: "Wydarzenia jednorazowe"
description: "Odliczanie do pojedynczej daty: przez kilka dni, z godziną i na własnych kartach Home Assistant."
---

Wydarzenie jednorazowe to pojedyncza data, która nie wraca: zarezerwowana podróż, wizyta, dostawa. Wymaga roku, nie ma numeru wystąpienia i jest usuwane o północy po swoim zakończeniu – chyba że je [zachowasz](#zachowywanie-wydarzenia-po-jego-dacie).

## Wydarzenia trwające kilka dni

Wydarzenie jednorazowe może mieć pole **Data zakończenia** – to ono zmienia pojedynczą datę w wyjazd wakacyjny, konferencję lub pobyt w szpitalu. Zostaw je puste, a nic się nie zmieni; wypełnij, a wydarzenie trwa od daty rozpoczęcia do tego dnia włącznie. Zrzut ekranu w sekcji [Ferie szkolne i inne przerwy wielodniowe](../holidays/#ferie-szkolne-i-inne-przerwy-wielodniowe) pokazuje takie wydarzenie: podróż wymienioną jako początek i koniec, obok zwykłego jednodniowego wydarzenia jednorazowego bez żadnego dopisku.

Co się zmienia, gdy data zakończenia jest podana:

- Odliczanie nadal biegnie do **początku**, a potem przez cały czas trwania wydarzenia **zostaje na 0**, zamiast schodzić poniżej zera. Oba stany rozróżnia `in_progress`.
- Dochodzą dodatkowe atrybuty: `end_date`, `days_until_end`, `duration_days`, `in_progress` i `reminder_message_end` (przetłumaczona fraza odliczania do *końca*, np. „za 3 dni”). Przy wydarzeniach jednodniowych ich nie ma, więc wszystko, co je odczytuje, może traktować ich obecność jako „to trwa kilka dni”.
- Wydarzenie jest **usuwane po ostatnim dniu**, a nie po pierwszym – dwutygodniowy urlop zostaje na panelu przez całe dwa tygodnie.
- W **encji kalendarza** jest to jedno całodniowe wydarzenie obejmujące cały zakres, a nie pojedynczy dzień na początku.
- **[Karta panelu](../card/)** może pokazać je jako pierwszy dzień, ostatni dzień, oba albo jeden wiersz na każdy dzień – Wydarzenia → *Wydarzenia wielodniowe*. To samo ustawienie steruje wielodniowym wpisem z [osadzonego kalendarza](../card-settings/#kalendarze-zewnętrzne), więc pojawia się zawsze, gdy może go dostarczyć którekolwiek z tych źródeł. Każdy wiersz mówi, którą częścią jest – `Vacation (start)`, `(end)`, `(day 3)`, w języku, w którym czytana jest karta – więc nie da się go pomylić ze zwykłym wierszem jednodniowym. Każdy wiersz liczy od dnia, którego dotyczy, więc każdy podlega ustawieniom karty dla minionych wydarzeń: piątego dnia dwutygodniowego wyjazdu lista dzień po dniu zaczyna się od piątego dnia, a wiersza *pierwszego dnia* już nie ma, chyba że karta pokazuje minione wydarzenia. Karta ustawiona na *Tylko pierwszy dzień* przestaje więc pokazywać podróż, gdy ta się zacznie – *Pierwszy i ostatni dzień* zatrzymuje ją dzięki wierszowi końca, *Każdy dzień* dzięki bieżącemu dniowi.
- **[Schemat przypomnień](../blueprint/)** może odliczać do początku, do końca lub do obu, za każdym razem z tymi samymi progami „dni przed” – Wydarzenia wielodniowe (Multi-day events) → *O czym przypominać (Remind about)*. Przy włączonym śledzeniu zadań wyjazd i powrót stają się dwoma osobnymi zadaniami zamiast jednego, które mogłoby odhaczyć jedno lub drugie.

Kolumna **end_date** jest też częścią [pliku CSV z wydarzeniami](../export/), jako data ISO `YYYY-MM-DD`. Plik CSV zapisany, zanim ta kolumna istniała, importuje się bez zmian.

## Godzina wydarzenia

Wydarzenie jednorazowe może dostać pole **Godzina** – koncert o 20:00, lot o 06:15 – i opcjonalnie pole **Godzina zakończenia**. Odliczanie się nie zmienia: sensor nadal liczy dni, a `in 5 days` to nadal `in 5 days`. Zmienia się to, gdzie wydarzenie może pokazać godzinę:

- **Encja kalendarza** podaje je jako wpis z godziną zamiast całodniowego, od godziny rozpoczęcia do godziny zakończenia – albo trwający godzinę, jeśli końca nie podano, co każda aplikacja kalendarza zakłada dla spotkania. Przy [wydarzeniu wielodniowym](#wydarzenia-trwające-kilka-dni) godzina dotyczy pierwszego dnia, a godzina zakończenia ostatniego; bez godziny zakończenia trwa do końca tego ostatniego dnia.
- **[Karta panelu](../card/)** pokazuje ją tak jak godzinę z [osadzonego kalendarza](../card-settings/#kalendarze-zewnętrzne): *20:00–22:30* w komórce Typ, gdy w sekcji [Kolumny wiersza](../card-list/#kolumny-wiersza) włączona jest **Godzina**, oraz w symbolu zastępczym `{time}`. Wydarzenia z godziną są w obrębie dnia sortowane według niej, po całodniowych.
- Sensor ma atrybuty `time` i `end_time`, a [CSV](../import-csv/) dwie kolumny o tych samych nazwach.

Godzina zakończenia wymaga godziny rozpoczęcia i przy wydarzeniu jednodniowym musi być od niej późniejsza; przy wielodniowym przypada na ostatni dzień, więc pasuje dowolna godzina tego dnia.

## Zachowywanie wydarzenia po jego dacie

Włącz **Zachowaj po dacie**, a wydarzenie nie zostanie usunięte, gdy się skończy. Liczy wtedy w drugą stronę: dni, które minęły. Tego właśnie potrzebuje karta „dni od” – dzień przeprowadzki, dzień rzucenia palenia.

![Dwa pola w formularzu wydarzenia jednorazowego: przełącznik Zachowaj po dacie i Dni przechowywania](../../../assets/docs/one-time-keep-event.png)

- **Dni przechowywania** mówi, jak długo zostaje: wydarzenie jest usuwane tyle dni po swoim zakończeniu. Gdy pole jest puste, zostaje, dopóki samodzielnie go nie usuniesz. Liczba jest używana tylko przy włączonym przełączniku.
- Sensor liczy dalej poniżej zera: `-1` dzień później, `-2` kolejnego dnia. Ta sama liczba bez minusa to atrybut `days_since`, który istnieje dopiero po zakończeniu wydarzenia. `reminder_message` brzmi „Wczoraj” i „12 dni temu”.
- [Wydarzenie wielodniowe](#wydarzenia-trwające-kilka-dni) liczy od swojego **ostatniego** dnia i od niego liczą się też dni przechowywania.
- **[Karta panelu](../card/)** pokazuje je jako minione wydarzenie – *12 dni temu* – tak długo, jak jest zachowane, niezależnie od ustawienia *Dni wstecz* samej karty. Wydarzenie wielodniowe jest wtedy jednym wierszem, w swoim ostatnim dniu.
- **Encja kalendarza** zostawia je w jego dniu, jak każdy miniony wpis.
- **[Schemat przypomnień](../blueprint/)** o nim nie przypomina: jego progi „dni przed” nigdy nie pasują do liczby ujemnej.
- [CSV](../import-csv/) zapisuje oba jako kolumny `keep_after` i `keep_days`.

![Karta pokazująca cztery zachowane wydarzenia jednorazowe jako minione wiersze, od wczoraj do 3 lat temu, nad wydarzeniami, które dopiero nadejdą](../../../assets/docs/one-time-keep-event-card.png)

Wydarzenie może leżeć w przeszłości już w chwili tworzenia. Karta Markdown, która liczy od niego w górę:

```yaml
type: markdown
content: >
  {% set event = 'sensor.annuals_one_time_moved_in' %}

  ## {{ state_attr(event, 'full_name') }}

  {% set days = state_attr(event, 'days_since') %}
  {% if days is none %}
  Not yet - {{ states(event) }} days to go
  {% else %}
  **{{ days }} days** since {{ state_attr(event, 'next_date') }}
  {% endif %}
```

## Na własnych kartach Home Assistant

![Odznaka, karta Kafelek i karta Markdown pokazujące odliczanie tego samego wydarzenia jednorazowego](../../../assets/docs/one-time-examples.png)

Sensor wydarzenia jednorazowego (`state` = pozostałe dni, do tego atrybuty `full_name` i `next_date`) działa z wbudowanymi kartami Home Assistant – własna karta nie jest potrzebna. Trzy sposoby pokazania go, od najmniejszego do najbardziej elastycznego:

- **Odznaka** (na górze widoku lub karty Nagłówek) – **Ustawienia** (ikona ołówka) → **Dodaj odznakę** → wybierz sensor wydarzenia. Pokazuje ikonę, nazwę i „X dni” w małej pigułce.
- **Karta Kafelek** – dodaj kartę i wybierz sensor; proponowana karta Kafelek pokazuje to samo jako mała, samodzielna karta.
- **Karta Markdown** – na całe zdanie, które zmienia się, gdy odliczanie zbliża się do zera (np. „Jeszcze 3 dni” → „Zaczyna się jutro!” → „To już dzisiaj! 🎉”):

```yaml
type: markdown
content: >
  ## 🌴 {{ state_attr('sensor.annuals_one_time_vacation', 'full_name') }}

  {% set days = states('sensor.annuals_one_time_vacation') | int(0) %}
  {% if days == 0 %}
  **Today's the day!** 🎉
  {% elif days == 1 %}
  Starts **tomorrow**!
  {% else %}
  Still **{{ days }} days** to go
  {% endif %}

  📅 {{ state_attr('sensor.annuals_one_time_vacation', 'next_date') }}
```

Zamień `sensor.annuals_one_time_vacation` na identyfikator encji własnego wydarzenia jednorazowego, a każdy z tych przykładów zadziała bez dalszych zmian.
