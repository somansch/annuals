---
title: "Собственные автоматизации"
description: "Примеры, которые выбирают события по их атрибутам."
---

Каждое событие - обычный сенсор с обычными атрибутами: `vip`, `important`, `category`, `in_progress` и остальными (см. [Созданные объекты](../entities/)), - поэтому всё, что умеют карточка и проект напоминаний, могут и ваши собственные автоматизации. Примеры ниже не называют ни одного конкретного объекта события: они выбирают из `sensor.annuals_*` по атрибутам, поэтому продолжают работать как есть, сколько бы событий вы потом ни добавили или удалили. Замените `notify.notify` своим получателем уведомлений (например, `notify.mobile_app_your_phone`).

**Сообщить, когда сегодня день кого-то из VIP:**

```yaml
automation:
  - alias: "Annuals - VIP-событие сегодня"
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

**Напомнить за 7 дней до важной вехи:**

```yaml
automation:
  - alias: "Annuals - важная веха через 7 дней"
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

Измените `"7"` во втором примере на то, за сколько дней вам нужно напоминание, и добавьте второй блок `repeat` (или скопируйте автоматизацию), если нужно несколько сроков.

**Открывать жалюзи позже в нерабочий день** - в выходные, государственный праздник или школьные каникулы:

> **Важно:** для этого примера школьные каникулы нужно импортировать с отмеченным **каждым днём** (см. [Школьные каникулы](../holidays/#школьные-каникулы-и-другие-многодневные-перерывы)). Каникулы, импортированные только первым и последним днём, - это два события в два дня: они могут сказать, что каникулы сегодня *начинаются*, но не что вы в самой их середине. Если импортирован каждый день, вопрос «сегодня праздник?» - это просто «приходится ли какой-нибудь праздник на сегодня?».

```yaml
automation:
  - alias: "Annuals - жалюзи позже в нерабочие дни"
    triggers:
      - trigger: time
        at: "07:00:00"
        id: early
      - trigger: time
        at: "09:00:00"
        id: late
    variables:
      # Суббота/воскресенье либо любой государственный праздник или каникулы сегодня.
      day_off: >
        {{ now().weekday() >= 5
           or states.sensor
              | selectattr('entity_id', 'match', '^sensor\.annuals_')
              | selectattr('attributes.category', 'defined')
              | selectattr('attributes.category', 'in', ['public', 'school'])
              | selectattr('state', 'equalto', '0')
              | list | count > 0 }}
    conditions:
      # Это условие проходит ровно один из двух триггеров: поздний
      # в нерабочий день, ранний в остальные.
      - condition: template
        value_template: "{{ (trigger.id == 'late') == (day_off | bool) }}"
    actions:
      - action: cover.open_cover
        target:
          entity_id: cover.bedroom
```

**Случайно включать и выключать свет, пока вас нет** - всё время, пока идёт многодневное событие, не трогая автоматизацию при изменении дат:

```yaml
automation:
  - alias: "Annuals - имитация присутствия во время отъезда"
    # Не больше одного цикла лампы одновременно; триггер посреди цикла
    # отбрасывается, а не ставится в очередь.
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
      # Истинно, пока идёт любое многодневное разовое событие: "in_progress"
      # есть только у них, поэтому ничто другое не совпадёт (см. раздел
      # «События на несколько дней»).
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

Последняя срабатывает для *любого* многодневного события, которое сейчас идёт, и обычно это то, что нужно: конференция вдали от дома имитирует присутствие ничуть не хуже отпуска. Чтобы привязать её к одной конкретной поездке, замените условие-шаблон на `{{ is_state_attr('sensor.annuals_one_time_vacation', 'in_progress', true) }}`.
