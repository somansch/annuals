---
title: "Kendi otomasyonlarınız"
description: "Etkinlikleri özniteliklerine göre seçen örnekler."
---

Her etkinlik, düz öznitelikleri olan düz bir sensördür – `vip`, `important`, `category`, `in_progress` ve diğerleri ([Oluşturulan varlıklar](../entities/) bölümüne bakın) – bu yüzden kartın veya taslağın yapabildiği her şeyi kendi otomasyonlarınız da yapabilir. Aşağıdaki örnekler hiçbir etkinlik varlığını adıyla anmaz: `sensor.annuals_*` üzerinde özniteliğe göre seçim yaparlar; böylece sonradan kaç etkinlik ekleyip kaldırırsanız kaldırın olduğu gibi çalışmaya devam ederler. `notify.notify` yerine kendi bildirim hedefinizi yazın (örn. `notify.mobile_app_your_phone`).

**Bir VIP'nin günü bugün olduğunda bana bildir:**

```yaml
automation:
  - alias: "Annuals – bugün VIP etkinliği"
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

**Önemli bir dönüm noktasından 7 gün önce bana hatırlat:**

```yaml
automation:
  - alias: "Annuals – 7 gün sonra önemli dönüm noktası"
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

İkinci örnekteki `"7"` değerini, hatırlatmayı ne kadar önceden istediğinize göre ayarlayın; birden çok ön süre istiyorsanız ikinci bir `repeat` bloğu ekleyin (veya otomasyonu çoğaltın).

**Tatil günlerinde panjurları daha geç aç** – hafta sonu, resmi tatil veya okul tatili:

> **Önemli:** Bunun için okul tatillerinin **her gün** işaretlenerek içe aktarılmış olması gerekir ([Okul tatilleri](../holidays/#okul-tatilleri-ve-diğer-çok-günlü-tatiller) bölümüne bakın). Yalnızca ilk ve son günü içe aktarılmış bir tatil, iki güne düşen iki etkinliktir; size bugün bir tatilin *başladığını* söyleyebilir ama ortasında olduğunuzu söyleyemez. Her gün içe aktarıldığında "bugün tatil mi" sorusu yalnızca "bugüne düşen bir tatil etkinliği var mı" demektir.

```yaml
automation:
  - alias: "Annuals – tatil günlerinde panjurlar daha geç"
    triggers:
      - trigger: time
        at: "07:00:00"
        id: early
      - trigger: time
        at: "09:00:00"
        id: late
    variables:
      # Cumartesi/pazar ya da bugüne düşen herhangi bir resmi tatil veya okul tatili.
      day_off: >
        {{ now().weekday() >= 5
           or states.sensor
              | selectattr('entity_id', 'match', '^sensor\.annuals_')
              | selectattr('attributes.category', 'defined')
              | selectattr('attributes.category', 'in', ['public', 'school'])
              | selectattr('state', 'equalto', '0')
              | list | count > 0 }}
    conditions:
      # İki tetikleyiciden tam olarak biri bunu geçer: tatil gününde geç olan,
      # diğer günlerde erken olan.
      - condition: template
        value_template: "{{ (trigger.id == 'late') == (day_off | bool) }}"
    actions:
      - action: cover.open_cover
        target:
          entity_id: cover.bedroom
```

**Siz yokken ışıkları rastgele açıp kapat** – çok günlü bir etkinliğin tüm süresi boyunca, tarihler değiştiğinde otomasyona dokunmadan:

```yaml
automation:
  - alias: "Annuals – siz yokken evde biri varmış gibi"
    # Aynı anda en fazla bir lamba döngüsü çalışır; döngünün ortasına denk gelen
    # bir tetikleyici sıraya alınmaz, düşürülür.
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
      # Çok günlü bir tek seferlik etkinlik sürdüğü sürece doğrudur - "in_progress"
      # yalnızca bunlarda bulunur, bu yüzden başka hiçbir şey eşleşemez (bkz.
      # Birkaç güne yayılan etkinlikler).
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

Sonuncusu, şu anda süren *herhangi bir* çok günlü etkinlikte çalışır; genellikle istenen de budur – evden uzaktaki bir konferans, evde biri varmış izlenimi için bir tatil kadar iyi bir nedendir. Onu bunun yerine belirli bir geziye bağlamak için şablon koşulunu `{{ is_state_attr('sensor.annuals_one_time_vacation', 'in_progress', true) }}` ile değiştirin.
