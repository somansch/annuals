---
title: "Evenementen exporteren"
description: "Een CSV-bestand van je evenementen, vanuit de instellingen of via een actie."
---

Zoek het **hub-item "Annuals-instellingen"** onder **Instellingen → Apparaten en diensten → Annuals**, klik op **Configureer** en kies **"Evenementen exporteren naar CSV"** - dit maakt het bestand direct aan, biedt een **downloadlink** (een echt bestand, met precies dezelfde kolommen als bij de CSV-import - zie [Een CSV-bestand importeren](../import-csv/) - zodat een vers geëxporteerd bestand ongewijzigd weer kan worden geïmporteerd), en toont het als uitwijkmogelijkheid ook als kopieerbaar codeblok. Het gedownloade bestand begint met een UTF-8-bytevolgordemarkering, zodat een spreadsheet namen met accenten goed opent; de import leest het met en zonder. Alleen evenementen die met de hand zijn toegevoegd of via CSV/ICS/vCard zijn geïmporteerd, zitten erin; geïmporteerde feestdagen niet, die importeer je opnieuw via [Feestdagen importeren](../holidays/).

**Gebruik Ctrl/Cmd+klik (of rechtsklik → "Link opslaan als") op de downloadlink, geen gewone klik** - de eigen interface van Home Assistant onderschept een gewone klik op elke link in zo'n dialoogvenster voor haar eigen navigatie in de app, waardoor de download nooit plaatsvindt. Het dialoogvenster zelf herinnert je hier ook aan.

Voor geplande/geautomatiseerde exports (bijv. een nachtelijke back-up) roep je in plaats daarvan de actie **`annuals.export_csv`** aan. Die geeft de CSV altijd terug als antwoordgegevens en schrijft hem desgewenst tegelijk naar een bestand op de HA-host:

**Exporteren en het antwoord lezen**

```yaml
action: annuals.export_csv
response_variable: export
```

**Direct naar een bestand exporteren**

```yaml
action: annuals.export_csv
data:
  file_path: /config/annuals/backup.csv
```

`file_path` moet in een map liggen die onder `homeassistant: allowlist_external_dirs` in `configuration.yaml` staat, net als bij de CSV-import.
