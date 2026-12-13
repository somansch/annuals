---
title: "提醒蓝图"
description: "提前提醒，无需编写任何 YAML。"
---

一个现成的自动化[蓝图](https://github.com/somansch/annuals/blob/main/blueprints/automation/annuals/annual_reminders.yaml)涵盖了常见的“提前提醒我”的需求，你无需自己编写任何 YAML：

[![打开你的 Home Assistant 实例，并显示已预填特定蓝图的蓝图导入对话框。](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fraw.githubusercontent.com%2Fsomansch%2Fannuals%2Fmain%2Fblueprints%2Fautomation%2Fannuals%2Fannual_reminders.yaml)

- **选择**手动挑选的事件列表，或一种或多种所选类型的所有事件（例如所有生日和结婚纪念日）——无需逐个列出实体，添加新事件时也无需更新自动化。
- **筛选**：按 VIP 和/或 Important 筛选，每项都可独立设为“必须是”或“必须不是”——两者都启用时，可选择必须同时符合 (AND)，还是符合其一即可 (OR)。
- **多日事件** (Multi-day events)：对于有结束日期的单次事件（度假旅行、会议），可倒数到开始的那天、结束的那天或两者——各自使用相同的“提前天数”阈值。结束提醒有自己的待办事项，因此勾掉“收拾行李”不会把回家的提醒也一并吞掉。
- **筛选节假日** (Holiday filters)：按**类别**（法定、学校、银行等），以及按**多日假期的哪一部分**可以提醒——开始、结束或其中的各天。筛选不适用的内容都会通过，因此*法定 + 学校*加上*假期的开始*会提醒每个法定节假日，而学校假期只在开始那天提醒，而不是在全部四十五天中每天提醒。两者都只是单纯的收窄筛选，不参与 VIP/Important 的 AND-OR 逻辑。
- **一次设置多个提前时间**，例如 `7,1,0` 表示一周前、前一天和当天——每个都只提醒一次，而不是反复催促。
- **在任何地方通知**，每种方式都有自己的可折叠部分——可自由组合：
  - **移动应用通知** (Mobile App Notify)：通过 Companion App 推送到一台或多台设备，每条通知都有可点击的“完成”(Done) 按钮——事件设置了人员时还带有其照片（参见[添加事件](../events/)中的**人员**）。
  - **通知** (Notifications)：显示在 Home Assistant 自带的通知铃铛中，和/或保持仪表盘状态辅助元素（`input_text`）的更新，供 Markdown/实体卡片使用。
  - **文字转语音播报** (Text-to-Speech Announcement)：通过任意 TTS 引擎在一个或多个媒体播放器上朗读提醒——同一天到期的多个提醒会依次播报，绝不重叠。
  - **自定义动作** (Custom Actions)：使用普通的动作编辑器完成其他任何操作——电子邮件/SMTP、WhatsApp/Telegram/Signal/ntfy，等等。
- **可自定义的文本**：通知标题和消息是你可以编辑的模板，带有事件名称、类型、周年数、剩余天数等变量——事件类型和倒计时短语（`{{ ev_type }}`、`{{ reminder_message }}`）已预先翻译成 Home Assistant 所配置的语言。
- **可选的待办事项清单跟踪** (To-do Tracking)：每个到期的提醒都会成为你所选待办事项清单上的一个事项，以渲染后的通知标题作为文本——到期日期/时间和描述会根据事件自身的日期和通知消息自动设置，因此无需额外填写。完成该事项（在清单中、通过手机通知的“完成”按钮，或直接在[仪表盘卡片](../card-settings/#待办事项)上）即永久了结该提醒：一旦勾掉，上述所有渠道也都会跳过该事件，不会因之后的提前时间或手动重新运行而再次创建。

每个选项的完整说明，请参见蓝图自身的字段描述（从蓝图创建自动化时可见）。
