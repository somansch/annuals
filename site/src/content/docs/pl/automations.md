---
title: "Własne automatyzacje"
description: "Przykłady, które wybierają wydarzenia według ich atrybutów."
---

Każde wydarzenie to zwykły sensor ze zwykłymi atrybutami – `vip`, `important`, `category`, `in_progress` i pozostałe (zobacz [Encje](../entities/)) – więc wszystko, co potrafi karta lub schemat, potrafią też twoje własne automatyzacje. Poniższe przykłady nie wymieniają żadnej pojedynczej encji wydarzenia: wybierają spośród `sensor.annuals_*` według atrybutów, więc działają bez zmian niezależnie od tego, ile wydarzeń później dodasz lub usuniesz. Zastąp `notify.notify` własnym celem powiadomień (np. `notify.mobile_app_your_phone`).

**Powiadom mnie, gdy ktoś z VIP ma dzisiaj swój dzień:**

```yaml
automation:
  - alias: "Annuals - wydarzenie VIP dzisiaj"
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

**Przypomnij mi 7 dni przed ważnym jubileuszem:**

```yaml
automation:
  - alias: "Annuals - ważny jubileusz za 7 dni"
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

Dopasuj `"7"` w drugim przykładzie do tego, z jakim wyprzedzeniem chcesz dostać przypomnienie, a jeśli chcesz więcej niż jeden termin, dodaj drugi blok `repeat` (albo zduplikuj automatyzację).

**Otwieraj rolety później w dzień wolny** – weekend, święto lub ferie szkolne:

> **Ważne:** Ten przykład wymaga ferii szkolnych zaimportowanych z zaznaczoną opcją **każdy dzień** (zobacz [Ferie szkolne](../holidays/#ferie-szkolne-i-inne-przerwy-wielodniowe)). Przerwa zaimportowana tylko jako pierwszy i ostatni dzień to dwa wydarzenia w dwa dni, które mogą powiedzieć, że przerwa dzisiaj *się zaczyna*, ale nie to, że jesteś w jej środku. Gdy zaimportowany jest każdy dzień, „czy dzisiaj jest wolne” to po prostu „czy dzisiaj wypada jakieś święto”.

```yaml
automation:
  - alias: "Annuals - rolety później w dni wolne"
    triggers:
      - trigger: time
        at: "07:00:00"
        id: early
      - trigger: time
        at: "09:00:00"
        id: late
    variables:
      # Sobota/niedziela albo święto lub ferie szkolne wypadające dzisiaj.
      day_off: >
        {{ now().weekday() >= 5
           or states.sensor
              | selectattr('entity_id', 'match', '^sensor\.annuals_')
              | selectattr('attributes.category', 'defined')
              | selectattr('attributes.category', 'in', ['public', 'school'])
              | selectattr('state', 'equalto', '0')
              | list | count > 0 }}
    conditions:
      # Przechodzi dokładnie jeden z dwóch wyzwalaczy: późniejszy w dzień
      # wolny, wcześniejszy w każdy inny.
      - condition: template
        value_template: "{{ (trigger.id == 'late') == (day_off | bool) }}"
    actions:
      - action: cover.open_cover
        target:
          entity_id: cover.bedroom
```

**Losowo włączaj i wyłączaj światła, gdy cię nie ma** – przez cały czas trwania wielodniowego wydarzenia, bez zmian w automatyzacji, gdy zmienią się daty:

```yaml
automation:
  - alias: "Annuals - symulacja obecności podczas wyjazdu"
    # Działa najwyżej jeden cykl lampy naraz; wyzwalacz w trakcie cyklu
    # jest pomijany, a nie kolejkowany.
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
      # Prawda, dopóki trwa dowolne wielodniowe wydarzenie jednorazowe -
      # "in_progress" istnieje tylko przy nich, więc nic innego nie pasuje
      # (zobacz Wydarzenia trwające kilka dni).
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

Ten ostatni przykład reaguje na *każde* trwające właśnie wydarzenie wielodniowe i zwykle o to chodzi – konferencja poza domem symuluje obecność tak samo dobrze jak urlop. Aby powiązać go z jedną konkretną podróżą, zastąp warunek szablonowy przez `{{ is_state_attr('sensor.annuals_one_time_vacation', 'in_progress', true) }}`.
