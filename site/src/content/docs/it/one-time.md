---
title: "Eventi unici"
description: "Un conto alla rovescia verso una data singola: su più giorni, con un orario e sulle schede di Home Assistant."
---

Un evento unico è una data singola che non torna: un viaggio prenotato, un appuntamento, una consegna. Ha bisogno di un anno, non ha un numero di occorrenza e viene eliminato alla mezzanotte successiva alla sua fine - a meno che tu non lo [mantenga](#mantenere-un-evento-dopo-la-data).

## Eventi che durano più giorni

Un evento unico può avere una **Data di fine** - è questo che trasforma una data singola in un viaggio di vacanza, una conferenza o un ricovero in ospedale. Lasciala vuota e non cambia nulla; compilala e l'evento va dalla sua data di inizio fino a quel giorno compreso. La schermata in [Vacanze scolastiche e altri periodi di più giorni](../holidays/#vacanze-scolastiche-e-altri-periodi-di-più-giorni) ne mostra uno: un viaggio elencato con il suo inizio e la sua fine, accanto a un semplice evento unico di un giorno che non ha alcun suffisso.

Cosa cambia quando ne ha una:

- Il conto alla rovescia va comunque verso l'**inizio**, e poi **resta a 0** per tutta la durata dell'evento invece di diventare negativo. `in_progress` distingue i due casi.
- Si aggiungono altri attributi: `end_date`, `days_until_end`, `duration_days`, `in_progress` e `reminder_message_end` (la frase tradotta del conto alla rovescia per la *fine*, ad es. «tra 3 giorni»). Mancano negli eventi di un giorno, quindi chi li legge può usarne la presenza come «questo dura più giorni».
- L'evento viene **rimosso dopo il suo ultimo giorno**, non dopo il primo - una vacanza di due settimane resta sulla plancia per tutte e due le settimane.
- Sull'**entità calendario** è un unico evento per l'intera giornata che copre tutto il periodo, invece di un solo giorno all'inizio.
- La **[scheda per la plancia](../card/)** può elencarlo con il suo primo giorno, l'ultimo, entrambi, o una riga al giorno - Eventi → *Eventi di più giorni*. La stessa impostazione governa una voce di più giorni proveniente da un [calendario incorporato](../card-settings/#calendari-esterni), quindi l'opzione è mostrata ogni volta che una delle due fonti può produrne una. Ogni riga dice quale parte è - `Vacation (start)`, `(end)`, `(day 3)`, nella lingua in cui si legge la scheda - così non può essere scambiata per una normale riga di un giorno. Ogni riga conta dal giorno a cui si riferisce, quindi ognuna è soggetta alle impostazioni della scheda sugli eventi passati: il quinto giorno di due settimane l'elenco giornaliero inizia dal quinto giorno, e la riga del *primo giorno* è sparita, a meno che la scheda non mostri gli eventi passati. Una scheda impostata su *Solo il primo giorno* smette quindi di elencare un viaggio una volta iniziato - *Primo e ultimo giorno* lo mantiene con la riga della fine, *Ogni giorno* con il giorno in corso.
- Il **[blueprint dei promemoria](../blueprint/)** può contare fino all'inizio, fino alla fine o entrambi, ciascuno con le stesse soglie di «giorni prima» - Eventi di più giorni (Multi-day events) → *Di cosa avvisare (Remind about)*. Con il monitoraggio delle attività attivo, partenza e ritorno diventano due attività separate invece di una sola che l'uno o l'altro può completare.

Anche la colonna **end_date** è presente nel [CSV degli eventi](../export/), come data ISO `YYYY-MM-DD`. Un CSV scritto prima che esistesse si importa senza modifiche.

## Un orario

A un evento unico si può dare un'**Ora** - il concerto alle 20:00, il volo alle 06:15 - e, se vuoi, un'**Ora di fine**. Il conto alla rovescia non cambia: il sensore conta comunque i giorni, e `in 5 days` resta `in 5 days`. Cambia dove l'evento ha un orario da mostrare:

- L'**entità calendario** lo elenca come voce con orario invece che per l'intera giornata, dall'ora di inizio all'ora di fine - oppure lunga un'ora, se non è indicata una fine, che è ciò che ogni app di calendario presuppone per un appuntamento. Per un [evento di più giorni](#eventi-che-durano-più-giorni) l'ora è nel primo giorno e l'ora di fine nell'ultimo; senza un'ora di fine dura fino al termine di quell'ultimo giorno.
- La **[scheda per la plancia](../card/)** lo mostra come mostra l'orario di un [calendario incorporato](../card-settings/#calendari-esterni): *20:00–22:30* nella cella Tipo quando **Ora** è attivo in [Colonne di riga](../card-list/#colonne-di-riga), e nel segnaposto `{time}`. Gli eventi con orario sono ordinati per ora all'interno del giorno, dopo quelli per l'intera giornata.
- Il sensore porta `time` e `end_time` come attributi, e il [CSV](../import-csv/) due colonne con lo stesso nome.

Un'ora di fine richiede un'ora di inizio, e in un evento di un giorno deve essere successiva; in uno di più giorni sta nell'ultimo giorno, quindi va bene qualsiasi ora di quel giorno.

## Mantenere un evento dopo la data

Attiva **Mantieni dopo la data** e l'evento non viene eliminato quando è finito. Da quel momento conta nell'altro senso: i giorni trascorsi. È ciò che serve a una scheda «giorni da» - il giorno in cui hai traslocato, il giorno in cui hai smesso di fumare.

![I due campi nel modulo di un evento unico: l'interruttore Mantieni dopo la data e Giorni di mantenimento](../../../assets/docs/one-time-keep-event.png)

- **Giorni di mantenimento** dice per quanto resta: l'evento viene eliminato dopo quel numero di giorni dalla sua fine. Lasciato vuoto, resta finché non lo elimini tu. Il numero è usato solo mentre l'interruttore è attivo.
- Il sensore continua a contare oltre lo zero: `-1` il giorno dopo, `-2` quello dopo ancora. Lo stesso numero senza il meno è l'attributo `days_since`, che c'è solo una volta finito l'evento. `reminder_message` dice «Ieri» e «12 giorni fa».
- Un [evento di più giorni](#eventi-che-durano-più-giorni) conta dal suo **ultimo** giorno, e anche i giorni di mantenimento si contano da lì.
- La **[scheda per la plancia](../card/)** lo elenca come evento passato - *12 giorni fa* - per tutto il tempo in cui è mantenuto, qualunque cosa dica l'impostazione *Giorni passati* della scheda. Un evento di più giorni è allora una sola riga, nel suo ultimo giorno.
- L'**entità calendario** lo tiene nella sua data, come ogni voce passata.
- Il **[blueprint dei promemoria](../blueprint/)** non lo ricorda: i suoi «giorni prima» non corrispondono mai a un conteggio negativo.
- Il [CSV](../import-csv/) porta entrambi come colonne `keep_after` e `keep_days`.

![La scheda che elenca quattro eventi unici mantenuti come righe passate, da ieri a 3 anni fa, sopra gli eventi ancora da venire](../../../assets/docs/one-time-keep-event-card.png)

L'evento può trovarsi nel passato già quando lo crei. Una scheda Markdown che conta in avanti a partire da esso:

```yaml
type: markdown
content: >
  {% set event = 'sensor.annuals_one_time_moved_in' %}

  ## {{ state_attr(event, 'full_name') }}

  {% set days = state_attr(event, 'days_since') %}
  {% if days is none %}
  Not yet - {{ states(event) }} days to go
  {% else %}
  **{{ days }} days** since {{ state_attr(event, 'next_date') }}
  {% endif %}
```

## Sulle schede di Home Assistant

![Un distintivo, una scheda Mosaico e una scheda Markdown che mostrano tutti lo stesso conto alla rovescia di un evento unico](../../../assets/docs/one-time-examples.png)

Il sensore di un evento unico (`state` = giorni rimanenti, più gli attributi `full_name` e `next_date`) funziona con le schede integrate di Home Assistant - non serve una scheda personalizzata. Tre modi per mostrarlo, dal più piccolo al più flessibile:

- **Distintivo** (in cima a una vista o in una scheda Intestazione) - **Impostazioni** (icona a matita) → **Aggiungi distintivo** → scegli il sensore dell'evento. Mostra la sua icona, il nome e «X giorni» in una piccola pillola.
- **Scheda Mosaico** - aggiungi una scheda, scegli il sensore; la scheda Mosaico suggerita mostra la stessa cosa come piccola scheda a sé.
- **Scheda Markdown** - per una frase completa che si adatta man mano che il conto alla rovescia arriva a zero (ad es. «Ancora 3 giorni» → «Inizia domani!» → «È il gran giorno! 🎉»):

```yaml
type: markdown
content: >
  ## 🌴 {{ state_attr('sensor.annuals_one_time_vacation', 'full_name') }}

  {% set days = states('sensor.annuals_one_time_vacation') | int(0) %}
  {% if days == 0 %}
  **Today's the day!** 🎉
  {% elif days == 1 %}
  Starts **tomorrow**!
  {% else %}
  Still **{{ days }} days** to go
  {% endif %}

  📅 {{ state_attr('sensor.annuals_one_time_vacation', 'next_date') }}
```

Sostituisci `sensor.annuals_one_time_vacation` con l'id entità del tuo evento unico per riutilizzare ognuno di questi così com'è.
