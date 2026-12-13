---
title: "Dina egna automationer"
description: "Exempel som väljer händelser efter deras attribut."
---

Varje händelse är en vanlig sensor med vanliga attribut – `vip`, `important`, `category`, `in_progress` och de övriga (se [Skapade entiteter](../entities/)) – så allt som kortet eller blueprinten kan göra kan dina egna automationer också göra. Exemplen nedan nämner aldrig en enskild händelses entitet: de väljer bland `sensor.annuals_*` efter attribut, så de fortsätter att fungera som de är oavsett hur många händelser du lägger till eller tar bort senare. Byt ut `notify.notify` mot din egen aviseringsmottagare (t.ex. `notify.mobile_app_your_phone`).

**Avisera mig när det är en VIP-händelse idag:**

```yaml
automation:
  - alias: "Annuals - VIP-händelse idag"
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

**Påminn mig 7 dagar före en viktig milstolpe:**

```yaml
automation:
  - alias: "Annuals - viktig milstolpe om 7 dagar"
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

Anpassa `"7"` i det andra exemplet efter hur långt i förväg du vill ha påminnelsen, och lägg till ett andra `repeat`-block (eller duplicera automationen) om du vill ha mer än en förvarning.

**Dra upp rulljalusierna senare på en ledig dag** – helg, allmän helgdag eller skollov:

> **Viktigt:** Det här kräver att skolloven är importerade med **varje dag** markerad (se [Skollov](../holidays/#skollov-och-andra-lov-på-flera-dagar)). Ett lov som bara är importerat som sin första och sista dag är två händelser på två dagar, vilket kan tala om att ett lov *börjar* idag men inte att du är mitt i ett. Med varje dag importerad blir ”är det helgdag idag” helt enkelt ”infaller någon helgdagshändelse idag”.

```yaml
automation:
  - alias: "Annuals - rulljalusierna upp senare på lediga dagar"
    triggers:
      - trigger: time
        at: "07:00:00"
        id: early
      - trigger: time
        at: "09:00:00"
        id: late
    variables:
      # Lördag/söndag, eller en allmän helgdag eller skollovsdag som infaller idag.
      day_off: >
        {{ now().weekday() >= 5
           or states.sensor
              | selectattr('entity_id', 'match', '^sensor\.annuals_')
              | selectattr('attributes.category', 'defined')
              | selectattr('attributes.category', 'in', ['public', 'school'])
              | selectattr('state', 'equalto', '0')
              | list | count > 0 }}
    conditions:
      # Exakt en av de två utlösarna klarar det här: den sena på en ledig
      # dag, annars den tidiga.
      - condition: template
        value_template: "{{ (trigger.id == 'late') == (day_off | bool) }}"
    actions:
      - action: cover.open_cover
        target:
          entity_id: cover.bedroom
```

**Tänd och släck lampor slumpmässigt medan du är borta** – under hela den tid en flerdagshändelse varar, utan att röra automationen när datumen ändras:

```yaml
automation:
  - alias: "Annuals - närvarosimulering under bortavaro"
    # Kör högst en lampcykel åt gången; en utlösare som kommer mitt i en
    # cykel släpps i stället för att köas.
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
      # Sant medan en flerdags engångshändelse pågår - "in_progress" finns
      # bara på dem, så inget annat kan matcha (se Händelser som sträcker
      # sig över flera dagar).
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

Det sista exemplet löser ut för *vilken* flerdagshändelse som helst som pågår just nu, vilket oftast är det du vill – en konferens på annan ort simulerar närvaro precis lika bra som en semester. Vill du i stället knyta det till en viss resa byter du ut mallvillkoret mot `{{ is_state_attr('sensor.annuals_one_time_vacation', 'in_progress', true) }}`.
