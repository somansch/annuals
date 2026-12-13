---
title: "Exporting events"
description: "A CSV file of your events, from the settings or by an action."
---

Find the **"Annuals Settings" hub entry** under **Settings → Devices & Services → Annuals**, click **Configure**, and pick **"Export events to CSV"** - it immediately generates the file, offers a **download link** (real file, using the exact same columns as CSV import - see [Importing a CSV file](../import-csv/) - so a freshly exported file can be re-imported unchanged), and also shows it inline as a copyable code block as a fallback. The downloaded file starts with a UTF-8 byte order mark, so a spreadsheet opens it with accented names intact; the import reads it either way. Only manually added and CSV/ICS/vCard-imported events are included; imported holidays aren't, re-import them via [Importing public holidays](../holidays/) instead.

**Use Ctrl/Cmd+click (or right-click → "Save link as") on the download link, not a plain click** - Home Assistant's own UI intercepts a plain click on any link inside this kind of dialog for its own in-app navigation, which never lets the download happen. This is spelled out in the dialog itself as a reminder.

For scheduled/automated exports (e.g. a nightly backup), call the **`annuals.export_csv`** action instead. It always returns the CSV as response data, and optionally writes it to a file on the HA host at the same time:

**Export and read the response**

```yaml
action: annuals.export_csv
response_variable: export
```

**Export straight to a file**

```yaml
action: annuals.export_csv
data:
  file_path: /config/annuals/backup.csv
```

`file_path` must be inside a directory listed under `homeassistant: allowlist_external_dirs` in `configuration.yaml`, same as CSV import.
