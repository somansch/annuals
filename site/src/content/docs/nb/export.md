---
title: "Eksportere hendelser"
description: "En CSV-fil med hendelsene dine, fra innstillingene eller med en handling."
---

Finn **hub-oppføringen «Annuals-innstillinger»** under **Innstillinger → Enheter og tjenester → Annuals**, klikk på **Konfigurer**, og velg **«Eksporter hendelser til CSV»** – filen lages med en gang, du får en **nedlastingslenke** (en ekte fil, med nøyaktig de samme kolonnene som CSV-importen – se [Importere en CSV-fil](../import-csv/) – så en nylig eksportert fil kan importeres igjen uendret), og innholdet vises også direkte som en kodeblokk du kan kopiere, som reserveløsning. Den nedlastede filen begynner med et UTF-8-byterekkefølgemerke, slik at et regneark åpner den med aksenter i navn intakt; importen leser den uansett. Bare hendelser som er lagt til for hånd eller importert fra CSV/ICS/vCard, er med; importerte helligdager er det ikke, importer dem på nytt med [Importere helligdager](../holidays/) i stedet.

**Bruk Ctrl/Cmd+klikk (eller høyreklikk → «Lagre lenke som») på nedlastingslenken, ikke et vanlig klikk** – Home Assistants eget grensesnitt fanger opp et vanlig klikk på enhver lenke i denne typen dialog for sin egen navigering i appen, og da starter nedlastingen aldri. Dette står også i selve dialogen som en påminnelse.

For planlagte/automatiske eksporter (f.eks. en nattlig sikkerhetskopi) kaller du handlingen **`annuals.export_csv`** i stedet. Den returnerer alltid CSV-en som svardata, og skriver den om ønskelig samtidig til en fil på HA-verten:

**Eksportere og lese svaret**

```yaml
action: annuals.export_csv
response_variable: export
```

**Eksportere rett til en fil**

```yaml
action: annuals.export_csv
data:
  file_path: /config/annuals/backup.csv
```

`file_path` må ligge i en mappe som står oppført under `homeassistant: allowlist_external_dirs` i `configuration.yaml`, akkurat som ved CSV-import.
