---
title: "La scheda"
description: "Aggiungere la scheda, la sua lingua, le sue dimensioni e la scheda Calendario di Home Assistant."
---

Annuals include una propria scheda Lovelace (`custom:annuals-card`). Non c'è un pacchetto frontend separato da installare: è fornita con l'integrazione e si registra da sola.

Aggiungila a una plancia nel modo consueto - cerca «Annuals Card» nel selettore delle schede - oppure aggiungila **per entità**. Se lì scegli il sensore di un evento Annuals, uno dei calendari di Annuals o qualsiasi altro calendario, la scheda compare tra i suggerimenti, già configurata per ciò che hai scelto.

Tutto il resto si imposta nell'editor visivo, senza YAML: quali tipi di evento mostrare, il periodo, i filtri VIP e Important, l'aspetto di ogni elemento di una riga, come appaiono le righe passate, di oggi e a breve, e, se vuoi, un'immagine o un colore di sfondo. Se hai importato sia la data effettiva *sia* quella osservata di una festività, **Preferisci data osservata** (Impostazioni → Eventi) riunisce la coppia in una sola voce - toglie il suffisso «(observed)» e nasconde il duplicato.

Il testo dell'interfaccia della scheda (non le entità e i moduli di configurazione dell'integrazione, che seguono la lingua del tuo server) segue **la lingua del tuo profilo personale** - la **Lingua** nella pagina del tuo profilo (fai clic sul tuo nome in fondo alla barra laterale) - ed è disponibile nelle stesse 18 lingue del resto dell'integrazione.

Per cambiarla in una singola scheda, imposta **Lingua** (Impostazioni → Generale) su uno di quei 18 codici di lingua: la scheda si legge allora allo stesso modo per chiunque la veda, non importa con quale profilo - utile per un tablet a parete, una plancia di famiglia condivisa o semplicemente una scheda che vuoi in una lingua precisa. Riguarda insieme il testo della scheda e il formato di data/ora, così i due non finiscono mai in lingue diverse. Lasciata su **Automatico**, ognuno continua a vedere la propria lingua, esattamente come prima. L'*editor* della scheda resta sempre nella lingua del tuo profilo, quindi fissare una scheda su una lingua che non leggi non ti lascia mai bloccato in un modulo da cui non sai come uscire. Manca una lingua? Il link **«Manca la tua lingua?»** subito sotto apre una richiesta di funzionalità già compilata.

**Testo senza eventi** (Impostazioni → Generale) è ciò che la scheda scrive al posto dell'elenco quando non ha nulla da mostrare. Lasciato vuoto resta la frase integrata, tradotta nella lingua in cui si legge la scheda - allo stesso modo in cui un **Titolo della scheda** vuoto mantiene quello predefinito. Il suo aspetto sta in Layout → **Aspetto**, in un blocco direttamente sotto Titolo della scheda: un colore, una dimensione e i quattro interruttori di stile, come ogni altro elemento. Entrambi i layout ripiegano sulla stessa riga, quindi il blocco è sempre presente e non dipende dalle colonne di riga.

Una sola integrazione, sei modi di leggere gli stessi eventi - la vista elenco, la Timeline, una scheda Compatto di una sola riga, la riga Minimale, le attività che segue e un elenco in stile Agenda:

![Sei letture degli stessi eventi affiancate: l'elenco con il suo campo di ricerca, la Timeline, una scheda Compatto di una sola riga, la riga Minimale, le attività che segue e un'Agenda la cui barra di navigazione del calendario sta sopra un blocco data per ogni giorno](../../../assets/docs/annuals-card-summary.png)

## Dimensioni della scheda

In una vista a **sezioni** una scheda si può ridimensionare: apri il suo editor, scegli la scheda **Layout**, e un cursore imposta la larghezza in dodicesimi della sezione mentre l'altro imposta l'altezza in righe da 56px. La scheda occupa esattamente ciò che le viene dato. L'altezza segue il contenuto finché non fissi un numero di righe - **Altezza automatica** - perché questa scheda è proprio questo: un elenco lungo quanto gli eventi che contiene. Se l'altezza fissata è inferiore agli eventi, l'elenco scorre all'interno dell'altezza che ha.

Il minimo è **una riga**, e **sei colonne su dodici** nel layout Lista: sotto i 240px circa le righe iniziano a superare la propria larghezza e i nomi vanno a capo finché la scheda è alta il doppio. La **Timeline** ne chiede quattro, perché è un unico asse orizzontale che regge anche molto più stretto.

![Una scheda elenco alta, ripiegata dopo cinque eventi con una freccia sotto, una scheda Timeline e una scheda alta una riga che mostra un solo evento](../../../assets/docs/annuals-card-flexible-sizing.png)

**Ripiega il resto** (Layout → **Vista elenco**) mostra solo i primi eventi e mette il resto dietro una freccia, e **Eventi visibili** dice quanti ne stanno prima - tre, se non imposti altro. Il resto non viene nemmeno costruito finché non si tocca la freccia, quindi un lungo elenco oltre la piega non costa nulla. La freccia sta sotto l'elenco e non al suo interno, e resta ferma mentre l'elenco scorre. Toccarla è uno sguardo, non un'impostazione: non viene mai scritto nella plancia, quindi aprire una scheda sul tuo telefono non la apre per tutti gli altri. Solo nel layout Lista - la [Timeline](../card-timeline/) ha già i suoi **Dettagli** sotto l'asse.

**Minimale (una riga, bordi stretti)** sta direttamente sotto *Compatto* nella stessa scheda dell'editor, ed è offerto quando Compatto è attivo. Riduce i bordi della scheda da 16px a 6px e la spaziatura della riga da 6px a 2px, ed è ciò che fa entrare una sola riga in una scheda alta una riga di griglia - i bordi consueti da soli ne occupano più di metà, e una riga con un'icona ha bisogno di 42 dei 56px. La riga è centrata nell'altezza che resta invece di stare appesa al bordo superiore. Entrambe le riduzioni sono per una scheda che mostra **un solo evento**: con più eventi, il resto viene tagliato o bisogna scorrere, esattamente come prima.

## Scheda Calendario nativa

Aggiungi una **scheda Calendario** con una o più delle entità `calendar.annuals_<type>` per una vista calendario nativa:

![I calendari per tipo](../../../assets/docs/calendars.png)

**Le entità `calendar.annuals_*` di Annuals funzionano esattamente come ogni altro calendario di Home Assistant** - inseriscile nella scheda Calendario nativa, o in qualsiasi altra scheda personalizzata che supporti le entità calendario. **Oppure al contrario:** usa la scheda per la plancia di Annuals e porta i calendari che *hai già* (Google, CalDAV, Calendario locale, ...) accanto agli eventi di Annuals nella stessa scheda - vedi [Calendari esterni](../card-settings/#calendari-esterni).
