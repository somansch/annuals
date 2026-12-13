---
title: "Export událostí"
description: "Soubor CSV s vašimi událostmi, z nastavení nebo pomocí akce."
---

Najděte **položku hubu „Nastavení Annuals“** v **Nastavení → Zařízení a služby → Annuals**, klikněte na **Nastavit** a vyberte **„Exportovat události do CSV“** – soubor se okamžitě vytvoří, nabídne se **odkaz ke stažení** (skutečný soubor s přesně stejnými sloupci jako import CSV – viz [Import souboru CSV](../import-csv/) – takže čerstvě exportovaný soubor lze beze změny znovu importovat) a pro jistotu se také zobrazí přímo v okně jako blok kódu ke zkopírování. Stažený soubor začíná značkou pořadí bajtů UTF-8, takže ho tabulkový procesor otevře s neporušenou diakritikou ve jménech; import ho přečte tak i tak. Zahrnuty jsou jen události přidané ručně a importované z CSV/ICS/vCard; importované svátky ne, ty místo toho importujte znovu přes [Import svátků](../holidays/).

**Na odkaz ke stažení použijte Ctrl/Cmd+klik (nebo pravé tlačítko → „Uložit odkaz jako“), ne obyčejné kliknutí** – samotné rozhraní Home Assistantu zachytí obyčejné kliknutí na jakýkoli odkaz v takovém dialogu pro vlastní navigaci v aplikaci, takže ke stažení vůbec nedojde. Jako připomínka je to napsáno i v samotném dialogu.

Pro plánované/automatizované exporty (např. noční zálohu) místo toho zavolejte akci **`annuals.export_csv`**. Vždy vrátí CSV jako data odpovědi a volitelně ho zároveň zapíše do souboru na hostiteli HA:

**Exportovat a přečíst odpověď**

```yaml
action: annuals.export_csv
response_variable: export
```

**Exportovat přímo do souboru**

```yaml
action: annuals.export_csv
data:
  file_path: /config/annuals/backup.csv
```

`file_path` musí ležet v adresáři uvedeném pod `homeassistant: allowlist_external_dirs` v `configuration.yaml`, stejně jako u importu CSV.
