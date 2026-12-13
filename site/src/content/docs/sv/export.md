---
title: "Exportera händelser"
description: "En CSV-fil med dina händelser, från inställningarna eller med en åtgärd."
---

Leta upp **hubbposten ”Annuals-inställningar”** under **Inställningar → Enheter och tjänster → Annuals**, klicka på **Konfigurera** och välj **”Exportera händelser till CSV”** – filen skapas direkt och erbjuds som en **nedladdningslänk** (en riktig fil med exakt samma kolumner som CSV-importen – se [Importera en CSV-fil](../import-csv/) – så att en nyss exporterad fil kan importeras igen oförändrad), och den visas också på plats som ett kodblock att kopiera, som reserv. Den nedladdade filen börjar med en byteordningsmarkering för UTF-8, så att ett kalkylprogram öppnar den med accenttecknen i namnen intakta; importen läser den på båda sätten. Bara händelser som lagts till för hand eller importerats från CSV/ICS/vCard tas med; importerade helgdagar gör det inte, importera dem igen via [importen av helgdagar](../holidays/) i stället.

**Använd Ctrl/Cmd+klick (eller högerklick → ”Spara länk som”) på nedladdningslänken, inte ett vanligt klick** – Home Assistants eget gränssnitt fångar upp ett vanligt klick på varje länk i en sådan dialogruta för sin egen navigering i appen, så att nedladdningen aldrig sker. Det står också i själva dialogrutan som en påminnelse.

För schemalagda/automatiska exporter (t.ex. en säkerhetskopia varje natt) anropar du i stället åtgärden **`annuals.export_csv`**. Den returnerar alltid CSV:n som svarsdata och skriver den vid behov samtidigt till en fil på HA-värden:

**Exportera och läs svaret**

```yaml
action: annuals.export_csv
response_variable: export
```

**Exportera direkt till en fil**

```yaml
action: annuals.export_csv
data:
  file_path: /config/annuals/backup.csv
```

`file_path` måste ligga i en katalog som är listad under `homeassistant: allowlist_external_dirs` i `configuration.yaml`, precis som vid import från CSV.
