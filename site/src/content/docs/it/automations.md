---
title: "Le tue automazioni"
description: "Esempi che scelgono gli eventi in base ai loro attributi."
---

Ogni evento è un semplice sensore con semplici attributi - `vip`, `important`, `category`, `in_progress` e gli altri (vedi [Entità create](../entities/)) - quindi tutto ciò che sanno fare la scheda o il blueprint possono farlo anche le tue automazioni. Gli esempi qui sotto non nominano mai una singola entità evento: scelgono tra `sensor.annuals_*` in base agli attributi, quindi continuano a funzionare così come sono, non importa quanti eventi aggiungi o rimuovi in seguito. Sostituisci `notify.notify` con la tua destinazione di notifica (ad es. `notify.mobile_app_your_phone`).

**Avvisami quando oggi è il giorno di un VIP:**

```yaml
automation:
  - alias: "Annuals - evento VIP oggi"
    triggers:
      - trigger: time
        at: "08:00:00"
    actions:
      - repeat:
          for_each: >
            {{ states.sensor
               | selectattr('entity_id', 'match', '^sensor\.annuals_')
               | selectattr('attributes.vip', 'equalto', true)
               | selectattr('state', 'equalto', '0')
               | map(attribute='entity_id')
               | list }}
          sequence:
            - action: notify.notify
              data:
                message: >
                  {{ state_attr(repeat.item, 'name') }} has their event today!
```

**Avvisami 7 giorni prima di un traguardo importante:**

```yaml
automation:
  - alias: "Annuals - traguardo importante tra 7 giorni"
    triggers:
      - trigger: time
        at: "08:00:00"
    actions:
      - repeat:
          for_each: >
            {{ states.sensor
               | selectattr('entity_id', 'match', '^sensor\.annuals_')
               | selectattr('attributes.important', 'equalto', true)
               | selectattr('state', 'equalto', '7')
               | map(attribute='entity_id')
               | list }}
          sequence:
            - action: notify.notify
              data:
                message: >
                  {{ state_attr(repeat.item, 'name') }}'s {{ state_attr(repeat.item, 'occurrence_number') }}. event is in 7 days!
```

Cambia il `"7"` del secondo esempio secondo l'anticipo con cui vuoi essere avvisato, e aggiungi un secondo blocco `repeat` (o duplica l'automazione) se vuoi più di un anticipo.

**Alzare le tapparelle più tardi in un giorno libero** - fine settimana, festività o vacanze scolastiche:

> **Importante:** Questo esempio richiede le vacanze scolastiche importate con **ogni giorno** selezionato (vedi [Vacanze scolastiche](../holidays/#vacanze-scolastiche-e-altri-periodi-di-più-giorni)). Un periodo importato solo con il primo e l'ultimo giorno è fatto di due eventi in due giorni, che possono dirti che le vacanze *iniziano* oggi ma non che ci sei nel mezzo. Con ogni giorno importato, «oggi è festa» diventa semplicemente «c'è un evento di festività che cade oggi».

```yaml
automation:
  - alias: "Annuals - tapparelle più tardi nei giorni liberi"
    triggers:
      - trigger: time
        at: "07:00:00"
        id: early
      - trigger: time
        at: "09:00:00"
        id: late
    variables:
      # Sabato/domenica, o una festività o vacanza scolastica che cade oggi.
      day_off: >
        {{ now().weekday() >= 5
           or states.sensor
              | selectattr('entity_id', 'match', '^sensor\.annuals_')
              | selectattr('attributes.category', 'defined')
              | selectattr('attributes.category', 'in', ['public', 'school'])
              | selectattr('state', 'equalto', '0')
              | list | count > 0 }}
    conditions:
      # Solo uno dei due attivatori supera questo punto: quello tardivo in un
      # giorno libero, altrimenti quello mattutino.
      - condition: template
        value_template: "{{ (trigger.id == 'late') == (day_off | bool) }}"
    actions:
      - action: cover.open_cover
        target:
          entity_id: cover.bedroom
```

**Accendere e spegnere le luci a caso mentre sei via** - per tutta la durata di un evento di più giorni, senza toccare l'automazione quando cambiano le date:

```yaml
automation:
  - alias: "Annuals - simulazione di presenza in assenza"
    # Esegue al massimo un ciclo di luci alla volta; un attivatore che arriva
    # durante un ciclo viene scartato invece che messo in coda.
    mode: single
    max_exceeded: silent
    triggers:
      - trigger: time_pattern
        minutes: "/20"
    conditions:
      - condition: sun
        after: sunset
        after_offset: "-00:30:00"
      - condition: time
        before: "23:30:00"
      # Vero mentre è in corso un evento unico di più giorni - "in_progress"
      # esiste solo in quelli, quindi nient'altro può corrispondere (vedi
      # Eventi che durano più giorni).
      - condition: template
        value_template: >
          {{ states.sensor
             | selectattr('entity_id', 'match', '^sensor\.annuals_')
             | selectattr('attributes.in_progress', 'defined')
             | selectattr('attributes.in_progress', 'equalto', true)
             | list | count > 0 }}
    variables:
      lamp: "{{ ['light.living_room', 'light.kitchen', 'light.bedroom'] | random }}"
    actions:
      - delay:
          minutes: "{{ range(0, 15) | random }}"
      - action: light.turn_on
        target:
          entity_id: "{{ lamp }}"
      - delay:
          minutes: "{{ range(10, 40) | random }}"
      - action: light.turn_off
        target:
          entity_id: "{{ lamp }}"
```

Quest'ultima scatta per *qualsiasi* evento di più giorni attualmente in corso, che di solito è ciò che vuoi - una conferenza fuori casa simula la presenza altrettanto bene di una vacanza. Per legarla invece a un viaggio specifico, sostituisci la condizione template con `{{ is_state_attr('sensor.annuals_one_time_vacation', 'in_progress', true) }}`.
