---
title: "Eigene Automationen"
description: "Beispiele, die Ereignisse nach ihren Attributen auswählen."
---

Jedes Ereignis ist ein einfacher Sensor mit einfachen Attributen – `vip`, `important`, `category`, `in_progress` und die übrigen (siehe [Angelegte Entitäten](../entities/)) –, deshalb können deine eigenen Automationen alles, was die Karte oder der Blueprint können. Die Beispiele unten nennen nie eine einzelne Ereignis-Entität: Sie wählen aus `sensor.annuals_*` nach Attribut aus und funktionieren deshalb unverändert weiter, egal wie viele Ereignisse du später hinzufügst oder entfernst. Ersetze `notify.notify` durch dein eigenes Benachrichtigungsziel (z. B. `notify.mobile_app_your_phone`).

**Benachrichtige mich, wenn heute der Tag eines VIP ist:**

```yaml
automation:
  - alias: "Annuals - VIP-Ereignis heute"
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

**Erinnere mich 7 Tage vor einem wichtigen Meilenstein:**

```yaml
automation:
  - alias: "Annuals - wichtiger Meilenstein in 7 Tagen"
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

Passe die `"7"` im zweiten Beispiel an, je nachdem, wie weit im Voraus du erinnert werden willst, und füge einen zweiten `repeat`-Block hinzu (oder dupliziere die Automation), wenn du mehr als eine Vorlaufzeit willst.

**Die Rollläden an freien Tagen später öffnen** – Wochenende, gesetzlicher Feiertag oder Schulferien:

> **Wichtig:** Dafür müssen die Schulferien mit Haken bei **jeden Ferientag** importiert sein (siehe [Schulferien](../holidays/#schulferien-und-andere-mehrtägige-ferien)). Ferien, die nur mit erstem und letztem Tag importiert sind, sind zwei Ereignisse an zwei Tagen; sie können dir sagen, dass heute Ferien *beginnen*, aber nicht, dass du mittendrin bist. Ist jeder Tag importiert, wird aus „Ist heute frei?“ einfach „Ist heute irgendein Feiertags-Ereignis fällig?“.

```yaml
automation:
  - alias: "Annuals - Rollläden an freien Tagen später öffnen"
    triggers:
      - trigger: time
        at: "07:00:00"
        id: early
      - trigger: time
        at: "09:00:00"
        id: late
    variables:
      # Samstag/Sonntag, oder ein gesetzlicher Feiertag oder Ferientag heute.
      day_off: >
        {{ now().weekday() >= 5
           or states.sensor
              | selectattr('entity_id', 'match', '^sensor\.annuals_')
              | selectattr('attributes.category', 'defined')
              | selectattr('attributes.category', 'in', ['public', 'school'])
              | selectattr('state', 'equalto', '0')
              | list | count > 0 }}
    conditions:
      # Genau einer der beiden Auslöser kommt hier durch: der späte an einem
      # freien Tag, sonst der frühe.
      - condition: template
        value_template: "{{ (trigger.id == 'late') == (day_off | bool) }}"
    actions:
      - action: cover.open_cover
        target:
          entity_id: cover.bedroom
```

**Lichter zufällig ein- und ausschalten, während du weg bist** – über die ganze Dauer eines mehrtägigen Ereignisses, ohne die Automation anzufassen, wenn sich die Daten ändern:

```yaml
automation:
  - alias: "Annuals - Anwesenheitssimulation bei Abwesenheit"
    # Höchstens ein Lampendurchlauf zugleich; ein Auslöser mittendrin wird
    # verworfen, statt in die Warteschlange zu kommen.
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
      # Wahr, solange ein mehrtägiges einmaliges Ereignis läuft - "in_progress"
      # gibt es nur bei diesen, nichts anderes kann also passen (siehe
      # Mehrtägige Ereignisse).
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

Die letzte davon löst bei *jedem* mehrtägigen Ereignis aus, das gerade läuft, und das ist meist auch gewünscht – eine auswärtige Konferenz simuliert Anwesenheit genauso gut wie ein Urlaub. Um sie stattdessen an eine bestimmte Reise zu binden, ersetze die Template-Bedingung durch `{{ is_state_attr('sensor.annuals_one_time_vacation', 'in_progress', true) }}`.
