---
title: "L'editor visivo"
description: "Com'è organizzato l'editor e perché mostra solo una parte di sé."
---

![Editor visivo della scheda Annuals](../../../assets/docs/annuals-card-editor.png)

L'editor è diviso in due pannelli. **Impostazioni** contiene ciò che la scheda mostra - **Generale** (titolo, lingua, formato data), **Eventi** (quali tipi includere, festività, attività, calendari esterni) e **Periodo** (giorni in anticipo, giorni passati, la soglia «a breve»). **Layout** contiene il suo aspetto - **Generale** (lista o timeline, e i filtri degli eventi), **Vista elenco** (le colonne di riga, i separatori, le azioni al tocco), **Timeline**, **Aspetto** (un blocco per elemento: il suo colore, il suo carattere, il suo stile), **Evidenziazione** (i badge e i colori per stato) e **Sfondo scheda**.

Sono molte impostazioni, e un modulo che le elencasse tutte insieme sarebbe inutilizzabile. Perciò l'editor mostra solo ciò che la tua scheda può davvero usare, e nient'altro. Nelle schede **Aspetto** ed **Evidenziazione**, inoltre, ogni blocco si ripiega in una sola riga: la scheda elenca ciò che si può impostare, e un clic su una riga la apre - il colore e il carattere di un elemento in Aspetto, i colori di un tipo di evento o di un calendario incorporato più in basso nella stessa scheda, l'icona e i colori di un badge o i colori di uno stato in Evidenziazione. Aprendone una si chiude la precedente. Gli interruttori che stanno su una riga del genere continuano a funzionare come interruttori, quindi un badge si attiva e si posiziona ancora dalla riga che lo nomina. Un controllo compare quando è vera una di queste due cose:

- **I dati esistono.** Le impostazioni Ora, Luogo e Descrizione aspettano che sia incorporato un [calendario esterno](../card-settings/#calendari-esterni); il filtro e il badge delle attività aspettano una [lista di attività](../card-settings/#attività); le impostazioni delle festività aspettano che le festività siano tra i tipi di evento selezionati, e ogni tipo di evento ha un blocco proprio solo finché quel tipo è selezionato.
- **La funzione è attivata.** Un campo colore compare quando il suo interruttore è attivo; il blocco della Barra di accento compare quando quella colonna è nella riga; le tre righe del Blocco data compaiono con la colonna Blocco data; ogni impostazione solo per l'elenco scompare nel layout Timeline, e viceversa; e l'intero pannello Timeline si riduce a una nota di una riga mentre la scheda è nel layout Lista.

Due regole evitano che questo nasconda qualcosa di cui hai ancora bisogno. **Tutto ciò che hai davvero configurato resta visibile**, anche quando la sua fonte sparisce - rimuovi una lista di attività e le impostazioni delle attività che avevi scelto sono ancora lì, pronte per la prossima. E un `{placeholder}` in una [colonna di testo libero](../card-list/#colonne-di-riga) conta come uso di quel campo, quindi `{name} turns {occurrence}` mantiene le voci Nome e Occorrenza elencate in Aspetto.

Ogni riga porta una **«i»** con una frase su ciò che fa, quindi nulla dipende dall'indovinare in base alla sola etichetta.

## Dove trovare cosa

| Dove nell'editor | Descritto in |
| --- | --- |
| Impostazioni → **Generale** | Titolo della scheda, una sezione **Pulsanti** per [il + e la matita e il cestino della riga](../card-navigation/#aggiungere-modificare-ed-eliminare-dalla-scheda), poi **Testo e formato**: la [riga «nessun evento»](../card/), [Formato data](../card-settings/#formato-data), Lingua e Conto alla rovescia |
| Impostazioni → **Eventi** | [Festività di più luoghi](../card-settings/#festività-di-più-luoghi), [Attività](../card-settings/#attività), [Calendari esterni](../card-settings/#calendari-esterni) |
| Impostazioni → **Periodo** | [**Ciò che è passato sparisce**](../card-settings/#ciò-che-è-passato), giorni in anticipo, giorni passati e la soglia «a breve» - un interruttore e tre semplici campi numerici; con la [Navigazione calendario](../card-navigation/#navigazione-calendario) attiva determinano l'elenco con cui la scheda si apre, e un periodo raggiunto sfogliando li ignora tutti tranne la soglia |
| Layout → **Generale** | La scelta del layout, e i filtri VIP / Important / attività aperte |
| Layout → **Vista elenco** | [Navigazione calendario](../card-navigation/#navigazione-calendario), [Colonne di riga](../card-list/#colonne-di-riga), [Separatori di giorni, settimane e mesi](../card-list/#separatori-di-giorni-settimane-e-mesi), [Comportamento al clic/tocco della riga](../card-list/#comportamento-al-clictocco-della-riga), e la piega e *Minimale* in [Dimensioni della scheda](../card/#dimensioni-della-scheda) |
| Layout → **Timeline** | [Layout Timeline](../card-timeline/) |
| Layout → **Aspetto** ed **Evidenziazione** | [Colori delle righe](../card-design/#colori-delle-righe), [Animazioni delle icone](../card-design/#animazioni-delle-icone) - e, tramite essi, il colore e il carattere di ogni elemento, più un blocco **Pulsanti** per [dimensione, icona e colore dei tre pulsanti](../card-navigation/#aggiungere-modificare-ed-eliminare-dalla-scheda) |
| Layout → **Sfondo scheda** | Un colore, un'immagine, il suo ridimensionamento e la sua opacità, tutto dietro un solo interruttore |
