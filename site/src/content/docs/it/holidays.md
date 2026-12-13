---
title: "Festività"
description: "Importare le festività di un paese, le vacanze scolastiche e i nomi nella tua lingua."
---

Trova la **voce hub «Impostazioni di Annuals»** in **Impostazioni → Dispositivi e servizi → Annuals**, fai clic su **Configura** e scegli **«Importa eventi» → «Festività»**. Annuals usa la libreria Python [`holidays`](https://pypi.org/project/holidays/) - già una dipendenza di questa integrazione, non un download separato - che copre **oltre 250 paesi e territori e oltre 150 lingue** per i nomi delle festività, quindi le festività della maggior parte dei paesi sono disponibili da subito. Il selettore offre i 249 di essi che il selettore dei paesi di Home Assistant riconosce - il Regno Unito compare come `GB` (il suo codice ISO) invece dell'alias `UK` della libreria, e il Kosovo non è disponibile perché non ha affatto un codice ufficiale di due lettere.

La procedura ha tre passaggi:

1. **Paese** - sceglilo dall'elenco completo supportato dalla libreria `holidays`.
2. **Cosa importare per quel paese** - cinque scelte:
   - **Quale data**: la **data effettiva** di ogni festività, la sua **data osservata** nella pratica, o entrambe come eventi separati. Solo quella effettiva, per impostazione predefinita. Molti paesi spostano una festività che cade nel fine settimana a un giorno feriale vicino - una festività federale USA che cade di sabato viene osservata il venerdì precedente.
   - **Quali parti di un periodo di più giorni**, per i paesi che ne hanno - vedi [Vacanze scolastiche](#vacanze-scolastiche-e-altri-periodi-di-più-giorni) più avanti.
   - **Regioni/province**: lascia vuoto per le sole festività nazionali; scegliendone alcune si aggiungono le festività proprie di quelle regioni.
   - **Categorie** come `public`, `bank`, `school` o `catholic`. Quali siano offerte dipende interamente da ciò che forniscono i dati delle festività di quel paese - vedi la tabella più avanti.
   - **Lingua** dei nomi delle festività, anch'essa dipendente dal paese.

   Alcune categorie esistono solo per alcune regioni - *Facoltativa (donne)* dell'India è del solo Himachal Pradesh, le vacanze scolastiche della Germania sono per Land. Se vengono scelte senza una di quelle regioni, il passaggio lo dice e nomina le regioni che ne hanno, invece di proseguire senza importare nulla.
3. **Quali festività** - tutte le festività prodotte da quelle scelte, ognuna con la sua prossima data (`Thanksgiving Day - 26.11.2026`), nell'ordine in cui arrivano, con una casella di selezione ciascuna. Vengono importate solo quelle selezionate. Quando si scelgono più categorie, la categoria di ogni festività segue tra parentesi. Deselezionare una festività già presente in Annuals la lascia com'è; per rimuovere c'è **Rimuovi eventi → Festività**.

Una festività osservata in tutto il paese viene salvata **una volta sola**, senza regione, indipendentemente da quante regioni di quel paese importi; solo le festività proprie di una regione vengono tenute per regione. Importando California e Utah ottieni quindi un solo Thanksgiving, più il Cesar Chavez Day per la California e il Pioneer Day per lo Utah.

| Categoria | Significato |
|---|---|
| Pubblica | Festività nazionali stabilite per legge |
| Bancaria | Specificamente i giorni di chiusura delle banche |
| Amministrativa | Uffici pubblici/amministrativi chiusi |
| Vacanze scolastiche | Vacanze/pause scolastiche (di più giorni, ad es. le vacanze estive - vedi [Vacanze scolastiche](#vacanze-scolastiche-e-altri-periodi-di-più-giorni)) |
| Facoltativa | Festività facoltative/a discrezione |
| Facoltativa (donne) | Festività facoltative per le sole dipendenti donne (India: Himachal Pradesh - Raksha Bandhan, Karwa Chouth, Bhai Duj) |
| Non ufficiale | Osservata ma non prescritta per legge |
| De facto | Osservata nella pratica in tutto il paese, senza uno status giuridico formale (ad es. Svizzera, Svezia) |
| Mezza giornata | Festività di mezza giornata |
| Forze armate | Ricorrenze proprie dei militari |
| Giorno lavorativo | Un giorno lavorativo nonostante cada vicino a una festività (giorno di recupero) |
| Cattolica / Cristiana / Protestante / Ortodossa / Ebraica / Islamica / Induista / Sabea / Yazida | Ricorrenze religiose |
| Albanese / Armena / Bosniaca / Rom / Serba / Turca / Valacca | Ricorrenze di comunità etniche/minoritarie (per lo più il calendario multietnico della Macedonia del Nord) |

Quali categorie siano offerte per un dato paese dipende interamente da ciò che forniscono i dati di quel paese nella libreria `holidays` - la maggior parte ha solo Pubblica (e magari Bancaria/Vacanze scolastiche); quelle etniche e minoritarie qui sopra sono rare eccezioni proprie di singoli paesi.

Ripetere la procedura in seguito per lo stesso paese (e la stessa suddivisione) aggiorna gli eventi selezionati già presenti invece di creare duplicati. Una festività che il paese ha aggiunto nel frattempo compare nell'elenco non selezionata - selezionala per aggiungerla. Il risultato dice quali sono le une e le altre, ad es. `16 holiday event(s) queued for US (7 new, 9 updated)`. Una festività viene riconosciuta dal suo nome nella lingua predefinita della libreria, senza badare alle maiuscole - quella libreria ogni tanto riscrive le maiuscole di un nome e nient'altro (cinque delle dieci festività olandesi sono cambiate così tra due versioni), e prima questo faceva sì che una nuova importazione aggiungesse una seconda copia di ciascuna. Dove una coppia del genere esiste già, il primo avvio dopo l'aggiornamento alla v3.2.0 mantiene la grafia con le maiuscole, vi trasferisce i nomi di festività che hai digitato e rimuove l'altra, indicandole entrambe nel registro.

Scegliere **più categorie insieme ha sempre prodotto una sola voce per festività** dove coprono la stessa data - la libreria registra una festività di legge sia sotto *public* sia sotto *government*, spesso con un nome diverso in ciascuna. Dalla v3.2.0 questo vale anche quando le categorie vengono importate una dopo l'altra, e tra le categorie già importate: **vince public**. Una festività pubblica sostituisce qualsiasi altra cosa si trovi nella sua data, l'importazione di un'altra categoria viene saltata dove la data è già coperta, e tra due categorie non pubbliche resta quella importata per prima. Le vacanze scolastiche di più giorni ne sono escluse, e così la voce *(observed)* di una festività, che è volutamente separata da quella letterale.

## Vacanze scolastiche e altri periodi di più giorni

![Una scheda che elenca l'inizio e la fine delle vacanze scolastiche di due Länder tedeschi, più l'inizio e la fine di un viaggio di più giorni](../../../assets/docs/annuals-card-holiday-school-and-vacation.png)

La maggior parte delle festività dura un solo giorno. Le vacanze scolastiche no, e l'importazione le tratta per i periodi che sono. Tre caselle decidono cosa ottieni, in qualsiasi combinazione:

| Opzione | Crea | Predefinito |
|---|---|---|
| **Importa il primo giorno delle vacanze** | `Summer Break (start)` | Attivo |
| **Importa l'ultimo giorno delle vacanze** | `Summer Break (end)` | Disattivato |
| **Importa ogni giorno delle vacanze** | `Summer Break (day 1)` … `(day 45)`, un evento ciascuno | Disattivato |

Questi suffissi sono tradotti nella lingua di Home Assistant - un server tedesco scrive `(Beginn)`, `(Ende)`, `(Tag 3)`. La formulazione è fissata quando la voce viene creata, quindi cambiare in seguito la lingua del server non rinomina gli eventi che hai già.

Le opzioni compaiono solo per i paesi i cui dati contengono davvero periodi del genere - in pratica i pochi con una categoria **Vacanze scolastiche**. Tutto il resto si importa esattamente come prima.

**Il primo e l'ultimo giorno sono calcolati, non presi dai dati.** Un calendario scolastico elenca solo giorni di scuola: le vacanze autunnali 2026 della Baviera sono indicate da lun 2 nov a ven 6 nov. Ma la scuola finisce il venerdì prima e riprende il lunedì dopo, quindi le vacanze vanno in realtà da sab 31 ott a dom 8 nov - ed è questo che viene importato. Il primo giorno si trova contando all'indietro attraverso il fine settimana e le festività adiacenti, l'ultimo contando in avanti allo stesso modo. Il fine settimana viene dal paese stesso invece di essere dato per scontato come sabato e domenica, quindi anche il fine settimana venerdì/sabato di Israele produce le date giuste. Viene inclusa anche una festività accanto alle vacanze: un periodo di Berlino indicato come il solo venerdì dopo l'Ascensione viene importato da giovedì a domenica, perché il giovedì è l'Ascensione.

**Un nome può coprire più vacanze.** La Baviera registra sia le vacanze di febbraio sia quelle di Pasqua come `Oster-/Frühjahrsferien`; ogni Land tedesco registra la fine di alcune vacanze di Natale e l'inizio di quelle successive come `Weihnachtsferien`. Le vacanze vengono quindi individuate come serie di giorni consecutivi e non per nome, e un periodo a cavallo di Capodanno resta un unico periodo invece di essere diviso al 1° gennaio. Nemmeno una festività *dentro* le vacanze le divide, anche se non è un giorno di scuola e quindi non è elencata - le vacanze di Pasqua del Baden-Württemberg hanno nel mezzo il Venerdì santo, un fine settimana e il Lunedì dell'Angelo. Solo un normale giorno lavorativo in mezzo ne fa due periodi.

**I nomi uniti vengono separati.** Dove due vacanze condividono un nome composto, ognuna riceve il proprio: `Oster-/Frühjahrsferien` diventa `Osterferien` e `Frühjahrsferien`, e in inglese `Easter/Spring Break` diventa `Easter Break` e `Spring Break`. Quale metà vada a quali vacanze lo decidono le festività che il periodo contiene davvero, mai l'ordine in cui le metà sono scritte - la Baviera scrive prima la Pasqua, ma le vacanze di Pasqua sono le *seconde*, mentre quelle di febbraio sono le primaverili. Un periodo che non contiene alcuna festività riceve la metà che non ha una festività a cui ancorarsi; è così che le vacanze di febbraio della Baviera e quelle di marzo di Amburgo diventano entrambe `Frühjahrsferien`. Dove una lingua costruisce il composto al contrario - l'ucraino e il thailandese mettono prima la parola comune e separano la coda con la barra - il nome viene lasciato intero invece di essere diviso male. Le vacanze che non si possono distinguere così mantengono il nome unito, numerato `(2)`, `(3)`.

La schermata qui sopra è un'unica scheda che mostra tutto questo insieme - le vacanze scolastiche di Baviera e Baden-Württemberg importate con **primo giorno** e **ultimo giorno** selezionati, più un viaggio di più giorni ([Eventi che durano più giorni](../one-time/#eventi-che-durano-più-giorni)) e, alla voce *Vacation*, un normale evento unico di un giorno che non ha suffisso perché non c'è nulla da distinguere. Due dettagli meritano attenzione:

- **I due Länder differiscono dove differiscono davvero.** Le loro vacanze autunnali iniziano a una settimana di distanza (24 ott e 31 ott) e quelle di Natale a un giorno di distanza (23 dic e 24 dic), quindi restano righe separate. Ma entrambe le vacanze di Natale *finiscono* la stessa domenica, e con *Unisci le festività comuni a più paesi* attivo quell'unica riga elenca entrambi i luoghi: `DE (Baden-Württemberg) · DE (Bayern)`. L'unione avviene per parte delle vacanze, non per vacanze intere.
- **Ogni data è calcolata, nessuna è elencata.** Sab 24 ott, sab 31 ott, dom 1 nov, dom 8 nov - tutti giorni di fine settimana, nessuno un giorno di scuola, nessuno nel database delle festività. Sono i giorni in cui le vacanze iniziano e finiscono davvero.

> **Nota:** Se hai importato le vacanze scolastiche con una versione precedente, reimporta lo stesso paese e la stessa regione: quelle voci vengono aggiornate sul posto e passano dal primo giorno di scuola elencato al giorno in cui le vacanze iniziano davvero. Nulla viene duplicato, e non serve rimuovere nulla prima.

## Nomi delle festività nella tua lingua

Ogni festività importata mantiene il nome con cui è stata importata. Dove la libreria `holidays` non ha una traduzione per la tua lingua - o dove vuoi semplicemente una formulazione diversa - usa **Configura** su quella festività e scegli **Nome e traduzioni**: scegli una lingua, digita il nome, fatto. Anche il nome importato è modificabile, quindi `Assumption Day` può diventare `Assumption of Mary`.

Un giorno di borsa ha lì due campi, uno per formulazione: il suo **Nome**, lo stato del mercato (`European Central Bank closed`), precompilato con la formulazione di Annuals nella lingua che hai scelto, e il suo **Motivo**, la festività in cui cade (`New Year's Day`). La scheda mostra ciascuno nella lingua di chi guarda, dove ne hai scritto uno.

Questi nomi si esportano e si reimportano con un CSV proprio, separato dall'esportazione degli eventi: **Configura → Traduzioni delle festività**. Vi compaiono solo le festività a cui hai davvero dato un nome. Le sue colonne sono `country,subdivision,category,holiday_key,observed,language,name,status` - per un giorno di borsa `name` è il motivo e `status` il suo nome, per una festività `status` resta vuoto. Un file di prima che esistesse `status` si importa come ha sempre fatto.

Dare lo stesso nome alle versioni di una festività in più paesi permette inoltre alla scheda di riunirle in un'unica riga - vedi [Festività di più luoghi](../card-settings/#festività-di-più-luoghi).
