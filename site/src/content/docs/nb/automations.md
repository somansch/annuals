---
title: "Dine egne automasjoner"
description: "Eksempler som velger hendelser etter attributtene deres."
---

Hver hendelse er en vanlig sensor med vanlige attributter – `vip`, `important`, `category`, `in_progress` og resten (se [Opprettede entiteter](../entities/)) – så alt kortet eller blåkopien kan gjøre, kan dine egne automasjoner også gjøre. Eksemplene nedenfor nevner aldri en enkelt hendelsesentitet: De velger blant `sensor.annuals_*` etter attributt, så de fortsetter å virke som de er, uansett hvor mange hendelser du legger til eller fjerner senere. Bytt ut `notify.notify` med ditt eget varslingsmål (f.eks. `notify.mobile_app_your_phone`).

**Varsle meg når en VIP har dagen sin i dag:**

```yaml
automation:
  - alias: "Annuals – VIP-hendelse i dag"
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

**Minn meg på det 7 dager før en viktig milepæl:**

```yaml
automation:
  - alias: "Annuals – viktig milepæl om 7 dager"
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

Endre `"7"` i det andre eksemplet til så lang tid i forveien som du vil bli påminnet, og legg til enda en `repeat`-blokk (eller dupliser automasjonen) hvis du vil ha mer enn én påminnelse på forhånd.

**Åpne rullegardinene senere på en fridag** – helg, helligdag eller skoleferie:

> **Viktig:** Denne trenger skoleferiene importert med **hver dag** avkrysset (se [Skoleferier](../holidays/#skoleferier-og-andre-flerdagers-ferier)). En ferie som bare er importert med sin første og siste dag, er to hendelser på to dager, og de kan fortelle deg at en ferie *begynner* i dag, men ikke at du er midt i en. Når hver dag er importert, er «er det fri i dag» ganske enkelt «er det en helligdagshendelse i dag».

```yaml
automation:
  - alias: "Annuals – rullegardiner opp senere på fridager"
    triggers:
      - trigger: time
        at: "07:00:00"
        id: early
      - trigger: time
        at: "09:00:00"
        id: late
    variables:
      # Lørdag/søndag, eller en helligdag eller skoleferie som faller på i dag.
      day_off: >
        {{ now().weekday() >= 5
           or states.sensor
              | selectattr('entity_id', 'match', '^sensor\.annuals_')
              | selectattr('attributes.category', 'defined')
              | selectattr('attributes.category', 'in', ['public', 'school'])
              | selectattr('state', 'equalto', '0')
              | list | count > 0 }}
    conditions:
      # Nøyaktig én av de to utløserne slipper gjennom her: den sene på en
      # fridag, ellers den tidlige.
      - condition: template
        value_template: "{{ (trigger.id == 'late') == (day_off | bool) }}"
    actions:
      - action: cover.open_cover
        target:
          entity_id: cover.bedroom
```

**Slå lys av og på tilfeldig mens du er borte** – så lenge en flerdagshendelse varer, uten å røre automasjonen når datoene endrer seg:

```yaml
automation:
  - alias: "Annuals – simulert tilstedeværelse når dere er borte"
    # Kjører høyst én lampesyklus om gangen; en utløser midt i en syklus
    # forkastes i stedet for å settes i kø.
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
      # Sann så lenge en engangshendelse over flere dager pågår – "in_progress"
      # finnes bare på dem, så ingenting annet kan slå til (se Hendelser som
      # strekker seg over flere dager).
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

Den siste slår til for *enhver* flerdagshendelse som pågår, og det er vanligvis det du vil – en konferanse et annet sted gir like god grunn til å simulere tilstedeværelse som en ferie. Vil du knytte den til én bestemt reise i stedet, bytter du ut malbetingelsen med `{{ is_state_attr('sensor.annuals_one_time_vacation', 'in_progress', true) }}`.
