---
title: "Jūsų pačių automatizavimai"
description: "Pavyzdžiai, kurie įvykius atrenka pagal atributus."
---

Kiekvienas įvykis yra paprastas jutiklis su paprastais atributais – `vip`, `important`, `category`, `in_progress` ir kitais (žr. [Sukuriami subjektai](../entities/)) – todėl viską, ką gali kortelė ar brėžinys, gali ir jūsų pačių automatizavimai. Toliau pateiktuose pavyzdžiuose niekada neminimas konkretaus įvykio subjektas: jie pagal atributus atrenka iš `sensor.annuals_*`, todėl veikia be pakeitimų, kad ir kiek įvykių vėliau pridėtumėte ar pašalintumėte. `notify.notify` pakeiskite savo pranešimų gavėju (pvz., `notify.mobile_app_your_phone`).

**Pranešti, kai šiandien yra VIP diena:**

```yaml
automation:
  - alias: "Annuals - šiandien VIP įvykis"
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

**Priminti likus 7 dienoms iki svarbaus jubiliejaus:**

```yaml
automation:
  - alias: "Annuals - svarbus jubiliejus po 7 dienų"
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

Antrajame pavyzdyje pakeiskite `"7"` tokiu skaičiumi, prieš kiek dienų norite priminimo, ir pridėkite antrą `repeat` bloką (arba dubliuokite automatizavimą), jei norite priminti daugiau nei vieną kartą.

**Laisvadienį žaliuzes pakelti vėliau** – savaitgalį, per valstybinę šventę arba mokyklų atostogas:

> **Svarbu:** šiam pavyzdžiui mokyklų atostogos turi būti importuotos pažymėjus **kiekvieną dieną** (žr. [Mokyklų atostogos](../holidays/#mokyklų-atostogos-ir-kitos-kelių-dienų-atostogos)). Atostogos, importuotos tik kaip pirma ir paskutinė diena, yra du įvykiai dviem dienoms: jie gali pasakyti, kad atostogos *prasideda* šiandien, bet ne tai, kad jos jau įpusėjusios. Importavus kiekvieną dieną, klausimas „ar šiandien laisvadienis“ tampa tiesiog „ar šiandien yra bent vienas šventės įvykis“.

```yaml
automation:
  - alias: "Annuals - laisvadieniais žaliuzės pakeliamos vėliau"
    triggers:
      - trigger: time
        at: "07:00:00"
        id: early
      - trigger: time
        at: "09:00:00"
        id: late
    variables:
      # Šeštadienis / sekmadienis arba bet kuri šiandienos valstybinė šventė ar mokyklų atostogos.
      day_off: >
        {{ now().weekday() >= 5
           or states.sensor
              | selectattr('entity_id', 'match', '^sensor\.annuals_')
              | selectattr('attributes.category', 'defined')
              | selectattr('attributes.category', 'in', ['public', 'school'])
              | selectattr('state', 'equalto', '0')
              | list | count > 0 }}
    conditions:
      # Iš dviejų trigerių čia lieka lygiai vienas: laisvadienį vėlyvasis,
      # kitomis dienomis ankstyvasis.
      - condition: template
        value_template: "{{ (trigger.id == 'late') == (day_off | bool) }}"
    actions:
      - action: cover.open_cover
        target:
          entity_id: cover.bedroom
```

**Atsitiktinai įjungti ir išjungti šviesas, kol esate išvykę** – visą kelių dienų įvykio laiką, neliečiant automatizavimo, kai pasikeičia datos:

```yaml
automation:
  - alias: "Annuals - buvimo namuose imitavimas išvykus"
    # Vienu metu vyksta ne daugiau kaip vienas lempos ciklas; ciklo viduryje
    # suveikęs trigeris atmetamas, o ne dedamas į eilę.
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
      # Teisinga, kol vyksta bet kuris kelių dienų vienkartinis įvykis: "in_progress"
      # yra tik tokiuose įvykiuose, todėl niekas kitas netiks (žr. Įvykiai,
      # trunkantys kelias dienas).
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

Paskutinis suveikia per *bet kurį* šiuo metu vykstantį kelių dienų įvykį, ir dažniausiai to ir norisi – per konferenciją toli nuo namų buvimas namuose imituojamas taip pat gerai kaip per atostogas. Norėdami susieti jį su viena konkrečia kelione, pakeiskite šablono sąlygą į `{{ is_state_attr('sensor.annuals_one_time_vacation', 'in_progress', true) }}`.
