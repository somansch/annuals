---
title: "Entitäten"
description: "Der Sensor jedes Ereignisses, die Kalender und alle ihre Attribute."
---

Jedes Ereignis, das du hinzufügst, ist ein eigener Konfigurationseintrag mit dem Titel `<Type>: <Name>` (z. B. „Geburtstag: Anna“), sodass die Seite der Integration nach Typ gruppiert und sucht. Der einzelne **Hub-Eintrag „Annuals-Einstellungen“**, der bei der ersten Einrichtung angelegt wird, besitzt die gemeinsamen Kalender je Typ (und alle künftigen ereignisübergreifenden Entitäten). Er hat keine eigenen Ereignisfelder außer den Werkzeugen, die unter [Annuals-Einstellungen](../settings/) aufgeführt sind; lösche ihn nicht von Hand, außer du entfernst die ganze Integration.

| Entität | Beschreibung |
|---|---|
| `sensor.annuals_<type>_<name>` | Einer pro Ereignis. Der Zustand ist die Zahl der Tage bis zum nächsten Mal (negativ bei einem einmaligen Ereignis, das [nach dem Termin behalten](../one-time/#ein-ereignis-nach-dem-termin-behalten) wird); der Anzeigename ist der übersetzte Ereignisname mit dem Typ davor (z. B. „Geburtstag Anna“). Das `<type>` in der Entitäts-ID verhindert, dass zwei Ereignisse mit demselben Namen (z. B. ein Geburtstag und ein Hochzeitstag) kollidieren, und gilt für jeden Typ, auch „Frei wählbar“. |
| `calendar.annuals_<type>` | Einer pro *Ereignistyp* (insgesamt elf, mit Feiertag und Börse), im Plural benannt (z. B. „Geburtstage“); er sammelt jedes Ereignis dieses Typs über alle deine Einträge – öffne ihn im eingebauten Kalender-Dashboard. |

Attribute am Sensor jedes Ereignisses:

| Attribut | Beschreibung |
|---|---|
| `state` | Tage bis zum nächsten Mal. |
| `type` | Einer von `birthday`, `anniversary`, `name_day`, `wedding_anniversary`, `memorial`, `pet_birthday`, `work_anniversary`, `custom`, `one_time`, `holiday`, `market` (siehe [Börsentage](../stock-exchange/)). |
| `type_label` | Der Typ von oben, übersetzt in die eingestellte Serversprache von Home Assistant (z. B. „Birthday“/„Geburtstag“) – praktisch, um Sätze zu bauen, ohne eigene Bezeichnungen je Typ fest einzutragen. |
| `name` | Der reine Name, wie eingegeben (z. B. „Anna“), ohne den Typ, der im Anzeigenamen der Entität davorsteht – praktisch, um Sätze auf einem Dashboard zu bauen. |
| `last_name` | Das Feld **Nachname**, wie eingegeben, oder eine leere Zeichenkette, wenn nicht gesetzt. Bei `holiday`-Ereignissen immer eine leere Zeichenkette. |
| `full_name` | `name` + `last_name` (z. B. „Anna Miller“), oder nur `name`, wenn kein Nachname gesetzt ist. Bei `holiday`-Ereignissen immer gleich `name`. |
| `next_date` | Datum (ISO-Format) des nächsten Mals – bei `one_time`-Ereignissen ihr festes, nicht wiederkehrendes Datum, praktisch für eine Countdown-Anzeige. |
| `previous_date` | Nur bei `holiday`- und `market`-Ereignissen – Datum (ISO-Format) des letzten Mals vor heute, `null` vor dem ersten. Davon aus zählt das Fenster **Tage in der Vergangenheit** der Karte zurück, denn ein beweglicher Feiertag lag vor einem Jahr nicht auf dem Tag dieses Jahres. |
| `occurrence_number` | Das wievielte Mal das nächste Datum sein wird (z. B. `30` für einen 30. Geburtstag) – `null`, wenn kein Jahr eingegeben wurde. Bei `holiday`- und `one_time`-Ereignissen immer `null`, weil beide nicht so wiederkehren, dass eine „Jubiläumszahl“ passen würde. |
| `reminder_message` | Eine fertige, übersetzte Countdown-Formulierung für `state`, z. B. „in 7 Tagen“, „Morgen“ oder „Heute“ – in derselben Sprache wie `type_label`. |
| `day`, `month`, `year` | Das Datum des Ereignisses, wie eingegeben (`year` ist `null`, wenn unbekannt – bei `one_time`-Ereignissen immer gesetzt, siehe [Ereignis hinzufügen](../events/)). Gilt nicht für `holiday`-Ereignisse – siehe dafür `next_date`, denn das Datum eines gesetzlichen Feiertags verschiebt sich je nach Jahr. Bei einem `custom`-Ereignis mit Wiederholungsregel ist `day` der Tag, auf den es zurückfallen würde, nicht der, auf dem es liegt – wohin es tatsächlich fällt, steht in `next_date`. |
| `weekday`, `nth` | Nur bei `custom`-Ereignissen mit Wiederholungsregel (siehe [Termine, die eine Regel sind, kein Tag](../events/#termine-die-eine-regel-sind-kein-tag)) – `weekday` ist `0` für Montag bis `6` für Sonntag, `nth` ist `1` bis `4` oder `-1` für den letzten im Monat. Beide fehlen bei jedem Ereignis ohne Regel, ihr bloßes Vorhandensein heißt also „dieses Datum ist eine Regel“. |
| `interval`, `interval_unit` | Nur bei `custom`-Ereignissen mit Wiederholungsintervall (siehe [Termine, die sich alle paar Monate oder Jahre wiederholen](../events/#termine-die-sich-alle-paar-monate-oder-jahre-wiederholen)) – die Zahl und `months` oder `years`. `occurrence_number` zählt dann die Schritte ab dem gespeicherten Datum. |
| `person`, `entity_picture` | Nur bei Ereignissen mit einer **Person** – die ID der Entität `person.*` und das Bild dieser Person als eigenes Bild des Sensors. |
| `time`, `end_time` | Nur bei `one_time`-Ereignissen mit Uhrzeit – `HH:MM`, siehe [Eine Uhrzeit](../one-time/#eine-uhrzeit). |
| `todo` | `true`, wenn diesem Ereignis gerade ein noch offener Eintrag auf einer der unter [Annual-Einstellungen](../settings/#annual-einstellungen-automatische-meilensteine) gewählten To-do-Listen zugeordnet ist, sonst `false` (und immer `false`, solange keine Liste gewählt ist). |
| `vip` | `true`, wenn die Markierung **VIP Annual** an diesem Ereignis gesetzt ist, sonst `false`. |
| `deceased` | `true` bei einem Geburtstag, Namenstag, Tiergeburtstag oder Hochzeitstag, der als **Verstorben** markiert ist, `false` bei allem anderen – siehe [Tage von Verstorbenen](../special-days/#tage-von-verstorbenen). Die `reminder_message` lautet dann *Wäre heute gewesen*. |
| `important` | `true`, wenn die kommende Jubiläumszahl einem der Meilensteine dieses Typs in den [Annual-Einstellungen](../settings/#annual-einstellungen-automatische-meilensteine) entspricht, sonst `false` (immer `false`, wenn kein Jahr eingegeben wurde, weil es dann keine Jubiläumszahl zu prüfen gibt – aus demselben Grund immer `false` bei `one_time`-Ereignissen). |
| `category`, `country`, `subdivision`, `holiday_key` | Nur bei `holiday`- und `market`-Ereignissen – die Kategorie des importierten Feiertags (siehe [Gesetzliche Feiertage importieren](../holidays/)), der Ländercode (bei einem `market`-Ereignis ein Börsencode wie `XNYS`), der Regionscode (leer, wenn keine Region gewählt wurde) und sein fester Identitätsschlüssel (z. B. „New Year's Day“), über den das tatsächliche und das nachgeholte Gegenstück einander zugeordnet werden. `null`/nicht vorhanden bei jedem anderen Typ. |
| `observed` | Nur bei `holiday`-Ereignissen – `true`, wenn diese Entität das nachgeholte (wegen eines Wochenendes verschobene) Datum des Feiertags verfolgt statt des tatsächlichen, siehe [Gesetzliche Feiertage importieren](../holidays/). `false`/nicht vorhanden bei jedem anderen Typ. |
| `end_date`, `days_until_end`, `duration_days`, `in_progress`, `reminder_message_end` | Nur bei mehrtägigen einmaligen Ereignissen (siehe [Mehrtägige Ereignisse](../one-time/#mehrtägige-ereignisse)) – der letzte Tag als ISO-Datum, der Countdown bis dahin, wie viele Tage das Ereignis umfasst, ob es gerade läuft, und die übersetzte Countdown-Formulierung für das Ende. Alle fehlen bei eintägigen Ereignissen und bei jedem anderen Typ. |
| `days_since` | Nur bei einmaligen Ereignissen, die [nach dem Termin behalten](../one-time/#ein-ereignis-nach-dem-termin-behalten) werden, und erst, wenn sie vorbei sind – die Tage seit dem letzten Tag des Ereignisses. Fehlt überall sonst. |
| `break_part` | Nur bei `holiday`-Ereignissen – welcher Teil mehrtägiger Ferien diese Entität ist: `start`, `end` oder `day` (siehe [Schulferien](../holidays/#schulferien-und-andere-mehrtägige-ferien)). `null` bei eintägigen Feiertagen und bei jedem anderen Typ, deshalb lässt ein Filter danach sie in Ruhe. |

Attribute an jedem Kalender je Typ (die üblichen Attribute einer Kalender-Entität in Home Assistant, bezogen auf das Ereignis dieses Typs, das gerade läuft oder als nächstes kommt):

| Attribut | Beschreibung |
|---|---|
| `state` | `on`, wenn heute in eines der Ereignisse dieses Typs fällt (den ganzen Tag, oder bei einem einmaligen Ereignis mit [Uhrzeit](../one-time/#eine-uhrzeit) für dessen eigene Zeitspanne), sonst `off`. |
| `message` | Die Zusammenfassung des Ereignisses im Kalender, z. B. „Anna - Geburtstag (26)“ (bei frei wählbaren und einmaligen Ereignissen nur der Name, denn den Typ oder eine Jubiläumszahl zu wiederholen, die immer `null` ist, wäre überflüssig). |
| `all_day` | `true`, außer bei einem einmaligen Ereignis mit Uhrzeit. |
| `start_time`, `end_time` | Das Datum des Ereignisses, formatiert als `YYYY-MM-DD HH:MM:SS` (Beginn um Mitternacht, Ende um die nächste Mitternacht – oder die eigenen Zeiten bei einem einmaligen Ereignis mit Uhrzeit). |
| `location`, `description` | Immer leer – derzeit nicht gefüllt. |
