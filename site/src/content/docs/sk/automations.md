---
title: "Vlastné automatizácie"
description: "Príklady, ktoré vyberajú udalosti podľa ich atribútov."
---

Každá udalosť je obyčajný senzor s obyčajnými atribútmi - `vip`, `important`, `category`, `in_progress` a ďalšími (pozri [Vytvorené entity](../entities/)) - takže čokoľvek, čo dokáže karta alebo blueprint, dokážu aj vaše vlastné automatizácie. Príklady nižšie nikdy nemenujú jednotlivú entitu udalosti: vyberajú zo `sensor.annuals_*` podľa atribútov, takže fungujú bez zmeny ďalej, nech neskôr pridáte alebo odstránite koľkokoľvek udalostí. Nahraďte `notify.notify` svojím vlastným cieľom oznámení (napr. `notify.mobile_app_your_phone`).

**Oznámiť, keď má dnes svoj deň niekto VIP:**

```yaml
automation:
  - alias: "Annuals - dnes udalosť VIP"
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

**Pripomenúť 7 dní pred dôležitým míľnikom:**

```yaml
automation:
  - alias: "Annuals - dôležitý míľnik o 7 dní"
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

Upravte `"7"` v druhom príklade podľa toho, ako ďaleko vopred chcete pripomienku, a ak chcete viac ako jeden predstih, pridajte druhý blok `repeat` (alebo automatizáciu duplikujte).

**Vo voľný deň otvoriť rolety neskôr** - víkend, štátny sviatok alebo školské prázdniny:

> **Dôležité:** Tento príklad potrebuje školské prázdniny importované so začiarknutým **každým dňom** (pozri [Školské prázdniny](../holidays/#školské-prázdniny-a-iné-viacdňové-prázdniny)). Prázdniny importované iba ako prvý a posledný deň sú dve udalosti v dvoch dňoch, ktoré vám povedia, že sa dnes prázdniny *začínajú*, ale nie, že ste uprostred nich. Keď je importovaný každý deň, „je dnes sviatok“ znamená jednoducho „pripadá na dnes nejaká sviatková udalosť“.

```yaml
automation:
  - alias: "Annuals - vo voľné dni rolety hore neskôr"
    triggers:
      - trigger: time
        at: "07:00:00"
        id: early
      - trigger: time
        at: "09:00:00"
        id: late
    variables:
      # Sobota/nedeľa alebo štátny sviatok či školské prázdniny, ktoré sú dnes.
      day_off: >
        {{ now().weekday() >= 5
           or states.sensor
              | selectattr('entity_id', 'match', '^sensor\.annuals_')
              | selectattr('attributes.category', 'defined')
              | selectattr('attributes.category', 'in', ['public', 'school'])
              | selectattr('state', 'equalto', '0')
              | list | count > 0 }}
    conditions:
      # Prejde presne jeden z dvoch spúšťačov: vo voľný deň ten neskorší,
      # inak ten skorší.
      - condition: template
        value_template: "{{ (trigger.id == 'late') == (day_off | bool) }}"
    actions:
      - action: cover.open_cover
        target:
          entity_id: cover.bedroom
```

**Náhodne zapínať a vypínať svetlá, kým ste preč** - po celú dĺžku viacdňovej udalosti, bez zásahu do automatizácie pri zmene dátumov:

```yaml
automation:
  - alias: "Annuals - simulácia prítomnosti počas neprítomnosti"
    # Naraz beží najviac jeden cyklus lampy; spúšťač, ktorý príde uprostred
    # cyklu, sa zahodí a nezaradí do frontu.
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
      # Platí, kým prebieha akákoľvek viacdňová jednorazová udalosť - „in_progress“
      # existuje iba pri nich, takže nič iné vyhovieť nemôže (pozri Udalosti
      # na viac dní).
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

Posledný príklad sa spustí pri *ktorejkoľvek* viacdňovej udalosti, ktorá práve prebieha, čo je zvyčajne to, čo chcete - konferencia mimo domova simuluje prítomnosť rovnako dobre ako dovolenka. Ak ho chcete namiesto toho naviazať na jednu konkrétnu cestu, nahraďte podmienku šablóny výrazom `{{ is_state_attr('sensor.annuals_one_time_vacation', 'in_progress', true) }}`.
