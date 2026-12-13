---
title: "Blueprint dei promemoria"
description: "Promemoria in anticipo, senza scrivere YAML."
---

Un [blueprint](https://github.com/somansch/annuals/blob/main/blueprints/automation/annuals/annual_reminders.yaml) di automazione pronto all'uso copre il caso comune «avvisami in anticipo» senza che tu debba scrivere YAML:

[![Apri la tua istanza di Home Assistant e mostra la finestra di importazione dei blueprint con un blueprint specifico già compilato.](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fraw.githubusercontent.com%2Fsomansch%2Fannuals%2Fmain%2Fblueprints%2Fautomation%2Fannuals%2Fannual_reminders.yaml)

- **Scegli** un elenco di eventi selezionati a mano, oppure tutti gli eventi di uno o più tipi (ad es. tutti i compleanni e gli anniversari di matrimonio) - senza dover elencare le entità una per una né aggiornare l'automazione quando aggiungi un nuovo evento.
- **Filtra** per VIP e/o Important, ciascuno impostato in modo indipendente su «deve essere» (must be) o «NON deve essere» (must NOT be) - e quando entrambi sono attivi, scegli se devono valere insieme (AND) o se ne basta uno (OR).
- **Eventi di più giorni (Multi-day events)**: per un evento unico con una data di fine (un viaggio, una conferenza), conta i giorni fino a quello in cui inizia, quello in cui finisce, o entrambi - ciascuno con le stesse soglie di «giorni prima». Il promemoria della fine riceve una propria attività, così completare «fare le valigie» non si porta via il promemoria del ritorno a casa.
- **Filtra le festività (Holiday filters)** per **categoria** (Pubblica, Vacanze scolastiche, Bancaria, …) e per quale **parte di un periodo di più giorni** può generare un promemoria - inizio, fine o i singoli giorni. Tutto ciò a cui il filtro non si applica passa, quindi *Pubblica (Public) + Vacanze scolastiche (School)* con *Inizio delle vacanze (Start of the break)* avvisa di ogni festività pubblica, e delle vacanze scolastiche solo nel giorno in cui iniziano invece che in tutti e quarantacinque i giorni. Entrambi sono semplici filtri restrittivi e restano fuori dalla logica AND/OR di VIP/Important.
- **Più anticipi** in una volta, ad es. `7,1,0` per una settimana prima, il giorno prima e il giorno stesso - ognuno è un avviso singolo, non una ripetizione insistente.
- **Notifiche ovunque**, ciascuna nella propria sezione comprimibile - combinale liberamente:
  - **Notifica dell'app mobile (Mobile App Notify)**: invio push a uno o più dispositivi tramite la Companion App, ognuno con un pulsante «Fatto» (Done) da toccare - e con la foto della persona, dove l'evento ne ha una (vedi **Persona** in [Aggiungere un evento](../events/)).
  - **Notifiche (Notifications)**: compaiono nella campanella delle notifiche di Home Assistant e/o tengono aggiornato un aiutante di stato per la plancia (`input_text`) per una scheda Markdown/Entità.
  - **Annuncio vocale (Text-to-Speech Announcement)**: legge il promemoria su uno o più lettori multimediali con qualsiasi motore TTS - più promemoria nello stesso giorno vengono annunciati uno dopo l'altro, mai sovrapposti.
  - **Azioni personalizzate (Custom Actions)**: qualsiasi altra cosa con il normale editor delle azioni - e-mail/SMTP, WhatsApp/Telegram/Signal/ntfy, ciò che vuoi.
- **Testo personalizzabile**: il titolo e il messaggio della notifica sono template che puoi modificare, con variabili per il nome dell'evento, il tipo, il numero di occorrenza, i giorni mancanti e altro - il tipo di evento e la frase del conto alla rovescia (`{{ ev_type }}`, `{{ reminder_message }}`) arrivano già tradotti nella lingua impostata in Home Assistant.
- **Monitoraggio facoltativo con una lista di attività (To-do Tracking)**: ogni promemoria in scadenza diventa un'attività in una lista di tua scelta, con il titolo della notifica come testo - data/ora di scadenza e descrizione vengono impostate automaticamente dalla data dell'evento e dal messaggio della notifica, quindi non c'è altro da compilare. Completarla (dalla lista, con il pulsante «Fatto» (Done) della notifica mobile o direttamente dalla [scheda per la plancia](../card-settings/#attività)) chiude il promemoria per sempre: una volta spuntata, quell'evento viene saltato anche da tutti i canali qui sopra, e non viene ricreato da un anticipo successivo o da una nuova esecuzione manuale.

Per tutti i dettagli su ciascuna opzione vedi le descrizioni dei campi del blueprint stesso (visibili quando ne crei un'automazione).
