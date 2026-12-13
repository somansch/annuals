---
title: "Configurazione"
description: "Dall'installazione al primo evento su una plancia."
---

La prima volta che vai in **Impostazioni → Dispositivi e servizi → Aggiungi integrazione → «Annuals»**, vengono creati solo la **voce hub «Impostazioni di Annuals»** e i suoi calendari condivisi - nessun modulo per gli eventi, ancora nulla da compilare. Gli eventi li aggiungi dopo, uno alla volta o tutti insieme ([Impostazioni di Annuals](../settings/)).

## Avvio rapido

1. **Installa** tramite [Marketplace (HACS)](../installation/#marketplace-hacs) (oppure [a mano](../installation/#a-mano)).
2. **Impostazioni → Dispositivi e servizi → Aggiungi integrazione → «Annuals»** - questo crea solo l'hub condiviso «Impostazioni di Annuals», ancora nessun modulo per gli eventi.
3. Apri il nuovo riquadro **«Annuals»** e fai clic su **Aggiungi voce** per creare il tuo primo evento - un nome, un tipo (ad es. Compleanno) e giorno/mese (anno facoltativo) ([Aggiungere un evento](../events/)). Ripeti per ogni evento, porta dentro un intero elenco in una volta con l'importazione [CSV](../import-csv/), [ICS](../import-calendar/#calendario-ics) o [vCard](../import-calendar/#file-vcard-vcf), oppure aggiungi le [festività](../holidays/) di un paese.
4. Aggiungi gli eventi a una plancia, in un modo o nell'altro:
   - Inserisci le entità `calendar.annuals_*` create nella [scheda Calendario nativa](../card/#scheda-calendario-nativa) o in qualsiasi altra scheda esistente che supporti le entità calendario.
   - Oppure usa la [scheda per la plancia](../card/) per una vista a elenco/compatta/timeline fatta apposta, e se vuoi aggiungi anche lì i calendari che hai già ([Calendari esterni](../card-settings/#calendari-esterni)).
5. Vuoi essere avvisato in anticipo invece di andare a guardare? Importa il [blueprint dei promemoria](../blueprint/) incluso e crea da esso un'automazione - senza YAML.
