---
title: "Suas próprias automações"
description: "Exemplos que selecionam eventos pelos seus atributos."
---

Cada evento é um sensor comum com atributos comuns - `vip`, `important`, `category`, `in_progress` e os demais (veja [Entidades criadas](../entities/)) - então tudo o que o cartão ou o blueprint pode fazer, suas próprias automações também podem. Os exemplos abaixo nunca citam uma entidade de evento específica: eles selecionam entre `sensor.annuals_*` por atributo, de modo que continuam funcionando como estão, não importa quantos eventos você adicione ou remova depois. Substitua `notify.notify` pelo seu próprio destino de notificação (por exemplo, `notify.mobile_app_your_phone`).

**Avise-me quando um VIP tiver seu dia hoje:**

```yaml
automation:
  - alias: "Annuals - evento VIP hoje"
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

**Lembre-me 7 dias antes de um marco importante:**

```yaml
automation:
  - alias: "Annuals - marco importante em 7 dias"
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

Ajuste o `"7"` do segundo exemplo à antecedência com que você quer o lembrete e acrescente um segundo bloco `repeat` (ou duplique a automação) se quiser mais de uma antecedência.

**Abrir as persianas mais tarde em um dia de folga** - fim de semana, feriado ou férias escolares:

> **Importante:** Este exemplo precisa das férias escolares importadas com **cada dia** marcado (veja [Férias escolares](../holidays/#férias-escolares-e-outros-períodos-de-vários-dias)). Férias importadas só com o primeiro e o último dia são dois eventos em dois dias, que podem dizer que as férias *começam* hoje, mas não que você está no meio delas. Com cada dia importado, "hoje é feriado ou férias" é simplesmente "há algum evento de feriado para hoje".

```yaml
automation:
  - alias: "Annuals - persianas abrem mais tarde nos dias de folga"
    triggers:
      - trigger: time
        at: "07:00:00"
        id: early
      - trigger: time
        at: "09:00:00"
        id: late
    variables:
      # Sábado/domingo, ou qualquer feriado ou férias escolares que caiam hoje.
      day_off: >
        {{ now().weekday() >= 5
           or states.sensor
              | selectattr('entity_id', 'match', '^sensor\.annuals_')
              | selectattr('attributes.category', 'defined')
              | selectattr('attributes.category', 'in', ['public', 'school'])
              | selectattr('state', 'equalto', '0')
              | list | count > 0 }}
    conditions:
      # Só um dos dois gatilhos passa por aqui: o tardio em um dia de folga,
      # o cedo nos demais.
      - condition: template
        value_template: "{{ (trigger.id == 'late') == (day_off | bool) }}"
    actions:
      - action: cover.open_cover
        target:
          entity_id: cover.bedroom
```

**Acender e apagar luzes ao acaso enquanto você está fora** - durante toda a duração de um evento de vários dias, sem mexer na automação quando as datas mudam:

```yaml
automation:
  - alias: "Annuals - simulação de presença durante a ausência"
    # Executa no máximo um ciclo de lâmpada por vez; um gatilho no meio do
    # ciclo é descartado em vez de entrar na fila.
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
      # Verdadeiro enquanto algum evento único de vários dias acontece -
      # "in_progress" só existe neles, então nada mais pode corresponder
      # (veja Eventos que duram vários dias).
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

A última dispara para *qualquer* evento de vários dias que esteja acontecendo, o que em geral é o que você quer - uma conferência longe de casa simula presença tão bem quanto uma viagem de férias. Para ligá-la a uma viagem específica, substitua a condição de template por `{{ is_state_attr('sensor.annuals_one_time_vacation', 'in_progress', true) }}`.
