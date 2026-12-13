---
title: "提醒藍圖"
description: "提前收到提醒，不必撰寫任何 YAML。"
---

隨附一個可直接使用的自動化[藍圖](https://github.com/somansch/annuals/blob/main/blueprints/automation/annuals/annual_reminders.yaml)，涵蓋常見的「提前提醒我」情境，不必自己撰寫任何 YAML：

[![開啟你的 Home Assistant，並顯示已預先填入特定藍圖的藍圖匯入對話框。](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fraw.githubusercontent.com%2Fsomansch%2Fannuals%2Fmain%2Fblueprints%2Fautomation%2Fannuals%2Fannual_reminders.yaml)

- **選擇**手動挑選的事件清單，或一種或多種所選類型的所有事件（例如所有生日和結婚紀念日），不需要逐一列出實體，新增事件時也不必更新自動化。
- **篩選（Filter）**：依 VIP 和／或重要篩選，各自可設為「必須是」（must be）或「必須不是」（must NOT be）；兩者都啟用時，可以選擇要同時符合（AND），或符合任一即可（OR）。
- **多日事件（Multi-day events）**：對於有結束日期的一次性事件（假期旅行、研討會），可以倒數到開始那天、結束那天，或兩者，各自使用相同的「提前天數」門檻。結束的提醒有自己的待辦事項，因此勾選「打包行李」不會連帶讓回家的提醒消失。
- **篩選假日（Holiday filters）**：依**類別**（國定、學校、銀行等）以及**連休的哪個部分**可以提醒來篩選，即開始、結束或個別的日子。篩選不適用的項目一律通過，因此*國定＋學校*搭配*連休的開始（Start of the break）*，會提醒每個國定假日，而學校假期只在開始的那天提醒，而不是四十五天每天都提醒。兩者都只是縮小範圍的篩選，與 VIP／重要的 AND-OR 邏輯無關。
- **多個提前時間**可以一次設定，例如 `7,1,0` 代表一週前、前一天和當天，每個都只通知一次，不會反覆催促。
- **通知到任何地方**，每種都有自己可收合的區段，可以自由混搭：
  - **行動應用程式通知（Mobile App Notify）**：透過 Companion App 推播到一台或多台裝置，每則都有可點選的「Done」按鈕；若事件設有人員，還會附上其照片（請見[新增事件](../events/)中的**人員**）。
  - **通知（Notifications）**：顯示在 Home Assistant 自己的通知鈴鐺中，和／或持續更新儀表板狀態輔助工具（`input_text`），供 Markdown／實體面板使用。
  - **文字轉語音播報（Text-to-Speech Announcement）**：透過任何 TTS 引擎在一台或多台媒體播放器上朗讀提醒；同一天有多個提醒時會依序播報，絕不重疊。
  - **自訂操作（Custom Actions）**：其他任何事都可以用一般的操作編輯器完成，例如電子郵件／SMTP、WhatsApp／Telegram／Signal／ntfy 等。
- **可自訂的文字**：通知標題與訊息都是可以編輯的範本，並提供事件名稱、類型、次數、剩餘天數等變數；事件類型和倒數用語（`{{ ev_type }}`、`{{ reminder_message }}`）已預先翻譯成 Home Assistant 所設定的語言。
- **選用的待辦清單追蹤（To-do Tracking）**：每個到期的提醒都會成為你所選待辦清單上的項目，以產生的通知標題作為文字；到期日／時間和描述會自動取自事件本身的日期和通知訊息，因此不需要另外填寫。完成它（從清單、透過行動通知的「Done」按鈕，或直接從[儀表板卡片](../card-settings/#待辦事項)）就會徹底了結該提醒：勾選完成後，上述所有管道也都會略過該事件，之後的提前時間或手動重新執行也不會再次建立它。

每個選項的完整細節，請見藍圖自己的欄位說明（用它建立自動化時會顯示）。
