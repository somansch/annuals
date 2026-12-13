---
title: "你自己的自动化"
description: "按属性选择事件的示例。"
---

每个事件都是一个普通的传感器，带有普通的属性——`vip`、`important`、`category`、`in_progress` 等（参见[创建的实体](../entities/)）——因此卡片或蓝图能做的任何事，你自己的自动化也能做到。下面的示例从不指名任何单个事件实体：它们按属性在 `sensor.annuals_*` 中进行选择，因此无论你以后添加或删除多少事件，都能照常工作。请把 `notify.notify` 换成你自己的通知目标（例如 `notify.mobile_app_your_phone`）。

**当某位 VIP 今天有事件时通知我：**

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
  - alias: "Annuals - 7 天后有重要里程碑"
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

根据你希望提前多久收到提醒，调整第二个示例中的 `"7"`；如果想要多个提前时间，可以再添加一个 `repeat` 块（或复制该自动化）。

**在休息日晚些打开百叶窗** - 周末、法定节假日或学校假期：

> **重要：** 此示例需要在导入学校假期时勾选**每一天**（参见[学校假期](../holidays/#学校假期和其他多日假期)）。只导入第一天和最后一天的假期是两天里的两个事件，它可以告诉你假期今天*开始*，却无法告诉你正处于假期之中。导入每一天后，“今天是节假日吗”就只是“今天有没有任何节假日事件”。

```yaml
automation:
  - alias: "Annuals - 休息日晚些打开百叶窗"
    triggers:
      - trigger: time
        at: "07:00:00"
        id: early
      - trigger: time
        at: "09:00:00"
        id: late
    variables:
      # 星期六/星期日，或今天是任何法定节假日或学校假期。
      day_off: >
        {{ now().weekday() >= 5
           or states.sensor
              | selectattr('entity_id', 'match', '^sensor\.annuals_')
              | selectattr('attributes.category', 'defined')
              | selectattr('attributes.category', 'in', ['public', 'school'])
              | selectattr('state', 'equalto', '0')
              | list | count > 0 }}
    conditions:
      # 两个触发器中恰好只有一个能通过：休息日是较晚的那个，
      # 其他日子是较早的那个。
      - condition: template
        value_template: "{{ (trigger.id == 'late') == (day_off | bool) }}"
    actions:
      - action: cover.open_cover
        target:
          entity_id: cover.bedroom
```

**外出时随机开关灯** - 在多日事件的整个期间有效，日期变化时也无需改动自动化：

```yaml
automation:
  - alias: "Annuals - 外出时模拟有人在家"
    # 同一时间最多运行一个灯光周期；周期中途到来的触发
    # 会被丢弃，而不是排队。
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
      # 只要有任何多日单次事件正在进行即为真——"in_progress"
      # 只存在于这类事件上，因此不会匹配到其他内容
      #（参见“跨越多天的事件”）。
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

最后一个示例对当前正在进行的*任何*多日事件都会触发，这通常正是你想要的——离家参加会议与度假一样可以模拟有人在家。如果只想与某一次特定的旅行绑定，请把模板条件换成 `{{ is_state_attr('sensor.annuals_one_time_vacation', 'in_progress', true) }}`。
