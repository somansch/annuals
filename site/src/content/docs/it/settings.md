---
title: "Impostazioni di Annuals"
description: "Traguardi, liste di attività, importazione, esportazione e rimozione, in un unico posto."
---

Alcuni strumenti che riguardano tutti gli eventi - soglie dei traguardi, abbinamento con le liste di attività, importazione/esportazione in blocco, traduzioni dei nomi delle festività e rimozione in blocco - stanno in un unico posto, separato dai singoli eventi: la **voce hub «Impostazioni di Annuals»**, creata durante la [prima configurazione](../setup/). La trovi in **Impostazioni → Dispositivi e servizi → Annuals**; fai clic su **Configura**:

![Menu dell'hub Impostazioni di Annuals](../../../assets/docs/annuals-settings-summary.png)

## Impostazioni Annual (traguardi automatici)

Oltre al contrassegno manuale **VIP Annual** ([Aggiungere un evento](../events/)), Annuals può contrassegnare automaticamente un evento come **Important** in base al suo prossimo numero di occorrenza - ad es. un 18°, 30° o 50° compleanno, o un 25° anniversario di matrimonio. Viene calcolato per tipo di evento da un elenco di numeri di occorrenza che valgono come traguardi, modificabile in **Impostazioni di Annuals → Configura → Impostazioni Annual**.

Ogni tipo di evento ha il proprio elenco di numeri di occorrenza separati da virgole (ad es. `18,21,30,40,50,60,65,70,75,80,85,90,95,100` per i compleanni), precompilato con valori culturalmente sensati - cifre tonde più i compleanni «speciali» tradizionali, passi di 5 anni per gli anniversari lavorativi e così via. Modifica un campo per cambiarne i traguardi, oppure svuotalo del tutto per disattivare il riconoscimento «Important» per quel tipo. Per l'onomastico e gli eventi personalizzati non esiste una convenzione culturale, quindi sono vuoti per impostazione predefinita (mai automaticamente «Important») finché non imposti un tuo elenco.

Sia `vip` sia `important` sono disponibili come attributi del sensore (vedi [Entità create](../entities/)) e alimentano entrambi i filtri e i badge della [scheda per la plancia](../card/) - VIP è un contrassegno manuale e permanente su un singolo evento; Important è automatico e vero solo nell'anno specifico in cui si raggiunge un traguardo.

Lo stesso modulo termina con un campo **Liste di attività**, che sceglie le liste `todo.*` le cui attività ancora aperte devono segnare un evento. Ogni sensore di evento porta allora un attributo `todo` (vedi [Entità create](../entities/)) - `true` finché almeno un'attività aperta gli è abbinata, `false` altrimenti - così un template, un'automazione o qualsiasi altra scheda può reagire a «per questo evento c'è ancora qualcosa da fare» senza passare dalla scheda Annuals. Un'attività viene abbinata nello stesso modo in cui lo fa la [scheda per la plancia](../card-settings/#attività): prima in base alla sua scadenza, poi a seconda che il suo testo nomini l'evento (nome completo, nome, tipo, numero di occorrenza), e un'attività che si adatta ugualmente bene a due eventi resta non abbinata. L'attributo si aggiorna ogni volta che cambia una delle liste scelte, e di nuovo dopo mezzanotte quando scatta la prossima data di ogni evento; lascia vuoto il campo per disattivare la funzione, e `todo` sarà semplicemente `false` ovunque.

Questo campo è volutamente separato dall'opzione **Attività** della scheda: questo sta sul server ed è condiviso da tutto ciò che legge il sensore, mentre quello della scheda vale per la singola scheda e le passa anche le attività stesse, di cui ha bisogno per permetterti di completarle. Di solito sono impostati sulle stesse liste, ma nessuno dei due richiede l'altro.

## Importa eventi

![Selettore della fonte in Importa eventi](../../../assets/docs/annuals-settings-import.png)

Scegli una fonte da cui importare - utile per portare dentro in una volta un'intera lista di contatti, un calendario o le festività di un paese, invece di aggiungere gli eventi uno per uno:

- **[CSV](../import-csv/)** - un semplice file di foglio di calcolo, una riga per evento.
- **[Calendario ICS](../import-calendar/#calendario-ics)** - un calendario «Compleanni» esportato.
- **[vCard](../import-calendar/#file-vcard-vcf)** - un biglietto di contatto esportato, o i compleanni o ogni altra data del contatto (anniversari, ...).
- **[Festività](../holidays/)** - le festività di un intero paese (e, se vuoi, di una regione/provincia).
- **[Borse](../stock-exchange/)** - i giorni in cui una borsa è chiusa e quelli in cui chiude prima.

## Esporta eventi in CSV

Genera un CSV di tutti gli eventi che hai aggiunto o importato da un file CSV, ICS o vCard, pronto da reimportare senza modifiche o da conservare come backup - vedi [Esportare gli eventi](../export/).

## Rimuovi eventi

Rimuove solo gli eventi effettivamente creati da una determinata fonte - **Importati da ICS**, **Importati da vCard**, **Festività** o **Borse** - senza toccare gli eventi aggiunti manualmente, quelli importati da CSV o quelli di qualsiasi altra fonte. La pagina di ciascuna importazione spiega nel contesto la propria opzione di rimozione. Le festività si possono rimuovere a lotti per paese/regione, più lotti alla volta o tutte in un colpo solo.

## Elimina tutti i dati di Annuals

Rimuove definitivamente tutte le voci degli eventi, i calendari condivisi e l'hub stesso - l'intera integrazione e tutto ciò che ha creato. Prima che venga eliminato qualcosa va confermata una schermata di avviso; l'operazione non può essere annullata.
