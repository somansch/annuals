---
title: "Panoramica"
description: "Cosa fa Annuals e a cosa serve."
---

![Sei letture degli stessi eventi affiancate: l'elenco con il suo campo di ricerca, la Timeline, una scheda Compatto di una sola riga, la riga Minimale, le attività che segue e un'Agenda la cui barra di navigazione del calendario sta sopra un blocco data per ogni giorno](../../../assets/docs/annuals-card-summary.png)

Tenere traccia di compleanni, festività, anniversari e altre date annuali significa di solito usare un'app separata che devi ricordarti di controllare, oppure una voce di calendario che dice soltanto «Compleanno di Anna» senza dirti che quest'anno è il suo 30°. Annuals porta tutto questo in Home Assistant, così può comparire sulla tua plancia, alimentare le automazioni di notifica che hai già e rispondere a «quanti giorni mancano a X, e quale ricorrenza è» senza doverci mettere mano ogni anno.

## A cosa serve

- **Non dimenticare più un compleanno o un anniversario** - ricevi una notifica la mattina stessa, o un preavviso una settimana prima di un traguardo, con il sistema di notifiche che hai già (app mobile, Alexa, TTS, qualunque cosa tu usi) oppure con il [blueprint dei promemoria](blueprint/) incluso, che lo configura per te senza YAML.
- **Sapere a colpo d'occhio quale occorrenza è** - «Anna compie 30 anni» invece di «Compleanno di Anna», calcolato automaticamente dall'anno che hai inserito una volta sola.
- **Seguire più dei compleanni** - festività, onomastici, anniversari di matrimonio, anniversari della morte, compleanni degli animali, anniversari lavorativi o qualsiasi cosa personalizzata, ognuno con la propria icona e il proprio calendario complessivo.
- **Importare le festività di un intero paese** in pochi clic, divise per categoria (pubbliche, bancarie, vacanze scolastiche, religiose, ...) - e scegliere esattamente quelle che vuoi.
- **Sapere quando la borsa è chiusa** - importa i giorni in cui New York, Londra, Francoforte, Tokyo o un altro mercato è chiuso o chiude prima, come [giorni di borsa](stock-exchange/) con un calendario proprio: *New York Stock Exchange chiusa dalle 13:00*, per il giorno dopo Thanksgiving.
- **Mettere in risalto quelli che contano di più** - contrassegna i familiari stretti come **VIP** perché spicchino sempre, e lascia che i traguardi a cifra tonda (18°, 30°, 50°, ...) si contrassegnino da soli come **Important**, sia sulla scheda inclusa sia nelle tue automazioni.
- **Portare dentro un'intera lista di contatti in una volta** tramite importazione CSV, calendario ICS o vCard, invece di aggiungere le voci una per una.
- **Contare i giorni che mancano a una singola data che non si ripete** - una vacanza prenotata, un appuntamento, una data di consegna - con un **evento unico**, che si elimina automaticamente il giorno dopo essere passato.
- **Vedere cosa resta da fare** - indica alla scheda le tue liste di attività e ogni evento con un'attività aperta riceve un badge a puntina sulla sua icona, su cui puoi fare clic per completare l'attività ([Attività](card-settings/#attività)).
- **Vedere tutto in un unico posto** - incorpora i calendari di Home Assistant che hai già (Google, CalDAV, Calendario locale, ...) accanto agli eventi di Annuals nella stessa scheda, come elenco di righe, come frase compatta di una sola riga o come timeline orizzontale.

## Come funziona

Annuals segue eventi che si ripetono ogni anno - compleanni, festività, anniversari, onomastici, anniversari di matrimonio, anniversari della morte o qualsiasi cosa personalizzata - e per ciascuno indica quanti giorni mancano alla prossima occorrenza e quale numero di occorrenza sarà (ad es. il 30° compleanno di qualcuno).

Ogni evento è una voce di configurazione a sé, lo stesso schema che Home Assistant usa per le integrazioni di tipo «aiutante» (Generic Thermostat, Threshold, Derivative, ...). Perciò trovare e modificare in seguito un evento specifico non richiede un selettore apposito in questa integrazione - **Impostazioni → Dispositivi e servizi** ha già un campo di ricerca, e un clic su **Configura** di una voce apre il modulo di quell'unico evento già compilato, pronto da modificare.

**Domande, riscontri, o semplicemente curiosità su cosa ne fanno gli altri?** Partecipa alla discussione nel [thread della community di Home Assistant](https://community.home-assistant.io/t/annuals-more-than-just-a-birthday-tracker/1017120).
