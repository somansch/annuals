---
title: "Entità"
description: "Il sensore di ogni evento, i calendari e tutti i loro attributi."
---

Ogni evento che aggiungi è una voce di configurazione a sé, intitolata `<Type>: <Name>` (ad es. «Compleanno: Anna»), così la pagina dell'integrazione raggruppa e cerca per tipo. L'unica **voce hub «Impostazioni di Annuals»**, creata durante la prima configurazione, possiede i calendari condivisi per tipo (e le eventuali future entità che riguardano tutti gli eventi). Non ha campi evento propri oltre agli strumenti elencati in [Impostazioni di Annuals](../settings/); non eliminarla a mano, a meno che tu non stia rimuovendo l'intera integrazione.

| Entità | Descrizione |
|---|---|
| `sensor.annuals_<type>_<name>` | Una per evento. Lo stato è il numero di giorni fino alla prossima occorrenza (negativo per un evento unico [mantenuto dopo la data](../one-time/#mantenere-un-evento-dopo-la-data)); il nome visualizzato è il nome dell'evento tradotto e preceduto dal tipo (ad es. «Compleanno Anna»). Il `<type>` nell'entity_id evita che due eventi con lo stesso nome (ad es. un compleanno e un anniversario di matrimonio) entrino in conflitto, e vale per ogni tipo, «Personalizzato» compreso. |
| `calendar.annuals_<type>` | Una per *tipo* di evento (undici in tutto, con Festività e Borsa), con il nome al plurale (ad es. «Compleanni»), che riunisce tutti gli eventi di quel tipo da tutte le tue voci - aprila dalla plancia Calendario integrata. |

Attributi del sensore di ogni evento:

| Attributo | Descrizione |
|---|---|
| `state` | Giorni fino alla prossima occorrenza. |
| `type` | Uno tra `birthday`, `anniversary`, `name_day`, `wedding_anniversary`, `memorial`, `pet_birthday`, `work_anniversary`, `custom`, `one_time`, `holiday`, `market` (vedi [Giorni di borsa](../stock-exchange/)). |
| `type_label` | Il tipo qui sopra, tradotto nella lingua del server impostata in Home Assistant (ad es. «Birthday»/«Geburtstag») - comodo per comporre frasi senza scrivere a mano le etichette dei singoli tipi. |
| `name` | Il semplice nome come inserito (ad es. «Anna»), senza il tipo che precede il nome visualizzato dell'entità - comodo per comporre frasi su una plancia. |
| `last_name` | Il campo **Cognome** come inserito, o una stringa vuota se non impostato. Sempre una stringa vuota per gli eventi `holiday`. |
| `full_name` | `name` + `last_name` (ad es. «Anna Miller»), o solo `name` se non è stato impostato un cognome. Sempre uguale a `name` per gli eventi `holiday`. |
| `next_date` | Data (formato ISO) della prossima occorrenza - per gli eventi `one_time` la loro data fissa, che non si ripete, comoda per costruire un conto alla rovescia. |
| `previous_date` | Solo eventi `holiday` e `market` - data (formato ISO) dell'ultima occorrenza prima di oggi, `null` prima della prima. È da qui che conta all'indietro la finestra **Giorni passati** della scheda, perché una festività mobile un anno fa non cadeva nel giorno di quest'anno. |
| `occurrence_number` | Quale occorrenza sarà la prossima data (ad es. `30` per un 30° compleanno) - `null` se non è stato inserito un anno. Sempre `null` per gli eventi `holiday` e `one_time`, perché nessuno dei due si ripete in un modo a cui si applichi un «numero di occorrenza». |
| `reminder_message` | Una frase di conto alla rovescia già pronta e tradotta per `state`, ad es. «tra 7 giorni», «Domani» o «Oggi» - nella stessa lingua di `type_label`. |
| `day`, `month`, `year` | La data dell'evento come inserita (`year` è `null` se sconosciuto - sempre impostato per gli eventi `one_time`, vedi [Aggiungere un evento](../events/)). Non si applica agli eventi `holiday` - vedi invece `next_date`, perché la data di una festività cambia di anno in anno. In un evento `custom` con una regola di ricorrenza, `day` è la data a cui tornerebbe e non quella in cui cade - dove cade davvero lo dice `next_date`. |
| `weekday`, `nth` | Solo eventi `custom` con una regola di ricorrenza (vedi [Date che sono una regola, non un giorno](../events/#date-che-sono-una-regola-non-un-giorno)) - `weekday` va da `0` per lunedì a `6` per domenica, `nth` va da `1` a `4` oppure è `-1` per l'ultimo del mese. Entrambi assenti in ogni evento senza regola, quindi la loro sola presenza significa «questa data è una regola». |
| `interval`, `interval_unit` | Solo eventi `custom` con un intervallo di ripetizione (vedi [Date che si ripetono ogni pochi mesi o anni](../events/#date-che-si-ripetono-ogni-pochi-mesi-o-anni)) - il numero e `months` o `years`. `occurrence_number` conta allora i passi dalla data salvata. |
| `person`, `entity_picture` | Solo eventi a cui è stata assegnata una **Persona** - l'id dell'entità `person.*`, e la foto di quella persona come immagine del sensore. |
| `time`, `end_time` | Solo eventi `one_time` con un orario - `HH:MM`, vedi [Un orario](../one-time/#un-orario). |
| `todo` | `true` se un'attività ancora aperta in una delle liste scelte in [Impostazioni Annual](../settings/#impostazioni-annual-traguardi-automatici) è attualmente abbinata a questo evento, `false` altrimenti (e sempre `false` finché non è scelta alcuna lista). |
| `vip` | `true` se il contrassegno **VIP Annual** è impostato su questo evento, `false` altrimenti. |
| `deceased` | `true` per un compleanno, onomastico, compleanno animale o anniversario di matrimonio contrassegnato come **Deceduto/a**, `false` per tutto il resto - vedi [Giorni di persone decedute](../special-days/#giorni-di-persone-decedute). Il suo `reminder_message` dice allora *Sarebbe stato oggi*. |
| `important` | `true` se il prossimo numero di occorrenza corrisponde a uno dei traguardi di quel tipo in [Impostazioni Annual](../settings/#impostazioni-annual-traguardi-automatici), `false` altrimenti (sempre `false` se non è stato inserito un anno, perché non c'è un numero di occorrenza da controllare - sempre `false` per gli eventi `one_time` per lo stesso motivo). |
| `category`, `country`, `subdivision`, `holiday_key` | Solo eventi `holiday` e `market` - la categoria della festività importata (vedi [Importare le festività](../holidays/)), il codice del paese (un codice di mercato come `XNYS` per un evento `market`), il codice della suddivisione (vuoto se non ne è stata scelta una) e la sua chiave di identità stabile (ad es. «New Year's Day»), usata per abbinarla alla controparte effettiva/osservata. `null`/assente per ogni altro tipo. |
| `observed` | Solo eventi `holiday` - `true` se questa entità segue la data in cui la festività è osservata nella pratica (spostata dal fine settimana) e non quella letterale, vedi [Importare le festività](../holidays/). `false`/assente per ogni altro tipo. |
| `end_date`, `days_until_end`, `duration_days`, `in_progress`, `reminder_message_end` | Solo eventi unici di più giorni (vedi [Eventi che durano più giorni](../one-time/#eventi-che-durano-più-giorni)) - l'ultimo giorno come data ISO, il conto alla rovescia fino a esso, quanti giorni copre l'evento, se è in corso in questo momento e la frase tradotta del conto alla rovescia per la fine. Tutti assenti negli eventi di un giorno e in ogni altro tipo. |
| `days_since` | Solo eventi unici [mantenuti dopo la data](../one-time/#mantenere-un-evento-dopo-la-data), e solo una volta finiti - i giorni trascorsi dall'ultimo giorno dell'evento. Assente in ogni altro caso. |
| `break_part` | Solo eventi `holiday` - quale parte di un periodo di più giorni è questa entità: `start`, `end` o `day` (vedi [Vacanze scolastiche](../holidays/#vacanze-scolastiche-e-altri-periodi-di-più-giorni)). `null` per le festività di un giorno e per ogni altro tipo, ed è ciò che permette a un filtro su di esso di non toccarli. |

Attributi di ogni calendario per tipo (gli attributi standard delle entità calendario di Home Assistant, che riflettono l'evento in corso o il prossimo di quel tipo):

| Attributo | Descrizione |
|---|---|
| `state` | `on` quando oggi cade in uno degli eventi di questo tipo (per tutto il giorno, o per le proprie ore nel caso di un evento unico con un [orario](../one-time/#un-orario)), `off` altrimenti. |
| `message` | Il riepilogo dell'evento mostrato nel calendario, ad es. «Anna - Compleanno (26)» (solo il nome per gli eventi personalizzati e unici, perché ripetere il tipo o un numero di occorrenza sempre `null` sarebbe superfluo). |
| `all_day` | `true`, tranne per un evento unico con un orario. |
| `start_time`, `end_time` | La data dell'evento, nel formato `YYYY-MM-DD HH:MM:SS` (inizio a mezzanotte, fine alla mezzanotte successiva - o i propri orari per un evento unico con un orario). |
| `location`, `description` | Sempre vuoti - attualmente non vengono compilati. |
