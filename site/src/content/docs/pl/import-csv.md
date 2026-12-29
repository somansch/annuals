---
title: "Import pliku CSV"
description: "Kolumny pliku, ponowny import oraz import według harmonogramu."
---

Znajdź **wpis centrum „Ustawienia Annuals”** w **Ustawienia → Urządzenia oraz usługi → Annuals**, kliknij **Konfiguruj** i wybierz **„Importuj wydarzenia” → „CSV”**. Import przydaje się do wczytania całej listy kontaktów naraz, zamiast dodawania wydarzeń jedno po drugim.

Plik potrzebuje wiersza nagłówka z tymi kolumnami:

| Kolumna | Wymagana | Opis |
|---|---|---|
| `name` | Tak | Czyje to wydarzenie. |
| `type` | Tak | Jeden z wewnętrznych angielskich kluczy, wielkość liter nie ma znaczenia: `birthday`, `anniversary`, `name_day`, `wedding_anniversary`, `memorial`, `pet_birthday`, `work_anniversary`, `custom`, `one_time`. Zawsze po angielsku, niezależnie od ustawień języka – przetłumaczone etykiety nie są tu przyjmowane. |
| `day`, `month` | Tak | Powtarzająca się data. |
| `year` | Nie, ale wymagana dla `one_time` | Zostaw puste, jeśli rok jest nieznany – niedozwolone w wierszach `one_time`, zobacz [Dodawanie wydarzenia](../events/). |
| `icon` | Nie | Nazwa ikony MDI (np. `mdi:cake-variant`), która zastępuje domyślną ikonę typu. |
| `vip` | Nie | Przyjmuje `1`/`true`/`yes`/`y`/`x` (wielkość liter nie ma znaczenia), aby oznaczyć wydarzenie jako VIP. W przeciwnym razie zostaw puste lub pomiń kolumnę. |
| `deceased` | Nie | Te same wartości co `vip`, dla `birthday`, `name_day`, `pet_birthday` i `wedding_anniversary`: dzień osoby, która zmarła – zobacz [Dni osób, które zmarły](../special-days/#dni-osób-które-zmarły). Ignorowane przy wszystkich innych typach. |
| `last_name` | Nie | Trzymane oddzielnie od `name` – zobacz [Dodawanie wydarzenia](../events/). |
| `end_date` | Nie | Tylko wiersze `one_time` – data ISO `YYYY-MM-DD` późniejsza niż data wiersza, która zmienia go w wydarzenie wielodniowe (zobacz [Wydarzenia trwające kilka dni](../one-time/#wydarzenia-trwające-kilka-dni)). |
| `nth`, `weekday` | Nie | Tylko wiersze `custom` i tylko obie razem – reguła powtarzania opisana w [Daty, które są regułą, a nie dniem](../events/#daty-które-są-regułą-a-nie-dniem). `nth` to `1` do `4` lub `-1` dla ostatniego w miesiącu; `weekday` to `0` dla poniedziałku do `6` dla niedzieli. `month` w wierszu to miesiąc, którego dotyczy reguła, a `day` nie jest wtedy odczytywane. |
| `person` | Nie | Tylko siedem typów corocznych – identyfikator encji `person.*`, której zdjęcie reprezentuje wydarzenie, zobacz [Dodawanie wydarzenia](../events/). |
| `interval`, `interval_unit` | Nie | Tylko wiersze `custom`, tylko obie razem i tylko z `year` – odstęp powtarzania opisany w [Daty, które powtarzają się co kilka miesięcy lub lat](../events/#daty-które-powtarzają-się-co-kilka-miesięcy-lub-lat). `interval` to liczba całkowita, `interval_unit` to `months` lub `years`. |
| `time`, `end_time` | Nie | Tylko wiersze `one_time` – `HH:MM`, zobacz [Godzina wydarzenia](../one-time/#godzina-wydarzenia). `end_time` wymaga `time` i w wierszu jednodniowym musi być od niej późniejsza. |
| `keep_after`, `keep_days` | Nie | Tylko wiersze `one_time` – `keep_after`, z tymi samymi wartościami co `vip`, zachowuje wydarzenie po jego zakończeniu, `keep_days` to liczba dni, przez które wtedy zostaje (puste: dopóki go nie usuniesz), zobacz [Zachowywanie wydarzenia po jego dacie](../one-time/#zachowywanie-wydarzenia-po-jego-dacie). |

Zachowaj każdą kolumnę, nawet jeśli wartość jest pusta – wiersz bez przecinka na końcu przesuwa kolejne wartości w lewo. Wiersz z jedną komórką za dużo jest odczytywany bez niej. Komórki mogą być rozdzielone przecinkami, średnikami lub tabulatorami – tym, czego używa wiersz nagłówka – więc plik zapisany przez arkusz kalkulacyjny ze średnikami importuje się bez przeróbek.

```csv
name,type,day,month,year,icon,vip,last_name,end_date,nth,weekday,person,interval,interval_unit,time,end_time,deceased,keep_after,keep_days
Anna,birthday,12,4,1988,,,Miller,,,,person.anna,,,,,,,
Max,pet_birthday,3,9,2020,mdi:dog,,,,,,,,,,,,,
Acme Corp,work_anniversary,1,7,2015,,,,,,,,,,,,,,
Test Custom,custom,1,1,,mdi:test-tube,1,,,,,,,,,,,,
Family Vacation,one_time,15,7,2026,mdi:airplane,,,2026-07-29,,,,,,,,,,
Mothers Day,custom,1,5,,mdi:flower,,,,2,6,,,,,,,,
Dentist,custom,10,3,2026,mdi:tooth,,,,,,,6,months,,,,,
Concert,one_time,20,9,2026,mdi:music,,,,,,,,,20:00,22:30,,,
Moved In,one_time,1,3,2026,mdi:home,,,,,,,,,,,,1,
```

Późniejszy ponowny import tego samego pliku CSV – np. centralnie prowadzonego pliku synchronizowanego według harmonogramu – nie tworzy zduplikowanych wydarzeń. Każdy wiersz jest porównywany z istniejącymi wpisami po typie + dniu i miesiącu + nazwie (nie po roku ani nazwisku, więc poprawienie błędnego roku urodzenia lub uzupełnienie brakującego nazwiska nadal trafia na tę samą osobę); dopasowanie aktualizuje dane tego wydarzenia w miejscu, zamiast dodawać drugie. Jedyny wyjątek to wiersz, którego nazwisko różni się od nazwiska w pasującym wpisie: Anna Miller i Anna Smith, obie urodzone 3 maja, to dwie osoby i pozostają dwoma wydarzeniami. Dotyczy to tylko wydarzeń zaimportowanych z CSV – późniejszy import nigdy nie zmienia ani nie dopasowuje wydarzeń dodanych ręcznie.

Do importu według harmonogramu lub automatycznego (zamiast klikania za każdym razem w interfejsie) wywołaj akcję **`annuals.import_csv`** z automatyzacji, skryptu albo z Ustawienia → Narzędzia → Akcje. Te same kolumny i to samo unikanie duplikatów co przy imporcie ręcznym. Podaj CSV jako tekst w treści albo jako ścieżkę na hoście HA:

**Import ze ścieżki do pliku**

```yaml
action: annuals.import_csv
data:
  file_path: /config/annuals/contacts.csv
```

**Import z treści podanej wprost**

```yaml
action: annuals.import_csv
data:
  content: |
    name,type,day,month,year,icon,vip,last_name
    Anna,birthday,12,4,1988,,,Miller
```

`file_path` musi znajdować się w katalogu wymienionym w `homeassistant: allowlist_external_dirs` w `configuration.yaml`. W połączeniu z **wyzwalaczem czasowym** centralnie prowadzony plik CSV pozostaje zsynchronizowany według harmonogramu, bez ponownego ręcznego przesyłania.
