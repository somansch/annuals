---
title: "Je eigen automatiseringen"
description: "Voorbeelden die evenementen op hun attributen selecteren."
---

Elk evenement is een gewone sensor met gewone attributen - `vip`, `important`, `category`, `in_progress` en de rest (zie [Aangemaakte entiteiten](../entities/)) - dus alles wat de kaart of de blueprint kan, kunnen je eigen automatiseringen ook. De voorbeelden hieronder noemen nergens een afzonderlijke evenemententiteit: ze selecteren uit `sensor.annuals_*` op attribuut, dus ze blijven werken zoals ze zijn, hoeveel evenementen je later ook toevoegt of verwijdert. Vervang `notify.notify` door je eigen meldingsdoel (bijv. `notify.mobile_app_your_phone`).

**Geef een melding als een VIP vandaag zijn dag heeft:**

```yaml
automation:
  - alias: "Annuals - VIP-evenement vandaag"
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

**Herinner me 7 dagen voor een belangrijke mijlpaal:**

```yaml
automation:
  - alias: "Annuals - belangrijke mijlpaal over 7 dagen"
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

Pas de `"7"` in het tweede voorbeeld aan naar hoe ver van tevoren je de herinnering wilt, en voeg een tweede `repeat`-blok toe (of dupliceer de automatisering) als je meer dan één moment vooraf wilt.

**Open de rolluiken later op een vrije dag** - weekend, feestdag of schoolvakantie:

> **Belangrijk:** hiervoor moeten de schoolvakanties zijn geïmporteerd met **elke dag** aangevinkt (zie [Schoolvakanties](../holidays/#schoolvakanties-en-andere-meerdaagse-vakanties)). Een vakantie die alleen als eerste en laatste dag is geïmporteerd, bestaat uit twee evenementen op twee dagen; die kunnen je vertellen dat er vandaag een vakantie *begint*, maar niet dat je er middenin zit. Is elke dag geïmporteerd, dan is "is het vandaag vakantie" gewoon "valt er vandaag een feestdag-evenement".

```yaml
automation:
  - alias: "Annuals - rolluiken later open op vrije dagen"
    triggers:
      - trigger: time
        at: "07:00:00"
        id: early
      - trigger: time
        at: "09:00:00"
        id: late
    variables:
      # Zaterdag/zondag, of een feestdag of schoolvakantie die vandaag valt.
      day_off: >
        {{ now().weekday() >= 5
           or states.sensor
              | selectattr('entity_id', 'match', '^sensor\.annuals_')
              | selectattr('attributes.category', 'defined')
              | selectattr('attributes.category', 'in', ['public', 'school'])
              | selectattr('state', 'equalto', '0')
              | list | count > 0 }}
    conditions:
      # Precies een van de twee triggers komt hier doorheen: de late op een
      # vrije dag, anders de vroege.
      - condition: template
        value_template: "{{ (trigger.id == 'late') == (day_off | bool) }}"
    actions:
      - action: cover.open_cover
        target:
          entity_id: cover.bedroom
```

**Schakel lampen willekeurig aan en uit terwijl je weg bent** - zolang een meerdaags evenement duurt, zonder de automatisering aan te passen als de datums veranderen:

```yaml
automation:
  - alias: "Annuals - aanwezigheidssimulatie bij afwezigheid"
    # Voert hooguit één lampcyclus tegelijk uit; een trigger midden in een
    # cyclus vervalt in plaats van in de wachtrij te komen.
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
      # Waar zolang er een meerdaags eenmalig evenement loopt - "in_progress"
      # bestaat alleen daarbij, dus niets anders kan passen (zie Evenementen
      # van meerdere dagen).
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

Het laatste voorbeeld werkt bij *elk* meerdaags evenement dat op dit moment loopt, wat meestal is wat je wilt - bij een congres buiten de deur wordt net zo goed aanwezigheid gesimuleerd als bij een vakantie. Wil je het aan één bepaalde reis koppelen, vervang dan de templatevoorwaarde door `{{ is_state_attr('sensor.annuals_one_time_vacation', 'in_progress', true) }}`.
