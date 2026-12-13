---
title: "Your own automations"
description: "Examples that select events by their attributes."
---

Every event is a plain sensor with plain attributes - `vip`, `important`, `category`, `in_progress` and the rest (see [Created entities](../entities/)) - so anything the card or the blueprint can do, your own automations can do too. The examples below never name a single event entity: they select over `sensor.annuals_*` by attribute, so they keep working as-is no matter how many events you add or remove later. Replace `notify.notify` with your own notify target (e.g. `notify.mobile_app_your_phone`).

**Notify me when a VIP has their day today:**

```yaml
automation:
  - alias: "Annuals - VIP event today"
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

**Remind me 7 days before an important milestone:**

```yaml
automation:
  - alias: "Annuals - important milestone in 7 days"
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

Adjust the `"7"` in the second example to match however far ahead you want the reminder, and add a second `repeat` block (or duplicate the automation) if you want more than one lead time.

**Open the shutters later on a day off** - weekend, public holiday, or school holidays:

> **Important:** This one needs the school holidays imported with **every day** ticked (see [School holidays](../holidays/#school-holidays-and-other-multi-day-breaks)). A break imported only as its first and last day is two events on two days, which can tell you a break *begins* today but not that you are in the middle of one. With every day imported, "is today a holiday" is simply "is any holiday event due today".

```yaml
automation:
  - alias: "Annuals - shutters up later on days off"
    triggers:
      - trigger: time
        at: "07:00:00"
        id: early
      - trigger: time
        at: "09:00:00"
        id: late
    variables:
      # Saturday/Sunday, or any public or school holiday falling today.
      day_off: >
        {{ now().weekday() >= 5
           or states.sensor
              | selectattr('entity_id', 'match', '^sensor\.annuals_')
              | selectattr('attributes.category', 'defined')
              | selectattr('attributes.category', 'in', ['public', 'school'])
              | selectattr('state', 'equalto', '0')
              | list | count > 0 }}
    conditions:
      # Exactly one of the two triggers survives this: the late one on a day
      # off, the early one otherwise.
      - condition: template
        value_template: "{{ (trigger.id == 'late') == (day_off | bool) }}"
    actions:
      - action: cover.open_cover
        target:
          entity_id: cover.bedroom
```

**Switch lights on and off at random while you're away** - for the whole length of a multi-day event, without touching the automation when the dates change:

```yaml
automation:
  - alias: "Annuals - presence simulation while away"
    # Runs at most one lamp cycle at a time; a trigger landing mid-cycle is
    # dropped rather than queued.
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
      # True while any multi-day one-time event is running - "in_progress"
      # only exists on those, so nothing else can match (see Events that
      # span several days).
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

The last one fires for *any* multi-day event that's currently running, which is usually what you want - a conference away from home simulates presence just as well as a holiday. To tie it to one specific trip instead, replace the template condition with `{{ is_state_attr('sensor.annuals_one_time_vacation', 'in_progress', true) }}`.
