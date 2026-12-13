---
title: "Vos propres automatisations"
description: "Des exemples qui sélectionnent les événements par leurs attributs."
---

Chaque événement est un simple capteur avec de simples attributs - `vip`, `important`, `category`, `in_progress` et les autres (voir [Entités créées](../entities/)) - tout ce que la carte ou le blueprint peut faire, vos propres automatisations le peuvent donc aussi. Les exemples ci-dessous ne nomment jamais une entité d'événement précise : ils sélectionnent parmi `sensor.annuals_*` par attribut, et continuent donc de fonctionner tels quels, quel que soit le nombre d'événements que vous ajoutez ou supprimez ensuite. Remplacez `notify.notify` par votre propre cible de notification (par ex. `notify.mobile_app_your_phone`).

**Me prévenir quand c'est le jour d'un VIP :**

```yaml
automation:
  - alias: "Annuals - événement VIP aujourd'hui"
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

**Me le rappeler 7 jours avant un jalon important :**

```yaml
automation:
  - alias: "Annuals - jalon important dans 7 jours"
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

Adaptez le `"7"` du second exemple à l'avance avec laquelle vous voulez le rappel, et ajoutez un second bloc `repeat` (ou dupliquez l'automatisation) si vous voulez plus d'un délai.

**Ouvrir les volets plus tard un jour de repos** - week-end, jour férié ou vacances scolaires :

> **Important :** Cet exemple a besoin des vacances scolaires importées avec **chaque jour** coché (voir [Vacances scolaires](../holidays/#vacances-scolaires-et-autres-périodes-de-plusieurs-jours)). Des vacances importées seulement par leur premier et leur dernier jour sont deux événements à deux dates, qui peuvent vous dire que des vacances *commencent* aujourd'hui, mais pas que vous êtes en plein milieu. Avec chaque jour importé, « est-ce jour de congé aujourd'hui » revient simplement à « un événement de jour férié tombe-t-il aujourd'hui ».

```yaml
automation:
  - alias: "Annuals - volets ouverts plus tard les jours de repos"
    triggers:
      - trigger: time
        at: "07:00:00"
        id: early
      - trigger: time
        at: "09:00:00"
        id: late
    variables:
      # Samedi/dimanche, ou tout jour férié ou de vacances scolaires tombant aujourd'hui.
      day_off: >
        {{ now().weekday() >= 5
           or states.sensor
              | selectattr('entity_id', 'match', '^sensor\.annuals_')
              | selectattr('attributes.category', 'defined')
              | selectattr('attributes.category', 'in', ['public', 'school'])
              | selectattr('state', 'equalto', '0')
              | list | count > 0 }}
    conditions:
      # Un seul des deux déclencheurs passe ici : le tardif un jour de repos,
      # le matinal sinon.
      - condition: template
        value_template: "{{ (trigger.id == 'late') == (day_off | bool) }}"
    actions:
      - action: cover.open_cover
        target:
          entity_id: cover.bedroom
```

**Allumer et éteindre les lumières au hasard pendant votre absence** - pendant toute la durée d'un événement sur plusieurs jours, sans toucher à l'automatisation quand les dates changent :

```yaml
automation:
  - alias: "Annuals - simulation de présence en cas d'absence"
    # Au plus un cycle de lampe à la fois ; un déclencheur tombant en plein
    # cycle est abandonné plutôt que mis en file d'attente.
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
      # Vrai tant qu'un événement ponctuel sur plusieurs jours est en cours -
      # « in_progress » n'existe que sur ceux-là, rien d'autre ne peut donc
      # correspondre (voir Des événements sur plusieurs jours).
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

Cette dernière automatisation se déclenche pour *n'importe quel* événement sur plusieurs jours en cours, ce qui est généralement ce que l'on veut - une conférence loin de chez soi simule une présence aussi bien que des vacances. Pour la lier plutôt à un voyage précis, remplacez la condition de modèle par `{{ is_state_attr('sensor.annuals_one_time_vacation', 'in_progress', true) }}`.
