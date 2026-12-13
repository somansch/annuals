---
title: "Cosa mostra la scheda"
description: "Formato data, conto alla rovescia, festività di più luoghi, attività e calendari esterni."
---

## Formato data

**Formato data** (Impostazioni → Generale) decide come la [colonna Data](../card-list/#colonne-di-riga) scrive la data di un evento. Otto opzioni, ognuna elencata nel menu a discesa come una data vera e non come un nome, così scegli guardando il risultato:

| Opzione | en-US | de |
|---|---|---|
| Breve (predefinito) | Aug 11 | 11. Aug. |
| Breve, anno quando serve | Aug 11 / Aug 11, 2027 | 11. Aug. / 11. Aug. 2027 |
| Breve con giorno della settimana | Wed, Aug 11 | Mi., 11. Aug. |
| Numerico | 8/11 | 11.8. |
| Numerico con anno | 8/11/2027 | 11.8.2027 |
| Lungo | August 11, 2027 | 11. August 2027 |
| Solo giorno della settimana | Wednesday | Mittwoch |
| Completo | Wed, Aug 11, 2027 | Mi., 11. Aug. 2027 |

L'ordine di giorno/mese, i separatori e la grafia dei mesi vengono dai dati di localizzazione del browser, quindi ognuna delle 18 lingue ha le proprie convenzioni senza che tu debba configurare nulla. La seconda opzione aggiunge l'anno solo alle date fuori dall'anno in corso - comoda in una scheda di eventi annuali, dove l'anno è superfluo fino all'unica voce per cui non lo è (un [evento unico](../one-time/#sulle-schede-di-home-assistant) tra due anni, o un evento che ha appena superato Capodanno).

La stessa impostazione governa il segnaposto `{date}` nelle [colonne di testo libero](../card-list/#colonne-di-riga) e **Mostra data** del [layout Timeline](../card-timeline/), quindi una scheda si legge in modo uniforme. La data completa che appare toccando un conto alla rovescia ne è volutamente esclusa: il suo compito è scrivere il giorno per esteso senza ambiguità, qualunque cosa sia impostata per le colonne.

**Scrivere «Oggi»** (subito sotto) stabilisce se la colonna Data scrive «Oggi» invece della data nel giorno stesso dell'evento. Attivo per impostazione predefinita; disattivalo per una scheda che debba leggersi come un semplice elenco di date.

## Conto alla rovescia in settimane e mesi

**Conto alla rovescia** (Impostazioni → Generale) decide come viene scritta una distanza in giorni. **Settimane, mesi e anni**, il valore predefinito, mantiene i giorni per tutto ciò che è a meno di due settimane - *oggi*, *domani*, *tra 9 giorni* - e da lì in poi arrotonda all'unità che si legge in modo naturale: *tra 2 settimane* a 14 giorni, *tra 8 settimane* a 55, *tra 2 mesi* a 60, *tra 2 anni* a 730. **Giorni** è sempre *tra 47 giorni* e *120 giorni fa*, ciò che ogni scheda diceva prima che esistesse questa impostazione. La formulazione è quella del browser per la lingua della scheda, quindi *za 3 tygodnie* conta le settimane come fa il polacco senza che la scheda debba sapere come. Vale ovunque la scheda conti: la colonna Conto alla rovescia, il segnaposto `{when}` e la frase della [Timeline](../card-timeline/).

## Festività di più luoghi

Quando una scheda contiene festività di più di un paese o di una regione, tre impostazioni nella scheda Impostazioni → Eventi decidono come si leggono.

**Unisci le festività comuni a più paesi** riunisce una festività osservata in più luoghi in un'unica riga, con i luoghi elencati dopo il nome. **Formato regione** scrive una regione come `US (California)` invece di `US (CA)`; il paese resta in ogni caso un codice.

![Festività di cinque stati USA in un'unica scheda, con le festività comuni unite in una sola riga](../../../assets/docs/annuals-card-holiday-joined-2.png)

Le festività nazionali mostrano il solo paese (`US`), perché è lì che valgono; una riga unita elenca ogni luogo da cui proviene (`US (Hawaii) · US (Illinois)`).

**Paesi e regioni** limita la scheda a una parte di ciò che hai importato. Tutti selezionati significa nessun filtro, quindi un paese importato in seguito compare senza dover tornare sull'impostazione. Nota che le festività nazionali non hanno una regione, quindi selezionando solo `US (California)` si vedono le festività proprie della California senza quelle federali - aggiungi `US` per riaverle.

### Quando l'unione non avviene

L'unione si basa sul **nome**, quindi due luoghi che chiamano lo stesso giorno in modo diverso restano separati - `Day After Thanksgiving` e `Friday After Thanksgiving` nella schermata qui sopra sono lo stesso venerdì. A questo serve [Nome e traduzioni](../holidays/#nomi-delle-festività-nella-tua-lingua): rinominane uno come l'altro e al successivo aggiornamento la scheda li unisce.

Tra paesi diversi questo è il caso normale e non l'eccezione, perché la libreria `holidays` contiene i nomi di ogni paese nelle lingue di quel paese - e non c'è motivo per cui un calendario spagnolo o francese debba essere tradotto anche in tedesco. Importa il 15 agosto da Baviera, Saarland, Spagna, Francia e Italia e ottieni `Mariä Himmelfahrt`, `Asunción de la Virgen`, `Assomption` e `Ferragosto`: una festività, cinque voci, quattro nomi diversi, quindi si uniscono solo le due tedesche.

Dai una volta il nome tedesco alle tre non tedesche, e l'intero gruppo si riunisce in una sola riga:

![Una festività osservata in cinque luoghi di quattro paesi, unita in una sola riga](../../../assets/docs/annuals-card-holiday-joined.png)

Lo stesso accorgimento risolve il caso di un paese la cui lingua non è affatto coperta dalla libreria: qualunque sia il nome importato, puoi dargliene uno in ciascuna delle 18 lingue, e la scheda userà quello che corrisponde alla propria impostazione Lingua.

## Attività

Impostazioni → Eventi → **Attività** indica alla scheda una o più delle tue liste `todo.*` esistenti. Ogni evento che ha ancora un'attività aperta in una di esse riceve un piccolo badge a puntina sulla sua icona - un promemoria che resta qualcosa da fare, proprio dove stai già guardando:

![Badge a puntina delle attività nei layout Lista e Timeline](../../../assets/docs/annuals-card-todo-tasks.png)

Non serve collegare nulla a mano. La scheda capisce da sola quale attività appartiene a quale evento:

- **Prima la scadenza**, sempre. Un'attività senza scadenza, o con scadenza in un giorno diverso dall'evento, non viene mai abbinata - qualunque cosa dica il suo testo.
- **Poi il testo dell'attività**, che viene confrontato con **nome completo**, **nome**, **tipo** e **numero di occorrenza** dell'evento, in quest'ordine. Così «Comprare un regalo ad Anna Miller» vince su un semplice «Comprare un regalo» che ha in comune solo la data.
- **In caso di parità non si fa nulla.** Se un'attività si adatta ugualmente bene a due eventi di quel giorno, non viene abbinata a nessuno dei due invece di tirare a indovinare - il badge compare solo dove la scheda è davvero sicura.

Questo si combina in modo naturale con il monitoraggio facoltativo delle attività del [blueprint dei promemoria](../blueprint/) incluso, che scrive già la data e il nome dell'evento in ogni attività - ma le attività scritte a mano funzionano altrettanto bene, purché la scadenza sia giusta.

**Completa dalla scheda** (attivo per impostazione predefinita, stessa sezione): un clic sull'icona di un evento con badge chiede conferma e poi contrassegna come completate tutte le attività aperte di quell'evento. Funziona sull'icona della riga nel layout Lista, e sull'icona dell'intestazione e nell'elenco Dettagli aperto nel [layout Timeline](../card-timeline/). Disattivalo per lasciare il badge come semplice indicazione. Il badge su un punto dell'asse della Timeline è in ogni caso solo visivo, perché un clic su un punto apre già il suo tooltip.

![Clic sull'icona di un evento con badge per completarne l'attività dalla scheda](/annuals/docs/annuals-card-todo-tasks.gif)

**Solo attività aperte** (Layout → Generale → **Mostra / Nascondi**) trasforma lo stesso abbinamento in un filtro: vengono mostrati solo gli eventi che hanno ancora un'attività aperta. Restringe gli interruttori vicini **Solo VIP** / **Solo Important** invece di unirsi a loro - quei due si combinano tra loro come «uno o l'altro», e questo si applica poi in aggiunta, quindi tutti e tre attivi significano «gli eventi VIP o Important per cui resta qualcosa da fare». Come gli altri due, restringe solo gli eventi di Annuals: un evento di un [calendario esterno](#calendari-esterni) incorporato non può mai avere un'attività visibile alla scheda, quindi resta nell'elenco invece di essere escluso da una prova che non potrebbe mai superare.

L'icona e i colori del badge stanno con gli altri badge in Layout → Evidenziazione: un interruttore **Attività da fare**, l'icona MDI da usare (`mdi:pin` per impostazione predefinita) e colori separati per Lista/Timeline (il rosso del tema per impostazione predefinita) - esattamente gli stessi controlli di VIP e Important.

## Calendari esterni

Impostazioni → Eventi → **Calendari esterni** ti permette di incorporare una o più delle tue entità `calendar.*` di Home Assistant esistenti (Google, CalDAV, un aiutante Calendario locale, il calendario di un'altra integrazione, ...) accanto agli eventi di Annuals, nella stessa scheda. A differenza di un evento Annuals, un evento di un calendario esterno cade nella sua data reale - non in una «prossima occorrenza» annuale - e, in un giorno che condivide con altri eventi, viene ordinato secondo il proprio orario (prima gli eventi per l'intera giornata, poi quelli con orario dal primo all'ultimo); un evento Annuals è ordinato come se durasse l'intera giornata, a meno che non sia un [evento unico con un orario](../one-time/#un-orario).

Scegli quanti calendari vuoi nel selettore delle entità; gli eventi di ciascuno entro la finestra di giorni impostata nella scheda (`days_ahead`/`days_past`/`soon_days`, come per tutto il resto) vengono presi automaticamente - nessun passaggio di importazione, nessuna voce separata e nessun effetto sui filtri `types`/`categories`/VIP/Important di Annuals, che semplicemente non si applicano a un evento del calendario.

Una voce che copre più giorni - una vacanza in un calendario di famiglia condiviso, una conferenza, una pausa scolastica - segue **Eventi di più giorni** (Impostazioni → Eventi), la stessa impostazione di un [evento unico con una data di fine](../one-time/#eventi-che-durano-più-giorni): il suo primo giorno, l'ultimo, entrambi, o una riga al giorno. Ogni riga dice quale parte è, *Settimana bianca (inizio)* / *(fine)* / *(giorno 3)*, nella lingua della scheda. Una voce per l'intera giornata viene letta come la riporta Home Assistant, con la fine la mattina dopo - quindi una voce da lunedì a venerdì è di cinque giorni, non sei - e una con orario che supera la mezzanotte conta i giorni che tocca davvero, mantenendo l'ora di inizio nella prima riga e l'ora di fine nell'ultima. Un normale appuntamento, che inizia e finisce nello stesso giorno, resta com'è.

Per mostrare la fascia oraria, il luogo o la descrizione di un evento del calendario:

- **Layout Lista**: aggiungi una colonna **Ora**, **Luogo** e/o **Descrizione** ([Colonne di riga](../card-list/#colonne-di-riga)), oppure usa gli stessi tre interruttori direttamente nel campo Tipo (il gruppo **Solo calendari esterni** in [Colonne di riga](../card-list/#colonne-di-riga)) - in entrambi i casi restano vuoti per un evento che non ne ha nessuno.
- **Layout Timeline**: attiva **Mostra ora** / **Mostra luogo** / **Mostra descrizione** (Layout → Timeline → Opzioni) - ognuno si aggiunge nella stessa parentesi finale già usata da **Mostra data**, ad es. «...è tra 3 giorni (15:00–16:00 · Casa · Riunione settimanale)». Tutti e quattro sono interruttori indipendenti; può essere attiva qualsiasi combinazione (o nessuno).

L'icona di un evento del calendario viene dall'icona del calendario di origine. Il colore del punto/testo segue il **Colore del calendario** di quel calendario specifico - ogni calendario incorporato mantiene il proprio colore invece di condividerne uno. Il testo del suo «tipo» - dove una riga o una frase della Timeline ne mostrerebbe uno - è per impostazione predefinita il nome del calendario di origine, ad es. «Riunione del team - Famiglia», allo stesso modo in cui un evento Annuals mostra «Anna - Compleanno» (disattivalo con l'interruttore **Nome del calendario** quando Ora/Luogo/Descrizione dicono già abbastanza).

Ora, Luogo e Descrizione hanno ciascuno la propria riga in **Campi del calendario esterno** nella scheda Aspetto, sia che il campo stia in una colonna propria sia che stia in una colonna Tipo, così una descrizione lunga si può rimpicciolire senza ridurre l'ora sopra di essa. Tutti e tre usano per impostazione predefinita il colore del testo secondario del tema. Distinguerli dai campi Annuals intorno basta di solito a riconoscere a colpo d'occhio una voce di un calendario incorporato da un evento Annuals, senza aggiungere una colonna che lo dica. Il gruppo compare solo quando un calendario è davvero incorporato.

## Ciò che è passato

**Ciò che è passato sparisce** (Impostazioni → Periodo) toglie dalla scheda un evento di oggi una volta passata la sua ora di fine. Un appuntamento dalle 2 alle 3 sparisce alle 3, e uno con un inizio ma senza fine nel momento in cui comincia. La riga se ne va da sola: la scheda imposta un timer per quel minuto invece di aspettare che qualcos'altro la ridisegni, quindi una plancia lasciata aperta resta aggiornata.

Riguarda solo gli eventi con un orario - gli appuntamenti di un [calendario esterno](#calendari-esterni) e un evento Annuals a cui è stata data un'**Ora**. Un evento per l'intera giornata resta finché il giorno non è finito, come ha sempre fatto, e così tutto ciò che cade in un altro giorno. Mentre un periodo è a schermo tramite la [Navigazione calendario](../card-navigation/#navigazione-calendario), viene mostrato in ogni caso l'intero periodo, giorni passati compresi.

Attivo dall'inizio. Disattivato, gli eventi di oggi restano fino a mezzanotte.
