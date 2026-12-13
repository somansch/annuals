---
title: "Tus propias automatizaciones"
description: "Ejemplos que seleccionan eventos por sus atributos."
---

Cada evento es un sensor normal con atributos normales - `vip`, `important`, `category`, `in_progress` y los demás (consulta [Entidades creadas](../entities/)) -, así que todo lo que pueden hacer la tarjeta o el plano también lo pueden hacer tus propias automatizaciones. Los ejemplos siguientes nunca nombran una entidad de evento concreta: seleccionan entre `sensor.annuals_*` por atributo, de modo que siguen funcionando tal cual por muchos eventos que añadas o quites después. Sustituye `notify.notify` por tu propio destino de notificaciones (p. ej. `notify.mobile_app_your_phone`).

**Avísame cuando hoy sea el día de un VIP:**

```yaml
automation:
  - alias: "Annuals - evento VIP hoy"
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

**Recuérdame 7 días antes un hito importante:**

```yaml
automation:
  - alias: "Annuals - hito importante en 7 días"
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

Ajusta el `"7"` del segundo ejemplo a la antelación con la que quieras el recordatorio, y añade un segundo bloque `repeat` (o duplica la automatización) si quieres más de una antelación.

**Abrir las persianas más tarde en un día libre** - fin de semana, festivo o vacaciones escolares:

> **Importante:** Este ejemplo necesita las vacaciones escolares importadas con **cada día** marcado (consulta [Vacaciones escolares](../holidays/#vacaciones-escolares-y-otros-períodos-de-varios-días)). Unas vacaciones importadas solo con su primer y su último día son dos eventos en dos días, que pueden decirte que las vacaciones *empiezan* hoy, pero no que estás en medio de ellas. Con cada día importado, «¿hoy es festivo?» es simplemente «¿toca hoy algún evento festivo?».

```yaml
automation:
  - alias: "Annuals - persianas más tarde en días libres"
    triggers:
      - trigger: time
        at: "07:00:00"
        id: early
      - trigger: time
        at: "09:00:00"
        id: late
    variables:
      # Sábado/domingo, o cualquier festivo oficial o día de vacaciones escolares que caiga hoy.
      day_off: >
        {{ now().weekday() >= 5
           or states.sensor
              | selectattr('entity_id', 'match', '^sensor\.annuals_')
              | selectattr('attributes.category', 'defined')
              | selectattr('attributes.category', 'in', ['public', 'school'])
              | selectattr('state', 'equalto', '0')
              | list | count > 0 }}
    conditions:
      # Solo uno de los dos desencadenantes pasa de aquí: el tardío en un día
      # libre, el temprano en los demás casos.
      - condition: template
        value_template: "{{ (trigger.id == 'late') == (day_off | bool) }}"
    actions:
      - action: cover.open_cover
        target:
          entity_id: cover.bedroom
```

**Encender y apagar luces al azar mientras estás fuera** - durante todo un evento de varios días, sin tocar la automatización cuando cambian las fechas:

```yaml
automation:
  - alias: "Annuals - simulación de presencia durante la ausencia"
    # Ejecuta como máximo un ciclo de lámpara a la vez; un desencadenante que
    # llega a mitad de ciclo se descarta en lugar de ponerse en cola.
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
      # Verdadero mientras haya en curso un evento puntual de varios días;
      # "in_progress" solo existe en esos, así que nada más puede coincidir
      # (consulta Eventos que abarcan varios días).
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

El último se activa con *cualquier* evento de varios días que esté en curso, que suele ser lo que quieres: un congreso fuera de casa simula presencia igual de bien que unas vacaciones. Para vincularlo a un viaje concreto, sustituye la condición de plantilla por `{{ is_state_attr('sensor.annuals_one_time_vacation', 'in_progress', true) }}`.
