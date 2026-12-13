---
title: "Eksport wydarzeń"
description: "Plik CSV z twoimi wydarzeniami, z ustawień lub przez akcję."
---

Znajdź **wpis centrum „Ustawienia Annuals”** w **Ustawienia → Urządzenia oraz usługi → Annuals**, kliknij **Konfiguruj** i wybierz **„Eksportuj wydarzenia do CSV”** – plik powstaje od razu, z **linkiem do pobrania** (prawdziwy plik, dokładnie z tymi samymi kolumnami co import CSV – zobacz [Import pliku CSV](../import-csv/) – więc świeżo wyeksportowany plik można zaimportować ponownie bez zmian), a w razie potrzeby jest też pokazany bezpośrednio jako blok kodu do skopiowania. Pobrany plik zaczyna się od znacznika kolejności bajtów UTF-8, więc arkusz kalkulacyjny otwiera go z poprawnymi znakami diakrytycznymi w imionach; import odczytuje go w obu wariantach. Zawarte są tylko wydarzenia dodane ręcznie oraz zaimportowane z CSV/ICS/vCard; zaimportowanych świąt w nim nie ma, zaimportuj je ponownie przez [import świąt](../holidays/).

**Na linku do pobrania użyj Ctrl/Cmd+klik (albo kliknij prawym przyciskiem → „Zapisz link jako”), a nie zwykłego kliknięcia** – interfejs Home Assistant przechwytuje zwykłe kliknięcie każdego linku w takim oknie na potrzeby własnej nawigacji w aplikacji i do pobrania nigdy nie dochodzi. Samo okno także o tym przypomina.

Do eksportu według harmonogramu lub automatycznego (np. nocnej kopii zapasowej) wywołaj zamiast tego akcję **`annuals.export_csv`**. Zawsze zwraca CSV jako dane odpowiedzi, a opcjonalnie zapisuje go jednocześnie do pliku na hoście HA:

**Eksport i odczyt odpowiedzi**

```yaml
action: annuals.export_csv
response_variable: export
```

**Eksport prosto do pliku**

```yaml
action: annuals.export_csv
data:
  file_path: /config/annuals/backup.csv
```

`file_path` musi znajdować się w katalogu wymienionym w `homeassistant: allowlist_external_dirs` w `configuration.yaml`, tak samo jak przy imporcie CSV.
