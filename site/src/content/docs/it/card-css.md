---
title: "Variabili CSS"
description: "Dare un tema a tutte le schede Annuals in una volta."
---

Ogni colore, dimensione del carattere e stile del carattere che l'editor della scheda può impostare è anche una proprietà CSS personalizzata, con una catena di ripiego che termina nelle variabili del tema di Home Assistant. Quindi:

- Lasciare un campo **vuoto** nell'editor della scheda gli fa ereditare il valore dal tuo **tema** (o da qualsiasi CSS personalizzato) invece di un valore fisso.
- Impostarlo nell'editor sostituisce il tema per quella singola scheda, come ogni altra impostazione della scheda.

Per dare un tema a tutte le schede Annuals in una volta, imposta queste variabili sotto `styles` di un tema, oppure globalmente tramite `card-mod`/CSS personalizzato rivolto a `annuals-card`.

**Denominazione.** Ogni variabile ha la forma `--annuals-<scope>-<element>-<property>`:

| Parte | Valori |
| --- | --- |
| **scope** | `card` (la scheda nel suo insieme), `row` (tutto ciò che sta in una riga della Lista), `timeline` (gli elementi propri del layout Timeline), `status` (i quattro colori comuni a entrambi i layout) |
| **element** | il nome del campo, per esteso - `full-name-type-name`, `day-separator-label`, `vip-badge` |
| **property** | `color`, `background-color`, `size`, `weight`, `style`, `transform`, `decoration`, `spacing`, `width`, `image`, `opacity`, `repeat` |

## Riferimento

Dove una riga elenca insieme le proprietà di un carattere (`-size` / `-weight` / …), ognuna è una variabile a sé, ad es. `--annuals-row-name-size` e `--annuals-row-name-weight`.

La colonna **Da** si legge così: **3.0.0** - questo nome esatto funziona dalla 3.0.0; **3.0.0 · rinominata** - la variabile esisteva allora con un altro nome, vedi le tabelle in [Passare dalla 3.0.0](#passare-dalla-300); **3.1.0** - nuova, prima non c'era nulla da impostare. Una riga che mostra due versioni ha due metà arrivate in momenti diversi, e le righe dei badge sono quelle da leggere con attenzione.

### Scheda

| Variabile | Riguarda | Ripiega su | Da |
| --- | --- | --- | --- |
| `--annuals-card-title-color` | Colore del testo del titolo della scheda | ereditato | 3.0.0 |
| `--annuals-card-title-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` | Carattere del titolo della scheda | `1.2em` / normale | 3.0.0 · rinominata |
| `--annuals-card-no-events-color` | La [riga «nessun evento»](../card/) | `--secondary-text-color` | 3.1.0 |
| `--annuals-card-no-events-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` | Il carattere di quella riga | ereditato / normale | 3.1.0 |
| `--annuals-card-background-color` / `-image` / `-size` / `-repeat` / `-opacity` | Sfondo della scheda | trasparente / nessuna | 3.0.0 · rinominata |
| `--annuals-card-nav-label-color` | Il periodo sulla barra di [navigazione calendario](../card-navigation/#navigazione-calendario) | `--primary-text-color` | 3.3.0 |
| `--annuals-card-nav-label-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` | Il carattere di quel periodo | `12px` / `500` | 3.3.0 |
| `--annuals-card-nav-button-color` / `-background-color` | Le frecce della barra, i pulsanti di modalità e il pulsante calendario | `--secondary-text-color` / `--secondary-background-color` | 3.3.0 |
| `--annuals-card-nav-button-height` | Altezza, e larghezza minima, di ogni pulsante della barra | `26px` | 3.3.0 |
| `--annuals-card-nav-button-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` | La lettera sui pulsanti Giorno, Settimana, Mese e Anno | `11px` / `500` | 3.3.0 |
| `--annuals-card-nav-active-color` / `-background-color` | La modalità selezionata, e il pulsante calendario finché il suo selettore ha il focus | `--text-primary-color` / `--primary-color` | 3.3.0 |
| `--annuals-card-add-button-color` / `--annuals-card-edit-button-color` / `--annuals-card-delete-button-color` | Il **+** accanto al titolo e la matita e il cestino di una riga ([Aggiungere, modificare ed eliminare dalla scheda](../card-navigation/#aggiungere-modificare-ed-eliminare-dalla-scheda)) | `--secondary-text-color` | 3.3.0 |
| `--annuals-card-add-button-hover-color` / `--annuals-card-edit-button-hover-color` / `--annuals-card-delete-button-hover-color` | Gli stessi tre finché il puntatore o la tastiera è su di essi | `--primary-color`, `--error-color` per il cestino | 3.3.0 |
| `--annuals-card-add-button-size` / `--annuals-card-edit-button-size` / `--annuals-card-delete-button-size` | Larghezza e altezza di quei tre; il segno le segue | `28px` per il **+**, `26px` per i due di una riga (`22px` compatta o minimale, `18px` nell'elenco della timeline) | 3.3.0 |
| `--annuals-card-search-color` / `-background-color` / `-size` | Il [campo di ricerca](../card-navigation/#campo-di-ricerca) | `--primary-text-color` / `--secondary-background-color` / `12px` | 3.3.0 |

### Stato - comune a entrambi i layout

| Variabile | Riguarda | Ripiega su | Da |
| --- | --- | --- | --- |
| `--annuals-status-accent-color` | Eventi senza uno stato particolare | `--primary-text-color` | 3.0.0 · rinominata |
| `--annuals-status-today-color` | Eventi di oggi | `--error-color` | 3.0.0 · rinominata |
| `--annuals-status-soon-color` | Eventi entro la soglia «a breve» | `--warning-color` | 3.0.0 · rinominata |
| `--annuals-status-past-color` | Eventi passati | `--secondary-text-color` | 3.1.0 |

### Riga - il layout Lista

| Variabile | Riguarda | Ripiega su | Da |
| --- | --- | --- | --- |
| `--annuals-row-icon-color` | Un colore fisso per l'icona di ogni riga | il colore dello stato della riga | 3.1.0 |
| `--annuals-row-name-color` + carattere | [Colonna Nome](../card-list/#colonne-di-riga) | ereditato / normale | 3.0.0 · rinominata |
| `--annuals-row-last-name-color` + carattere | Colonna Cognome | ereditato / normale | 3.0.0 · rinominata |
| `--annuals-row-full-name-color` + carattere | Colonna Nome completo | ereditato / normale | 3.0.0 · rinominata |
| `--annuals-row-type-color` + carattere | Colonna Tipo | ereditato / normale | 3.0.0 · rinominata |
| `--annuals-row-info-name-color` / `--annuals-row-info-type-color` + caratteri | Le due righe dentro **Nome + tipo** | ereditato / normale | 3.1.0 |
| `--annuals-row-full-name-type-name-color` / `--annuals-row-full-name-type-type-color` + caratteri | Le due righe dentro **Nome completo + tipo** | ereditato / normale | 3.1.0 |
| `--annuals-row-badge-color` / `--annuals-row-badge-background-color` + carattere | Badge Occorrenza, testo e pillola | ereditato / `rgba(128, 128, 128, 0.25)` | 3.0.0 · rinominata |
| `--annuals-row-when-color` + carattere | Colonna Conto alla rovescia | ereditato / normale | 3.0.0 · rinominata |
| `--annuals-row-date-color` + carattere | [Colonna Data](../card-settings/#formato-data) | ereditato / normale | 3.0.0 · rinominata |
| `--annuals-row-custom-text-color` + carattere | [Colonna di testo libero](../card-list/#colonne-di-riga) | ereditato / normale | 3.0.0 · rinominata |
| `--annuals-row-date-block-weekday-color` / `-day-` / `-month-` + caratteri | Le tre righe del [Blocco data](../card-list/#colonne-di-riga) | colore del testo secondario / primario / secondario | 3.1.0 |
| `--annuals-row-accent-bar-color` / `-width` | La colonna [Barra di accento](../card-list/#colonne-di-riga) | il colore della riga / `3px` | 3.1.0 |
| `--annuals-row-calendar-color` + carattere | Ripiego comune per i campi propri di un [evento di un calendario esterno](../card-settings/#calendari-esterni) | `--secondary-text-color` | 3.0.0 · rinominata |
| `--annuals-row-calendar-time-color` / `-location-` / `-description-` + caratteri | Quei tre campi, ognuno per sé | `--annuals-row-calendar-color` | 3.1.0 |
| `--annuals-row-highlight-past-color` / `-today-` / `-soon-` | Tinta della riga per stato | `--secondary-text-color` / il colore dello stato corrispondente | 3.0.0 · rinominata |
| `--annuals-row-vip-badge-color` / `-background-color` | Badge VIP - la stella, e il disco dietro di essa | bianco / `--error-color` | 3.1.0 / 3.0.0 |
| `--annuals-row-important-badge-color` / `-background-color` | Badge Important - segno e disco | bianco / `--annuals-status-soon-color` | 3.1.0 / 3.0.0 |
| `--annuals-row-todo-badge-color` / `-background-color` | Puntina delle [attività](../card-settings/#attività) - segno e disco | `--error-color` / trasparente | 3.0.0 / 3.1.0 |
| `--annuals-row-day-separator-color` / `-width` / `-style` | La linea del [separatore dei giorni](../card-list/#separatori-di-giorni-settimane-e-mesi) | `--primary-text-color` / `1px` / punteggiata | 3.1.0 |
| `--annuals-row-week-separator-…` / `--annuals-row-month-separator-…` | Le stesse tre, per ogni scala | tratteggiata / continua | 3.1.0 |
| `--annuals-row-day-separator-label-color` / `-background-color` + carattere | L'[etichetta](../card-list/#separatori-di-giorni-settimane-e-mesi) di quella linea e la sua placca | `--primary-text-color` / lo sfondo della scheda / `0.75em` | 3.1.0 |
| `--annuals-row-week-separator-label-…` / `--annuals-row-month-separator-label-…` | Lo stesso, per ogni scala | come sopra | 3.1.0 |

Altre tre vengono scritte dalla scheda su ogni riga invece di essere lette da un tema, e sono elencate solo perché una regola `card-mod` possa leggerle: `--annuals-row-resolved-icon-color`, `--annuals-row-resolved-bar-color` e `--annuals-row-resolved-text-color` contengono ciò che quella riga ha effettivamente ottenuto dopo [l'intera catena](../card-design/#colori-delle-righe). Impostarle da un tema non ha effetto.

### Timeline

| Variabile | Riguarda | Ripiega su | Da |
| --- | --- | --- | --- |
| `--annuals-timeline-header-color` + carattere | Frase di intestazione | ereditato / normale | 3.0.0 |
| `--annuals-timeline-tooltip-color` + carattere | Il tooltip di un punto | `--secondary-text-color` / normale | 3.0.0 |
| `--annuals-timeline-list-color` + carattere | L'elenco Dettagli espandibile | ereditato / normale | 3.0.0 |
| `--annuals-timeline-button-color` + carattere | Pulsante Dettagli / Altro | `--secondary-text-color` / normale | 3.0.0 |
| `--annuals-timeline-line-color` / `-width` / `-style` | L'asse orizzontale | `--divider-color` / `4px` / continua | 3.0.0 |
| `--annuals-timeline-divider-color` / `-width` / `-style` | La linea verticale tra passato e futuro | `--divider-color` / `4px` / continua | 3.0.0 |
| `--annuals-timeline-vip-badge-color` / `--annuals-timeline-important-badge-color` / `--annuals-timeline-todo-badge-color` | Stella VIP / segno Important / puntina delle [attività](../card-settings/#attività), sui punti, nell'intestazione e nell'elenco Dettagli | `--error-color` / `--annuals-status-soon-color` / `--error-color` | 3.0.0 · rinominata |

## Passare dalla 3.0.0

Tutte le variabili sono passate a questo schema di denominazione, quindi in un tema scritto per la 3.0.0 vanno aggiornati i nomi di Annuals. Nella configurazione di una scheda non è cambiato nulla e nessuna scheda ha un aspetto diverso - solo i nomi a cui si rivolge un tema o una regola `card-mod`. A che punto sei:

| | |
| --- | --- |
| **83 nomi sono invariati** | ogni `--annuals-row-<field>-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing`, più `--annuals-card-title-color` e le quattro variabili di testo e linea della Timeline. Nulla da fare. |
| **40 nomi sono cambiati** | elencati più avanti. |
| **125 nomi sono nuovi** | contrassegnati con *3.1.0* nel [riferimento](#riferimento). |

> **Due di essi hanno cambiato significato, non solo grafia.** Nella 3.0.0, `--annuals-vip-badge-color` e `--annuals-important-badge-color` coloravano il **disco** dietro il badge, e il simbolo su di esso era sempre bianco. Nella 3.1.0 le due metà sono separate, e il nome senza `background` è il **simbolo**. Quindi questi due devono diventare `--annuals-row-vip-badge-background-color` e `--annuals-row-important-badge-background-color` - nota il **background** nel mezzo. Aggiungendo semplicemente lo scope `row` coloreresti l'altra metà senza accorgertene. Il badge delle attività non è interessato: il suo `-color` ha sempre indicato il simbolo, e lo indica ancora.

**Tutti i 40 cambi di nome**

**I colori di stato ricevono uno scope `status`**

| 3.0.0 | 3.1.0 |
| --- | --- |
| `--annuals-accent-color` | `--annuals-status-accent-color` |
| `--annuals-soon-color` | `--annuals-status-soon-color` |
| `--annuals-today-color` | `--annuals-status-today-color` |

**Il titolo e lo sfondo della scheda ricevono uno scope `card`**

| 3.0.0 | 3.1.0 |
| --- | --- |
| `--annuals-bg-color` | `--annuals-card-background-color` |
| `--annuals-bg-image` | `--annuals-card-background-image` |
| `--annuals-bg-opacity` | `--annuals-card-background-opacity` |
| `--annuals-bg-repeat` | `--annuals-card-background-repeat` |
| `--annuals-bg-size` | `--annuals-card-background-size` |
| `--annuals-title-decoration` | `--annuals-card-title-decoration` |
| `--annuals-title-size` | `--annuals-card-title-size` |
| `--annuals-title-spacing` | `--annuals-card-title-spacing` |
| `--annuals-title-style` | `--annuals-card-title-style` |
| `--annuals-title-transform` | `--annuals-card-title-transform` |
| `--annuals-title-weight` | `--annuals-card-title-weight` |

**I campi della riga ricevono lo scope `row` che le proprietà del loro carattere avevano già**

| 3.0.0 | 3.1.0 |
| --- | --- |
| `--annuals-badge-bg-color` | `--annuals-row-badge-background-color` |
| `--annuals-badge-color` | `--annuals-row-badge-color` |
| `--annuals-calendar-color` | `--annuals-row-calendar-color` |
| `--annuals-date-color` | `--annuals-row-date-color` |
| `--annuals-full-name-color` | `--annuals-row-full-name-color` |
| `--annuals-highlight-past-color` | `--annuals-row-highlight-past-color` |
| `--annuals-highlight-soon-color` | `--annuals-row-highlight-soon-color` |
| `--annuals-highlight-today-color` | `--annuals-row-highlight-today-color` |
| `--annuals-last-name-color` | `--annuals-row-last-name-color` |
| `--annuals-name-color` | `--annuals-row-name-color` |
| `--annuals-row-template` | `--annuals-row-grid-template` |
| `--annuals-row-text-decoration` | `--annuals-row-custom-text-decoration` |
| `--annuals-row-text-size` | `--annuals-row-custom-text-size` |
| `--annuals-row-text-spacing` | `--annuals-row-custom-text-spacing` |
| `--annuals-row-text-style` | `--annuals-row-custom-text-style` |
| `--annuals-row-text-transform` | `--annuals-row-custom-text-transform` |
| `--annuals-row-text-weight` | `--annuals-row-custom-text-weight` |
| `--annuals-text-color` | `--annuals-row-custom-text-color` |
| `--annuals-type-color` | `--annuals-row-type-color` |
| `--annuals-when-color` | `--annuals-row-when-color` |

**I badge della Timeline mettono il layout davanti, come ogni altra variabile della timeline**

| 3.0.0 | 3.1.0 |
| --- | --- |
| `--annuals-important-badge-timeline-color` | `--annuals-timeline-important-badge-color` |
| `--annuals-todo-badge-timeline-color` | `--annuals-timeline-todo-badge-color` |
| `--annuals-vip-badge-timeline-color` | `--annuals-timeline-vip-badge-color` |

**Le due metà di un badge prendono ora il nome da ciò che colorano**

| 3.0.0 | 3.1.0 |
| --- | --- |
| `--annuals-important-badge-color` | `--annuals-row-important-badge-background-color` |
| `--annuals-todo-badge-color` | `--annuals-row-todo-badge-color` |
| `--annuals-vip-badge-color` | `--annuals-row-vip-badge-background-color` |
