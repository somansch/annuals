---
title: "Eksport af begivenheder"
description: "En CSV-fil med dine begivenheder, fra indstillingerne eller med en handling."
---

Find **hub-posten "Annuals Indstillinger"** under **Indstillinger → Enheder & tjenester → Annuals**, klik på **Konfigurér**, og vælg **"Eksporter begivenheder til CSV"** – den laver straks filen, tilbyder et **downloadlink** (en rigtig fil med præcis de samme kolonner som CSV-importen – se [Import af en CSV-fil](../import-csv/) – så en nyeksporteret fil kan importeres igen uændret) og viser den som reserve også direkte som en kodeblok, der kan kopieres. Den downloadede fil begynder med et UTF-8-byte order mark, så et regneark åbner den med navne med accenter intakte; importen læser den under alle omstændigheder. Kun manuelt tilføjede begivenheder og begivenheder importeret fra CSV/ICS/vCard er med; importerede helligdage er ikke, dem importerer du i stedet igen via [Import af helligdage](../holidays/).

**Brug Ctrl/Cmd+klik (eller højreklik → "Gem link som") på downloadlinket, ikke et almindeligt klik** – Home Assistants egen brugerflade opfanger et almindeligt klik på ethvert link i denne slags dialog til sin egen navigation i appen, så downloaden aldrig sker. Det står også i selve dialogen som en påmindelse.

Til planlagte/automatiserede eksporter (f.eks. en natlig sikkerhedskopi) kalder du i stedet handlingen **`annuals.export_csv`**. Den returnerer altid CSV'en som svardata og skriver den eventuelt samtidig til en fil på den maskine, Home Assistant kører på:

**Eksporter og læs svaret**

```yaml
action: annuals.export_csv
response_variable: export
```

**Eksporter direkte til en fil**

```yaml
action: annuals.export_csv
data:
  file_path: /config/annuals/backup.csv
```

`file_path` skal ligge i en mappe, der er angivet under `homeassistant: allowlist_external_dirs` i `configuration.yaml`, ligesom ved CSV-import.
