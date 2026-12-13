---
title: "Importare un calendario o i contatti"
description: "Portare dentro eventi da un calendario ICS o da un file vCard."
---

## Calendario ICS

1. **Carica** il file `.ics`. Vengono lette solo le voci per l'intera giornata; le voci con orario (che non sono come un compleanno) vengono saltate automaticamente.
2. **Impostazioni** - tre, tutte facoltative:
   - **Scambia nome/cognome per tutte le voci**, per un calendario di origine che elenca prima il cognome.
   - **Usa l'anno trovato nella descrizione di ciascuna voce invece della sua data di inizio.** Molti calendari «Compleanni» esportati impostano ogni evento su un anno segnaposto fisso e nascondono il vero anno di nascita nella descrizione come testo, ad es. «nato nel 1985». Questa opzione cerca lì un anno plausibile e lo usa ogni volta che ne trova uno, altrimenti ripiega sull'anno della data di inizio.
   - **Tipo di evento** con cui importare - Compleanno per impostazione predefinita.
3. **Verifica** - ogni voce, una pagina alla volta per le liste di contatti lunghe, con la divisione proposta tra nome e cognome (all'ultimo spazio, ad es. «Anna Maria Miller» → nome «Anna Maria», cognome «Miller») e il compleanno stesso, tutto precompilato e modificabile, più una casella per escludere le voci che non vuoi. Un campo **Torna alla pagina precedente** in alto riporta alla pagina precedente, o dalla prima pagina al passaggio Impostazioni, senza perdere nulla di quanto già inserito. Le etichette dei campi in questa pagina sono mostrate solo in inglese, indipendentemente dalla lingua impostata.

Se giorno/mese e nome di una voce coincidono con un evento che hai già (dello stesso tipo), viene segnalata come possibile duplicato direttamente nel passaggio di verifica, con il nome della voce esistente - lascia deselezionata la casella «crea come nuovo» per aggiornare quella voce esistente invece di aggiungerne una seconda, oppure selezionala per avere entrambe una accanto all'altra.

Come per l'importazione CSV, ripeterla in seguito per lo stesso calendario aggiorna sul posto le voci che corrispondono esattamente (per tipo + giorno/mese + nome) invece di creare duplicati - e ciò che il passaggio di verifica non ha colto si può sempre correggere dopo con il pulsante **Configura** di quella voce, come per qualsiasi evento aggiunto manualmente.

## File vCard (.vcf)

Trova la **voce hub «Impostazioni di Annuals»**, fai clic su **Configura** e scegli **«Importa eventi» → «vCard»** - si apre prima una scelta tra due percorsi:

- **Importa compleanni** - la procedura è identica all'importazione ICS - caricamento, poi impostazioni (scambiare nome/cognome, scegliere il tipo di evento), poi la verifica a pagine con nome/data modificabili, il riconoscimento dei duplicati, la scelta tra creare come nuovo e aggiornare l'esistente, e il campo **Torna alla pagina precedente**. Vengono letti solo i contatti con un compleanno impostato - tutto il resto viene saltato.
- **Importa altre date (anniversari, ...)** - legge ogni data di un contatto *tranne* il compleanno: il campo standard «Anniversario», più qualsiasi data con etichetta personalizzata che la tua app dei contatti permette di aggiungere a ciascun contatto (ad es. «Anniversario», «Altro» o un'etichetta digitata a mano). Poiché non sono tutte dello stesso genere di evento, non c'è un unico tipo di evento da scegliere all'inizio - il passaggio delle impostazioni offre solo l'interruttore per scambiare i nomi, e nella verifica ogni voce riceve il proprio selettore del tipo di evento, preimpostato su Anniversario di matrimonio per tutto ciò che è etichettato «Anniversario» e altrimenti su Personalizzato (l'etichetta rilevata è mostrata accanto a ogni voce, così una supposizione sbagliata si nota e si corregge facilmente).

Ripetere in seguito uno dei due percorsi per gli stessi contatti/date aggiorna sul posto le voci che corrispondono esattamente, come per l'importazione ICS/CSV.
