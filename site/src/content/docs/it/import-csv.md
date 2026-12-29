---
title: "Importare un file CSV"
description: "Le colonne del file, come reimportarlo e come importare a orari programmati."
---

Trova la **voce hub «Impostazioni di Annuals»** in **Impostazioni → Dispositivi e servizi → Annuals**, fai clic su **Configura** e scegli **«Importa eventi» → «CSV»**. L'importazione è utile per portare dentro in una volta un'intera lista di contatti invece di aggiungere gli eventi uno per uno.

Il file ha bisogno di una riga di intestazione con queste colonne:

| Colonna | Obbligatoria | Descrizione |
|---|---|---|
| `name` | Sì | Di chi è questo evento. |
| `type` | Sì | Una delle chiavi interne inglesi, senza distinzione tra maiuscole e minuscole: `birthday`, `anniversary`, `name_day`, `wedding_anniversary`, `memorial`, `pet_birthday`, `work_anniversary`, `custom`, `one_time`. Sempre in inglese, indipendentemente dalla lingua impostata - le etichette tradotte qui non sono accettate. |
| `day`, `month` | Sì | La data ricorrente. |
| `year` | No, tranne che per `one_time`, dove è obbligatoria | Lascia vuoto se sconosciuto - non consentito per le righe `one_time`, vedi [Aggiungere un evento](../events/). |
| `icon` | No | Il nome di un'icona MDI (ad es. `mdi:cake-variant`) per sostituire quella predefinita del tipo. |
| `vip` | No | Accetta `1`/`true`/`yes`/`y`/`x` (senza distinzione tra maiuscole e minuscole) per contrassegnare l'evento come VIP. Altrimenti lascia vuoto o ometti la colonna. |
| `deceased` | No | Gli stessi valori di `vip`, per `birthday`, `name_day`, `pet_birthday` e `wedding_anniversary`: un giorno di una persona deceduta - vedi [Giorni di persone decedute](../special-days/#giorni-di-persone-decedute). Senza effetto su ogni altro tipo. |
| `last_name` | No | Tenuto separato da `name` - vedi [Aggiungere un evento](../events/). |
| `end_date` | No | Solo per le righe `one_time` - una data ISO `YYYY-MM-DD` successiva alla data della riga, che la rende un evento di più giorni (vedi [Eventi che durano più giorni](../one-time/#eventi-che-durano-più-giorni)). |
| `nth`, `weekday` | No | Solo per le righe `custom`, e solo entrambi insieme - la regola di ricorrenza descritta in [Date che sono una regola, non un giorno](../events/#date-che-sono-una-regola-non-un-giorno). `nth` va da `1` a `4`, oppure `-1` per l'ultimo del mese; `weekday` va da `0` per lunedì a `6` per domenica. Il `month` della riga è il mese a cui si applica la regola, e il suo `day` allora non viene letto. |
| `person` | No | Solo per i sette tipi annuali - l'id di un'entità `person.*` la cui foto rappresenta l'evento, vedi [Aggiungere un evento](../events/). |
| `interval`, `interval_unit` | No | Solo per le righe `custom`, solo entrambi insieme e solo con un `year` - l'intervallo di ripetizione descritto in [Date che si ripetono ogni pochi mesi o anni](../events/#date-che-si-ripetono-ogni-pochi-mesi-o-anni). `interval` è un numero intero, `interval_unit` è `months` o `years`. |
| `time`, `end_time` | No | Solo per le righe `one_time` - `HH:MM`, vedi [Un orario](../one-time/#un-orario). `end_time` richiede un `time`, e in una riga di un giorno deve essere successivo. |
| `keep_after`, `keep_days` | No | Solo per le righe `one_time` - `keep_after`, con gli stessi valori di `vip`, mantiene l'evento dopo la sua fine, `keep_days` è il numero di giorni per cui poi resta (vuoto: finché non lo elimini), vedi [Mantenere un evento dopo la data](../one-time/#mantenere-un-evento-dopo-la-data). |

Mantieni tutte le colonne anche quando un valore è vuoto - una riga a cui manca una virgola finale sposta a sinistra i valori seguenti. Una riga con una cella di troppo viene letta senza di essa. Le celle possono essere separate da virgole, punti e virgola o tabulazioni - ciò che usa la riga di intestazione - quindi un file salvato da un foglio di calcolo che scrive punti e virgola si importa così com'è.

```csv
name,type,day,month,year,icon,vip,last_name,end_date,nth,weekday,person,interval,interval_unit,time,end_time,deceased,keep_after,keep_days
Anna,birthday,12,4,1988,,,Miller,,,,person.anna,,,,,,,
Max,pet_birthday,3,9,2020,mdi:dog,,,,,,,,,,,,,
Acme Corp,work_anniversary,1,7,2015,,,,,,,,,,,,,,
Test Custom,custom,1,1,,mdi:test-tube,1,,,,,,,,,,,,
Family Vacation,one_time,15,7,2026,mdi:airplane,,,2026-07-29,,,,,,,,,,
Mothers Day,custom,1,5,,mdi:flower,,,,2,6,,,,,,,,
Dentist,custom,10,3,2026,mdi:tooth,,,,,,,6,months,,,,,
Concert,one_time,20,9,2026,mdi:music,,,,,,,,,20:00,22:30,,,
Moved In,one_time,1,3,2026,mdi:home,,,,,,,,,,,,1,
```

Reimportare in seguito lo stesso CSV - ad es. un file gestito centralmente e sincronizzato a orari programmati - non crea eventi duplicati. Ogni riga viene confrontata con le voci esistenti per tipo + giorno/mese + nome (non per anno o last_name, quindi correggere un anno di nascita sbagliato o aggiungere un cognome che mancava trova comunque la stessa persona); se c'è corrispondenza, i dati di quell'evento vengono aggiornati sul posto invece di aggiungerne un secondo. L'unica eccezione è una riga il cui cognome è diverso da quello che la voce corrispondente ha già: Anna Miller e Anna Smith, entrambe nate il 3 maggio, sono due persone e restano due eventi. Questo vale solo per gli eventi importati da CSV - gli eventi aggiunti manualmente non vengono mai toccati né abbinati da un'importazione successiva.

Per importazioni programmate o automatizzate (invece di passare ogni volta dall'interfaccia), richiama l'azione **`annuals.import_csv`** da un'automazione, da uno script o da Impostazioni → Strumenti → Azioni. Stesse colonne, stesso modo di evitare i duplicati dell'importazione a mano. Fornisci il CSV come testo diretto oppure come percorso sull'host di HA:

**Importare da un percorso di file**

```yaml
action: annuals.import_csv
data:
  file_path: /config/annuals/contacts.csv
```

**Importare da testo diretto**

```yaml
action: annuals.import_csv
data:
  content: |
    name,type,day,month,year,icon,vip,last_name
    Anna,birthday,12,4,1988,,,Miller
```

`file_path` deve trovarsi in una cartella elencata in `homeassistant: allowlist_external_dirs` in `configuration.yaml`. Combina l'azione con un **attivatore a orario** per tenere sincronizzato a orari programmati un CSV gestito centralmente, senza ricaricarlo a mano.
