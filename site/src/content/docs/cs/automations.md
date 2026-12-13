---
title: "Vlastní automatizace"
description: "Příklady, které vybírají události podle jejich atributů."
---

Každá událost je obyčejný senzor s obyčejnými atributy – `vip`, `important`, `category`, `in_progress` a dalšími (viz [Vytvořené entity](../entities/)) – takže cokoli umí karta nebo šablona připomínek (blueprint), umí i vaše vlastní automatizace. Příklady níže nikdy nejmenují jedinou entitu události: vybírají z `sensor.annuals_*` podle atributu, takže fungují beze změny bez ohledu na to, kolik událostí později přidáte nebo odeberete. Nahraďte `notify.notify` svým vlastním cílem oznámení (např. `notify.mobile_app_your_phone`).

**Upozornit mě, když má dnes svůj den někdo označený jako VIP:**

```yaml
automation:
  - alias: "Annuals - dnes má událost VIP"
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

**Připomenout mi důležitý milník 7 dní předem:**

```yaml
automation:
  - alias: "Annuals - významné výročí za 7 dní"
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

Upravte `"7"` ve druhém příkladu podle toho, jak dlouho předem chcete připomínku dostat, a chcete-li víc než jeden předstih, přidejte druhý blok `repeat` (nebo automatizaci duplikujte).

**Otevřít rolety později ve volný den** – víkend, státní svátek nebo školní prázdniny:

> **Důležité:** Tento příklad potřebuje školní prázdniny importované se zaškrtnutým **každým dnem** (viz [Školní prázdniny](../holidays/#školní-prázdniny-a-další-vícedenní-prázdniny)). Prázdniny importované jen svým prvním a posledním dnem jsou dvě události ve dvou dnech, které vám řeknou, že prázdniny dnes *začínají*, ale ne, že jste uprostřed nich. S importovaným každým dnem znamená „je dnes volno“ prostě „připadá na dnešek nějaká událost svátku“.

```yaml
automation:
  - alias: "Annuals - ve volné dny rolety nahoru později"
    triggers:
      - trigger: time
        at: "07:00:00"
        id: early
      - trigger: time
        at: "09:00:00"
        id: late
    variables:
      # Sobota/neděle nebo jakýkoli dnešní státní svátek či školní prázdniny.
      day_off: >
        {{ now().weekday() >= 5
           or states.sensor
              | selectattr('entity_id', 'match', '^sensor\.annuals_')
              | selectattr('attributes.category', 'defined')
              | selectattr('attributes.category', 'in', ['public', 'school'])
              | selectattr('state', 'equalto', '0')
              | list | count > 0 }}
    conditions:
      # Projde právě jeden ze dvou spouštěčů: ve volný den ten pozdější,
      # jinak ten dřívější.
      - condition: template
        value_template: "{{ (trigger.id == 'late') == (day_off | bool) }}"
    actions:
      - action: cover.open_cover
        target:
          entity_id: cover.bedroom
```

**Náhodně rozsvěcet a zhasínat světla, když jste pryč** – po celou dobu vícedenní události, aniž byste při změně dat museli sahat na automatizaci:

```yaml
automation:
  - alias: "Annuals - simulace přítomnosti, když nejste doma"
    # Najednou běží nejvýše jeden cyklus lampy; spouštěč, který přijde
    # uprostřed cyklu, se zahodí místo zařazení do fronty.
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
      # Platí, dokud probíhá nějaká vícedenní jednorázová událost - "in_progress"
      # existuje jen u nich, takže nic jiného nevyhoví (viz Události, které
      # trvají několik dní).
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

Poslední příklad se spustí pro *jakoukoli* vícedenní událost, která právě probíhá, což obvykle chcete – konference mimo domov simuluje přítomnost stejně dobře jako dovolená. Chcete-li ho místo toho svázat s jednou konkrétní cestou, nahraďte podmínku se šablonou výrazem `{{ is_state_attr('sensor.annuals_one_time_vacation', 'in_progress', true) }}`.
