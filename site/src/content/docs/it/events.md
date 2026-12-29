---
title: "Aggiungere un evento"
description: "I generi di evento, i loro campi e le date che seguono una regola o un intervallo."
---

**Impostazioni → Dispositivi e servizi**, fai clic sul riquadro dell'integrazione **«Annuals»** per aprire l'elenco delle voci esistenti, poi **Aggiungi voce** - una volta per evento. (Passi da **Aggiungi integrazione** una volta sola, durante la [configurazione](../setup/); ogni evento successivo si aggiunge dall'interno del riquadro «Annuals».)

La prima schermata chiede **di che genere di evento si tratta**, perché la risposta decide cosa deve chiedere il modulo che segue:

| | Genere | Comprende |
|---|---|---|
| 🎂 | **Una data annuale di qualcuno** | Compleanno, Anniversario, Onomastico, Anniversario di matrimonio, Anniversario della morte, Compleanno animale, Anniversario lavorativo |
| ⏳ | **Un evento unico** | Evento unico - una data singola, eliminata automaticamente una volta passata, a meno che tu non la mantenga |
| 🗓️ | **Un evento personalizzato** | Personalizzato - la tua data annuale, in un giorno preciso o secondo una [regola](#date-che-sono-una-regola-non-un-giorno) |

Ogni genere riceve poi un modulo con i soli campi che lo riguardano, invece di un unico modulo con tutti i campi ed etichette che spiegano a quali tipi non si applicano. Modificando un evento in seguito questa schermata viene saltata: l'evento ha già scelto il suo genere, quindi **Configura** apre direttamente il suo modulo.

![La prima schermata quando si aggiunge un evento, che offre una data annuale di qualcuno, un evento unico o un evento personalizzato](../../../assets/docs/annuals-add-event.png)

| Campo | Descrizione |
|---|---|
| **Nome** | Di chi è questo evento (ad es. «Anna»). Diventa il titolo della voce e il nome dell'entità (insieme al Cognome, se impostato). |
| **Cognome** | Facoltativo, non offerto per le festività. Permette di tenere separati nome e cognome - ad es. per usare solo il nome in una scheda compatta e il nome completo altrove. Disponibile negli attributi del sensore `last_name` e `full_name` (nome e cognome, o solo il nome se non è impostato un cognome), e come segnaposto `{last_name}`/`{full_name}` e tipi di colonna dedicati nella [scheda per la plancia](../card/). |
| **Persona** | Facoltativo, solo per i sette tipi annuali. Una persona in Home Assistant la cui foto rappresenta questo evento: il sensore la porta come sua `entity_picture`, la [scheda per la plancia](../card/) la disegna al posto dell'icona e il [blueprint dei promemoria](../blueprint/) la allega alla notifica push. Una nuova foto della persona è una nuova foto anche qui. |
| **Tipo di evento** | I tipi compresi in questo genere - ognuno riceve un'icona adatta e un proprio calendario complessivo. Evento unico e Personalizzato comprendono ciascuno un solo tipo, quindi il loro menu a discesa dice quale è invece di offrire una scelta. Per lo stesso motivo non si può cambiare un evento da un genere all'altro; eliminalo e aggiungilo di nuovo. |
| **Giorno** / **Mese** | La data ricorrente. Volutamente campi separati invece di un selettore di data - un selettore ti costringerebbe a tornare indietro mese per mese per raggiungere un anno di nascita come il 1970. A un evento **Personalizzato** si può dare una regola invece di un giorno - *la prima domenica di settembre* - vedi [Date che sono una regola, non un giorno](#date-che-sono-una-regola-non-un-giorno) più avanti. |
| **Anno** | Digitalo direttamente (pochi tasti invece di un selettore). Facoltativo per un evento annuale o personalizzato - lascialo vuoto se sconosciuto e l'attributo `occurrence_number` viene nascosto, perché senza un anno di partenza non si può calcolare. Obbligatorio per un **evento unico**, che è una data esatta e non ha un anno sconosciuto da lasciare vuoto. |
| **Data di fine** | **Solo per gli eventi unici**, facoltativa - vedi [Eventi che durano più giorni](../one-time/#eventi-che-durano-più-giorni). |
| **Ora** / **Ora di fine** | **Solo per gli eventi unici**, facoltativa - vedi [Un orario](../one-time/#un-orario). |
| **Mantieni dopo la data** / **Giorni di mantenimento** | **Solo per gli eventi unici**, facoltativi - vedi [Mantenere un evento dopo la data](../one-time/#mantenere-un-evento-dopo-la-data). |
| **Posizione nel mese** / **Giorno della settimana** | **Solo per gli eventi personalizzati**, facoltativi, entrambi insieme - vedi [Date che sono una regola, non un giorno](#date-che-sono-una-regola-non-un-giorno). |
| **Si ripete ogni** / **…mesi o anni** | **Solo per gli eventi personalizzati**, facoltativi, entrambi insieme - vedi [Date che si ripetono ogni pochi mesi o anni](#date-che-si-ripetono-ogni-pochi-mesi-o-anni). |
| **Sovrascrivi icona** | Facoltativo. Il selettore di icone nativo di Home Assistant. Lascialo vuoto per usare l'icona predefinita del tipo. |
| **VIP Annual** | Facoltativo, disattivato per impostazione predefinita. Contrassegna questo singolo evento come VIP - indipendentemente dal tipo o dal numero di occorrenza, ad es. il compleanno di un familiare stretto che vuoi sempre in risalto. È solo un contrassegno di visualizzazione: la [scheda per la plancia](../card/) può filtrare i soli eventi VIP e mostrare un badge apposito. |
| **Deceduto/a** | Facoltativo, disattivato per impostazione predefinita, per compleanni, onomastici, compleanni degli animali e anniversari di matrimonio: la persona è deceduta. Il giorno resta e viene contrassegnato - il sensore porta `deceased: true`, il suo promemoria dice *Sarebbe stato oggi* e la scheda dice cosa sarebbe stato quel giorno. Vedi [Giorni di persone decedute](../special-days/#giorni-di-persone-decedute). |

| Tipo | Icona predefinita |
|---|---|
| Compleanno | `mdi:cake-variant` |
| Anniversario | `mdi:calendar-star` |
| Onomastico | `mdi:calendar-account` |
| Anniversario di matrimonio | `mdi:ring` |
| Anniversario della morte | `mdi:candle` |
| Compleanno animale | `mdi:paw` |
| Anniversario lavorativo | `mdi:briefcase` |
| Personalizzato | `mdi:calendar-heart` |
| Evento unico | `mdi:timer-sand` |

L'**evento unico** è diverso da tutti gli altri tipi: non si ripete mai, quindi il suo anno è obbligatorio (non facoltativo), e non ha né numero di occorrenza né traguardi in Impostazioni Annual. Una volta passata la data, viene eliminato automaticamente alla mezzanotte successiva - nessuna pulizia a mano. È pensato per una singola cosa con una data verso cui vuoi un conto alla rovescia, ad es. una vacanza di famiglia prenotata, che non ha motivo di restare una volta finita. Dove un motivo c'è - una data da cui contare i giorni trascorsi - attiva [Mantieni dopo la data](../one-time/#mantenere-un-evento-dopo-la-data).

Altri due tipi, **Festività** e **Borsa**, non sono offerti in questo modulo - una festività non ha un proprio giorno/mese/anno unico (la data di una festività cambia secondo il paese e l'anno), quindi si crea solo tramite [Importare le festività](../holidays/), e il giorno di una borsa tramite [la sua importazione](../stock-exchange/).

Per modificare o rimuovere un evento in seguito, trova la sua voce in **Impostazioni → Dispositivi e servizi → Annuals** e usa **Configura** (modificare) o il menu «⋮» (eliminare).

Per aggiungere molti eventi in una volta invece di uno alla volta vedi [Impostazioni di Annuals](../settings/), più avanti.

## Date che sono una regola, non un giorno

Alcune date non sono una data. La Festa della mamma è la seconda domenica di maggio, quindi un anno è il 10 maggio e quello dopo il 9; la Festa del papà in Australia è la prima domenica di settembre. Giorni come questi sono ricorrenze più che festività, quindi il database dietro a [Importare le festività](../holidays/) per lo più non li contiene - e un giorno e un mese fissi sarebbero giusti in un anno e sbagliati in tutti gli altri.

Perciò a un evento **Personalizzato** si può dare una regola invece di un giorno. Il suo modulo ha per questo due campi in più: **Posizione nel mese** (*Primo*, *Secondo*, *Terzo*, *Quarto* o *Ultimo*) e **Giorno della settimana**. Insieme al **Mese** sopra di essi, questa è tutta la regola. Lasciali entrambi vuoti - così si apre il modulo - e l'evento mantiene il semplice giorno e mese che hai inserito, esattamente come prima.

I due campi ci sono nel modulo dell'evento personalizzato e in nessun altro: è questo il vantaggio di scegliere prima il genere di evento. Ogni altro tipo è la data di una persona precisa: un compleanno cade nel giorno in cui è avvenuto, non nella seconda domenica di qualcosa.

| Ricorrenza | Regola |
|---|---|
| Festa della mamma (USA e la maggior parte dei paesi) | Seconda domenica di maggio |
| Festa del papà (USA, Regno Unito, Canada) | Terza domenica di giugno |
| Festa del papà (Australia, Nuova Zelanda) | Prima domenica di settembre |
| Friendship Day (USA) | Prima domenica di agosto |
| Sweetest Day (USA) | Terzo sabato di ottobre |

Alcune note sui casi limite:

- **I due campi vanno insieme.** Impostarne uno e non l'altro viene rifiutato invece di essere applicato a metà, così un evento non finisce mai in una data che nessuno ha scelto.
- **Il campo Giorno non viene letto finché c'è una regola** - resta esattamente come l'hai digitato, quindi cancellando la regola l'evento torna a quella data.
- **Non esiste un *Quinto*.** Due mesi su tre non hanno una quinta domenica, quindi sarebbe una scelta che nella maggior parte degli anni non produce nulla senza dirlo. ***Ultimo*** è ciò che intende chi lo cerca, ed è una regola a pieno titolo: *l'ultimo lunedì di maggio* in alcuni anni è il quarto lunedì e in altri il quinto.
- **San Valentino non rientra in questo caso**, anche se lo sembra - è il 14 febbraio ogni anno. Aggiungilo come evento personalizzato con un giorno e un mese, come prima.
- **Due forme che una regola di questo tipo non può esprimere**: una data contata a partire da un'altra (il Black Friday è il giorno dopo Thanksgiving; l'Election Day negli USA è il martedì dopo il primo lunedì di novembre), e tutto ciò che è legato alla Pasqua, che si sposta secondo un calcolo proprio. Entrambe richiedono comunque una data fissa ogni anno, o un calendario proprio.
- **Le festività che *sono* nel database delle festività non sono interessate.** Thanksgiving, Memorial Day e le altre si calcolano già anno per anno da sole - importale come al solito, e nulla di quanto scritto qui le riguarda.

Il sensore riporta in `next_date` dove è caduta la regola, come per ogni evento, e porta la regola stessa negli attributi `weekday` (lunedì = 0) e `nth` (`-1` per l'ultimo). Un evento senza regola non ha né l'uno né l'altro e resta invariato sotto ogni aspetto.

## Date che si ripetono ogni pochi mesi o anni

Non tutto ciò che merita un conto alla rovescia torna una volta all'anno. Il dentista ti vuole ogni sei mesi, la revisione dell'auto è ogni due anni, il passaporto ogni dieci - e un evento fatto come un compleanno, che si ripete ogni anno nel suo giorno, non può dirlo. Perciò a un evento **Personalizzato** si può dare invece un intervallo: **Si ripete ogni** con un numero, e accanto **…mesi o anni**. Insieme al giorno, mese e anno sopra di essi, questa è tutta la regola - *dal 10 marzo 2026, ogni 6 mesi* - e l'evento cade il 10 settembre 2026, il 10 marzo 2027 e così via, mantenendo il giorno del mese e arretrando all'ultimo giorno in un mese che non ha il 31.

Cosa ne consegue:

- **L'anno è necessario.** Un intervallo si conta dalla data salvata, e una data senza anno non ha nulla da cui contare - il modulo lo dice invece di tirare a indovinare.
- **Il numero di occorrenza conta i passi**, non gli anni: la data salvata è 0, un intervallo dopo è 1. Il badge sulla scheda e `occurrence_number` sul sensore si leggono entrambi così, e i [traguardi](../settings/#impostazioni-annual-traguardi-automatici) per Personalizzato valgono per questo numero come per ogni altro.
- **Non insieme a una regola.** *Ogni 6 mesi* e *la prima domenica del mese* sono due forme diverse di ricorrenza; il modulo rifiuta di averle entrambe.
- **Il calendario elenca ogni passo nel periodo** - un evento semestrale due volte in un anno, uno quinquennale per lo più nessuna - e la [navigazione calendario](../card-navigation/#navigazione-calendario) della [scheda per la plancia](../card/) fa lo stesso quando si sfogliano i mesi.
- **Il CSV lo contiene** in due colonne, `interval` e `interval_unit` - vedi [Importare eventi da un file CSV](../import-csv/).

Il sensore riporta `interval` e `interval_unit` come attributi, assenti in ogni evento che non ne ha uno. Lasciando vuoti entrambi i campi l'evento resta nel suo giorno una volta all'anno, esattamente come prima.
