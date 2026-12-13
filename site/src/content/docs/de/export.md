---
title: "Ereignisse exportieren"
description: "Eine CSV-Datei deiner Ereignisse, über die Einstellungen oder per Aktion."
---

Suche den **Hub-Eintrag „Annuals-Einstellungen“** unter **Einstellungen → Geräte & Dienste → Annuals**, klicke auf **Konfigurieren** und wähle **„Ereignisse als CSV exportieren“** – das erzeugt die Datei sofort, bietet einen **Download-Link** an (eine echte Datei mit genau denselben Spalten wie beim CSV-Import – siehe [CSV-Datei importieren](../import-csv/) –, eine frisch exportierte Datei lässt sich also unverändert wieder importieren) und zeigt sie als Ausweichlösung zusätzlich direkt als kopierbaren Codeblock an. Die heruntergeladene Datei beginnt mit einer UTF-8-Byte-Reihenfolge-Markierung, damit eine Tabellenkalkulation sie mit unversehrten Sonderzeichen in den Namen öffnet; der Import liest sie mit und ohne. Enthalten sind nur von Hand hinzugefügte und per CSV/ICS/vCard importierte Ereignisse; importierte Feiertage nicht, die importierst du stattdessen über [Gesetzliche Feiertage importieren](../holidays/) neu.

**Verwende beim Download-Link Strg/Cmd+Klick (oder Rechtsklick → „Link speichern unter“), keinen einfachen Klick** – die Oberfläche von Home Assistant fängt einen einfachen Klick auf jeden Link in so einem Dialog für ihre eigene Navigation ab, und der Download kommt dann nie zustande. Als Erinnerung steht das auch im Dialog selbst.

Für geplante/automatische Exporte (z. B. eine nächtliche Sicherung) rufst du stattdessen die Aktion **`annuals.export_csv`** auf. Sie gibt die CSV immer als Antwortdaten zurück und schreibt sie auf Wunsch gleichzeitig in eine Datei auf dem Home-Assistant-Host:

**Exportieren und die Antwort auslesen**

```yaml
action: annuals.export_csv
response_variable: export
```

**Direkt in eine Datei exportieren**

```yaml
action: annuals.export_csv
data:
  file_path: /config/annuals/backup.csv
```

`file_path` muss in einem Verzeichnis liegen, das unter `homeassistant: allowlist_external_dirs` in `configuration.yaml` aufgeführt ist, wie beim CSV-Import.
