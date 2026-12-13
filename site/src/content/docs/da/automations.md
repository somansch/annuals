---
title: "Dine egne automatiseringer"
description: "Eksempler, der vælger begivenheder ud fra deres attributter."
---

Hver begivenhed er en almindelig sensor med almindelige attributter – `vip`, `important`, `category`, `in_progress` og resten (se [Oprettede entiteter](../entities/)) – så alt, hvad kortet eller blueprintet kan, kan dine egne automatiseringer også. Eksemplerne nedenfor nævner aldrig en enkelt begivenhedsentitet: de vælger blandt `sensor.annuals_*` efter attribut, så de bliver ved med at virke, som de er, uanset hvor mange begivenheder du tilføjer eller fjerner senere. Udskift `notify.notify` med dit eget mål for notifikationer (f.eks. `notify.mobile_app_your_phone`).

**Giv mig besked, når en VIP har sin dag i dag:**

```yaml
automation:
  - alias: "Annuals - VIP-begivenhed i dag"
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

**Påmind mig 7 dage før en vigtig milepæl:**

```yaml
automation:
  - alias: "Annuals - vigtig milepæl om 7 dage"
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

Tilpas `"7"` i det andet eksempel, så det passer til, hvor lang tid i forvejen du vil påmindes, og tilføj en ekstra `repeat`-blok (eller duplikér automatiseringen), hvis du vil have mere end ét varsel.

**Åbn skodderne senere på en fridag** – weekend, offentlig helligdag eller skoleferie:

> **Vigtigt:** Denne kræver, at skoleferierne er importeret med **hver dag** afkrydset (se [Skoleferier](../holidays/#skoleferier-og-andre-ferier-over-flere-dage)). En ferie, der kun er importeret med sin første og sidste dag, er to begivenheder på to dage, og det kan fortælle dig, at en ferie *begynder* i dag, men ikke at du er midt i en. Med hver dag importeret er "er i dag en fridag" simpelthen "er der en helligdagsbegivenhed i dag".

```yaml
automation:
  - alias: "Annuals - skodder op senere på fridage"
    triggers:
      - trigger: time
        at: "07:00:00"
        id: early
      - trigger: time
        at: "09:00:00"
        id: late
    variables:
      # Lørdag/søndag eller en offentlig helligdag eller skoleferie i dag.
      day_off: >
        {{ now().weekday() >= 5
           or states.sensor
              | selectattr('entity_id', 'match', '^sensor\.annuals_')
              | selectattr('attributes.category', 'defined')
              | selectattr('attributes.category', 'in', ['public', 'school'])
              | selectattr('state', 'equalto', '0')
              | list | count > 0 }}
    conditions:
      # Præcis én af de to udløsere slipper igennem her: den sene på en
      # fridag, ellers den tidlige.
      - condition: template
        value_template: "{{ (trigger.id == 'late') == (day_off | bool) }}"
    actions:
      - action: cover.open_cover
        target:
          entity_id: cover.bedroom
```

**Tænd og sluk lys tilfældigt, mens du er væk** – i hele længden af en begivenhed over flere dage, uden at røre automatiseringen, når datoerne ændrer sig:

```yaml
automation:
  - alias: "Annuals - simuleret tilstedeværelse under fravær"
    # Kører højst én lampecyklus ad gangen; en udløser midt i en cyklus
    # droppes i stedet for at komme i kø.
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
      # Sand, mens en engangsbegivenhed over flere dage er i gang -
      # "in_progress" findes kun på dem, så intet andet kan passe (se
      # Begivenheder, der strækker sig over flere dage).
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

Den sidste udløses for *enhver* begivenhed over flere dage, der er i gang, og det er som regel det, du vil have – en konference væk hjemmefra simulerer tilstedeværelse lige så godt som en ferie. For i stedet at knytte den til én bestemt rejse udskifter du skabelonbetingelsen med `{{ is_state_attr('sensor.annuals_one_time_vacation', 'in_progress', true) }}`.
