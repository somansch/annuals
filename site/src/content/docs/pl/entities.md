---
title: "Encje"
description: "Sensor każdego wydarzenia, kalendarze i wszystkie ich atrybuty."
---

Każde dodane wydarzenie jest osobnym wpisem konfiguracji o tytule `<Type>: <Name>` (np. „Urodziny: Anna”), więc strona integracji grupuje i wyszukuje według typu. Jedyny **wpis centrum „Ustawienia Annuals”**, utworzony podczas pierwszej konfiguracji, jest właścicielem wspólnych kalendarzy poszczególnych typów (i wszelkich przyszłych encji dotyczących wielu wydarzeń). Poza narzędziami wymienionymi w [Ustawienia Annuals](../settings/) nie ma własnych pól wydarzenia; nie usuwaj go ręcznie, chyba że usuwasz całą integrację.

| Encja | Opis |
|---|---|
| `sensor.annuals_<type>_<name>` | Jedna na wydarzenie. Stan to liczba dni do następnego wystąpienia (ujemna przy wydarzeniu jednorazowym [zachowanym po jego dacie](../one-time/#zachowywanie-wydarzenia-po-jego-dacie)); nazwa wyświetlana to przetłumaczona nazwa wydarzenia poprzedzona typem (np. „Urodziny: Anna”). `<type>` w entity_id sprawia, że dwa wydarzenia o tej samej nazwie (np. urodziny i rocznica ślubu) nie kolidują ze sobą, i dotyczy każdego typu, także „Inne”. |
| `calendar.annuals_<type>` | Jedna na *typ* wydarzenia (łącznie jedenaście, razem ze Świętem i Giełdą), z nazwą w liczbie mnogiej (np. „Rocznice”), zbiera wszystkie wydarzenia danego typu ze wszystkich wpisów – otworzysz ją we wbudowanym panelu Kalendarz. |

Atrybuty sensora każdego wydarzenia:

| Atrybut | Opis |
|---|---|
| `state` | Dni do następnego wystąpienia. |
| `type` | Jedna z wartości `birthday`, `anniversary`, `name_day`, `wedding_anniversary`, `memorial`, `pet_birthday`, `work_anniversary`, `custom`, `one_time`, `holiday`, `market` (zobacz [Dni giełdowe](../stock-exchange/)). |
| `type_label` | Powyższy typ przetłumaczony na język ustawiony dla serwera Home Assistant (np. „Birthday”/„Urodziny”) – wygodne do budowania zdań bez wpisywania na stałe własnych etykiet typów. |
| `name` | Sama wpisana nazwa (np. „Anna”), bez typu dodawanego w nazwie wyświetlanej encji – wygodne do budowania zdań na panelu. |
| `last_name` | Wpisana wartość pola **Nazwisko** albo pusty ciąg, jeśli jej nie podano. Dla wydarzeń `holiday` zawsze pusty ciąg. |
| `full_name` | `name` + `last_name` (np. „Anna Miller”) albo samo `name`, jeśli nazwiska nie podano. Dla wydarzeń `holiday` zawsze równe `name`. |
| `next_date` | Data (w formacie ISO) następnego wystąpienia – dla wydarzeń `one_time` ich stała, niepowtarzająca się data, wygodna do budowania odliczania. |
| `previous_date` | Tylko wydarzenia `holiday` i `market` – data (w formacie ISO) ostatniego wystąpienia przed dzisiaj, `null` przed pierwszym. Od niej liczy wstecz okno **Dni wstecz** na karcie, bo ruchome święto nie wypadało rok temu w tegorocznym dniu. |
| `occurrence_number` | Które z kolei będzie następne wystąpienie (np. `30` dla 30. urodzin) – `null`, gdy nie podano roku. Dla wydarzeń `holiday` i `one_time` zawsze `null`, bo żadne z nich nie powtarza się w sposób, do którego pasowałby „numer wystąpienia”. |
| `reminder_message` | Gotowa, przetłumaczona fraza odliczania dla `state`, np. „za 7 dni”, „Jutro” lub „Dzisiaj” – w tym samym języku co `type_label`. |
| `day`, `month`, `year` | Wpisana data wydarzenia (`year` to `null`, gdy rok jest nieznany – dla wydarzeń `one_time` zawsze ustawiony, zobacz [Dodawanie wydarzenia](../events/)). Nie dotyczy wydarzeń `holiday` – zobacz zamiast tego `next_date`, bo data święta zmienia się z roku na rok. Przy wydarzeniu `custom` z regułą powtarzania `day` to data, do której by wróciło, a nie ta, w którą wypada – to, gdzie rzeczywiście trafia, podaje `next_date`. |
| `weekday`, `nth` | Tylko wydarzenia `custom` z regułą powtarzania (zobacz [Daty, które są regułą, a nie dniem](../events/#daty-które-są-regułą-a-nie-dniem)) – `weekday` to `0` dla poniedziałku do `6` dla niedzieli, `nth` to `1` do `4` lub `-1` dla ostatniego w miesiącu. Przy każdym wydarzeniu bez reguły nie ma żadnego z nich, więc sama ich obecność oznacza „ta data jest regułą”. |
| `interval`, `interval_unit` | Tylko wydarzenia `custom` z odstępem powtarzania (zobacz [Daty, które powtarzają się co kilka miesięcy lub lat](../events/#daty-które-powtarzają-się-co-kilka-miesięcy-lub-lat)) – liczba oraz `months` lub `years`. `occurrence_number` liczy wtedy kroki od zapisanej daty. |
| `person`, `entity_picture` | Tylko wydarzenia z podaną wartością **Osoba** – identyfikator encji `person.*` oraz zdjęcie tej osoby jako obraz sensora. |
| `time`, `end_time` | Tylko wydarzenia `one_time` z podaną godziną – `HH:MM`, zobacz [Godzina wydarzenia](../one-time/#godzina-wydarzenia). |
| `todo` | `true`, jeśli do tego wydarzenia jest obecnie przypisana wciąż otwarta pozycja z jednej z list zadań wybranych w [Ustawienia Annual](../settings/#ustawienia-annual-automatyczne-progi), w przeciwnym razie `false` (i zawsze `false`, gdy nie wybrano żadnej listy). |
| `vip` | `true`, jeśli przy tym wydarzeniu ustawiono oznaczenie **VIP Annual**, w przeciwnym razie `false`. |
| `deceased` | `true` przy urodzinach, imieninach, urodzinach zwierzaka lub rocznicy ślubu oznaczonych jako **Nie żyje**, `false` przy wszystkim innym – zobacz [Dni osób, które zmarły](../special-days/#dni-osób-które-zmarły). `reminder_message` brzmi wtedy *Byłoby to dzisiaj*. |
| `important` | `true`, jeśli numer nadchodzącego wystąpienia odpowiada jednemu z progów tego typu w [Ustawienia Annual](../settings/#ustawienia-annual-automatyczne-progi), w przeciwnym razie `false` (zawsze `false`, gdy nie podano roku, bo nie ma numeru wystąpienia do sprawdzenia – z tego samego powodu zawsze `false` dla wydarzeń `one_time`). |
| `category`, `country`, `subdivision`, `holiday_key` | Tylko wydarzenia `holiday` i `market` – kategoria zaimportowanego święta (zobacz [Święta](../holidays/)), kod kraju (dla wydarzenia `market` kod rynku, np. `XNYS`), kod regionu (pusty, jeśli żadnego nie wybrano) oraz stały klucz identyfikujący (np. „New Year's Day”), służący do połączenia daty rzeczywistej z jej zastępczym odpowiednikiem. Przy wszystkich innych typach `null` lub brak. |
| `observed` | Tylko wydarzenia `holiday` – `true`, jeśli ta encja śledzi datę faktycznych obchodów święta (przesuniętą z weekendu), a nie jego datę dosłowną, zobacz [Święta](../holidays/). Przy wszystkich innych typach `false` lub brak. |
| `end_date`, `days_until_end`, `duration_days`, `in_progress`, `reminder_message_end` | Tylko wielodniowe wydarzenia jednorazowe (zobacz [Wydarzenia trwające kilka dni](../one-time/#wydarzenia-trwające-kilka-dni)) – ostatni dzień jako data ISO, odliczanie do niego, liczba dni, które obejmuje wydarzenie, informacja, czy właśnie trwa, oraz przetłumaczona fraza odliczania do końca. Brak wszystkich przy wydarzeniach jednodniowych i przy każdym innym typie. |
| `days_since` | Tylko wydarzenia jednorazowe [zachowane po ich dacie](../one-time/#zachowywanie-wydarzenia-po-jego-dacie) i dopiero po ich zakończeniu – liczba dni od ostatniego dnia wydarzenia. Brak wszędzie indziej. |
| `break_part` | Tylko wydarzenia `holiday` – którą częścią wielodniowej przerwy jest ta encja: `start`, `end` lub `day` (zobacz [Ferie szkolne](../holidays/#ferie-szkolne-i-inne-przerwy-wielodniowe)). Przy świętach jednodniowych i wszystkich innych typach `null`, i właśnie dlatego filtr według tej wartości ich nie rusza. |

Atrybuty kalendarza każdego typu (standardowe atrybuty encji kalendarza Home Assistant, odpowiadające bieżącemu albo najbliższemu wydarzeniu danego typu):

| Atrybut | Opis |
|---|---|
| `state` | `on`, gdy dzisiaj wypada jedno z wydarzeń tego typu (przez cały dzień, a przy wydarzeniu jednorazowym z [godziną](../one-time/#godzina-wydarzenia) tylko w jego własnych godzinach), w przeciwnym razie `off`. |
| `message` | Tytuł wydarzenia pokazywany w kalendarzu, np. „Anna - Urodziny (26)” (dla Inne i wydarzeń jednorazowych sama nazwa, bo powtarzanie typu lub numeru wystąpienia, który zawsze jest `null`, byłoby zbędne). |
| `all_day` | `true`, z wyjątkiem wydarzenia jednorazowego z godziną. |
| `start_time`, `end_time` | Data wydarzenia w formacie `YYYY-MM-DD HH:MM:SS` (początek o północy, koniec o następnej północy – albo własne godziny przy wydarzeniu jednorazowym z godziną). |
| `location`, `description` | Zawsze puste – obecnie niewypełniane. |
