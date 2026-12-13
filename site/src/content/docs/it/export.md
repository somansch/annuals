---
title: "Esportare gli eventi"
description: "Un file CSV dei tuoi eventi, dalle impostazioni o con un'azione."
---

Trova la **voce hub «Impostazioni di Annuals»** in **Impostazioni → Dispositivi e servizi → Annuals**, fai clic su **Configura** e scegli **«Esporta eventi in CSV»** - il file viene generato subito, con un **link per scaricarlo** (un file vero, con esattamente le stesse colonne dell'importazione CSV - vedi [Importare un file CSV](../import-csv/) - così un file appena esportato si può reimportare senza modifiche), e come alternativa viene mostrato anche direttamente lì, in un blocco di codice da copiare. Il file scaricato inizia con un byte order mark UTF-8, così un foglio di calcolo lo apre con i nomi accentati intatti; l'importazione lo legge in entrambi i casi. Sono inclusi solo gli eventi aggiunti manualmente e quelli importati da CSV/ICS/vCard; le festività importate no, per quelle usa di nuovo [Importare le festività](../holidays/).

**Sul link usa Ctrl/Cmd+clic (oppure clic destro → «Salva link con nome»), non un clic semplice** - l'interfaccia di Home Assistant intercetta un clic semplice su qualsiasi link in questo tipo di finestra per la propria navigazione interna, e il download non parte mai. Lo ricorda anche la finestra stessa.

Per esportazioni programmate/automatizzate (ad es. un backup notturno), richiama invece l'azione **`annuals.export_csv`**. Restituisce sempre il CSV come dati di risposta e, se vuoi, lo scrive allo stesso tempo in un file sull'host di HA:

**Esportare e leggere la risposta**

```yaml
action: annuals.export_csv
response_variable: export
```

**Esportare direttamente in un file**

```yaml
action: annuals.export_csv
data:
  file_path: /config/annuals/backup.csv
```

`file_path` deve trovarsi in una cartella elencata in `homeassistant: allowlist_external_dirs` in `configuration.yaml`, come per l'importazione CSV.
