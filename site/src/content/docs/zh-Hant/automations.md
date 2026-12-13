---
title: "你自己的自動化"
description: "依屬性選取事件的範例。"
---

每個事件都是一個普通的感測器，帶有普通的屬性，包括 `vip`、`important`、`category`、`in_progress` 等（請見[建立的實體](../entities/)），因此卡片或藍圖能做到的事，你自己的自動化也都能做到。下方的範例完全沒有指名任何單一事件實體：它們依屬性從 `sensor.annuals_*` 中選取，因此無論你之後新增或移除多少事件，都能原樣繼續運作。請將 `notify.notify` 換成你自己的通知目標（例如 `notify.mobile_app_your_phone`）。

**今天是某位 VIP 的日子時通知我：**

```yaml
automation:
  - alias: "Annuals - 今天有 VIP 事件"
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

**在重要里程碑的 7 天前提醒我：**

```yaml
automation:
  - alias: "Annuals - 7 天後有重要里程碑"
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

請將第二個範例中的 `"7"` 調整為你想提前提醒的天數；若想要不只一個提前時間，可以加入第二個 `repeat` 區塊（或複製整個自動化）。

**放假日晚一點才打開百葉窗**，包括週末、國定假日或學校假期：

> **重要：** 這個範例需要在匯入學校假期時勾選**每一天**（請見[學校假期](../holidays/#學校假期和其他連休)）。只匯入第一天和最後一天的連休，是兩天各一個事件，可以告訴你連休今天*開始*，卻無法告訴你正處於連休之中。匯入每一天之後，「今天是不是假日」就只是「今天有沒有任何假日事件」。

```yaml
automation:
  - alias: "Annuals - 放假日晚一點開百葉窗"
    triggers:
      - trigger: time
        at: "07:00:00"
        id: early
      - trigger: time
        at: "09:00:00"
        id: late
    variables:
      # 星期六／星期日，或今天是任何國定假日或學校假期。
      day_off: >
        {{ now().weekday() >= 5
           or states.sensor
              | selectattr('entity_id', 'match', '^sensor\.annuals_')
              | selectattr('attributes.category', 'defined')
              | selectattr('attributes.category', 'in', ['public', 'school'])
              | selectattr('state', 'equalto', '0')
              | list | count > 0 }}
    conditions:
      # 兩個觸發器中恰好只有一個會通過：放假日是較晚的那個，
      # 其他日子則是較早的那個。
      - condition: template
        value_template: "{{ (trigger.id == 'late') == (day_off | bool) }}"
    actions:
      - action: cover.open_cover
        target:
          entity_id: cover.bedroom
```

**外出時隨機開關電燈**，在多日事件的整段期間進行，日期變更時也不必更動自動化：

```yaml
automation:
  - alias: "Annuals - 外出時模擬有人在家"
    # 一次最多只執行一個電燈循環；在循環進行中觸發的
    # 會直接捨棄，而不是排入佇列。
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
      # 只要有任何多日的一次性事件正在進行就為 true：「in_progress」
      # 只存在於這類事件，所以不會有其他東西符合（請見
      # 「橫跨多天的事件」）。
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

最後一個自動化會在*任何*正在進行的多日事件期間觸發，這通常正是你要的：離家參加研討會，和度假一樣適合模擬有人在家。若只想對應某一趟特定的旅行，請將範本條件換成 `{{ is_state_attr('sensor.annuals_one_time_vacation', 'in_progress', true) }}`。
