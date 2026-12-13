---
title: "Export udalostí"
description: "Súbor CSV s vašimi udalosťami, z nastavení alebo pomocou akcie."
---

Nájdite **centrálnu položku „Nastavenia Annuals“** v časti **Nastavenia → Zariadenia a služby → Annuals**, kliknite na **Konfigurovať** a vyberte **„Exportovať udalosti do CSV“** - súbor sa hneď vytvorí, ponúkne sa **odkaz na stiahnutie** (skutočný súbor s presne tými istými stĺpcami ako pri importe CSV - pozri [Import súboru CSV](../import-csv/) - takže čerstvo exportovaný súbor sa dá bez zmeny znova importovať) a ako záloha sa zobrazí aj priamo v dialógu ako kopírovateľný blok kódu. Stiahnutý súbor sa začína značkou poradia bajtov UTF-8, takže ho tabuľkový procesor otvorí s neporušenou diakritikou v menách; import ho prečíta v oboch prípadoch. Zahrnuté sú iba ručne pridané udalosti a udalosti importované z CSV/ICS/vCard; importované sviatky nie, tie namiesto toho znova importujte cez [Import štátnych sviatkov](../holidays/).

**Na odkaz na stiahnutie kliknite s klávesom Ctrl/Cmd (alebo pravým tlačidlom → „Uložiť odkaz ako“), nie obyčajným kliknutím** - samotné rozhranie Home Assistant v dialógoch tohto druhu zachytí obyčajné kliknutie na akýkoľvek odkaz pre vlastnú navigáciu v aplikácii, takže k stiahnutiu nikdy nedôjde. Pripomína to aj samotný dialóg.

Na plánované/automatické exporty (napr. nočnú zálohu) namiesto toho zavolajte akciu **`annuals.export_csv`**. Vždy vráti CSV ako údaje odpovede a voliteľne ho zároveň zapíše do súboru na hostiteľovi HA:

**Export a prečítanie odpovede**

```yaml
action: annuals.export_csv
response_variable: export
```

**Export priamo do súboru**

```yaml
action: annuals.export_csv
data:
  file_path: /config/annuals/backup.csv
```

`file_path` musí ležať v priečinku uvedenom pod `homeassistant: allowlist_external_dirs` v `configuration.yaml`, rovnako ako pri importe CSV.
