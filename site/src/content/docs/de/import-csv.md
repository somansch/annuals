---
title: "CSV-Datei importieren"
description: "Die Spalten der Datei, ein erneuter Import und ein Import nach Zeitplan."
---

Suche den **Hub-Eintrag „Annuals-Einstellungen“** unter **Einstellungen → Geräte & Dienste → Annuals**, klicke auf **Konfigurieren** und wähle **„Ereignisse importieren“ → „CSV“**. Der Import ist praktisch, um eine ganze Kontaktliste auf einmal zu übernehmen, statt Ereignisse einzeln hinzuzufügen.

Die Datei braucht eine Kopfzeile mit diesen Spalten:

| Spalte | Pflicht | Beschreibung |
|---|---|---|
| `name` | Ja | Wessen Ereignis das ist. |
| `type` | Ja | Einer der internen englischen Schlüssel, Groß-/Kleinschreibung egal: `birthday`, `anniversary`, `name_day`, `wedding_anniversary`, `memorial`, `pet_birthday`, `work_anniversary`, `custom`, `one_time`. Immer Englisch, unabhängig von deiner Spracheinstellung – übersetzte Bezeichnungen werden hier nicht akzeptiert. |
| `day`, `month` | Ja | Das wiederkehrende Datum. |
| `year` | Nein, außer bei `one_time` | Leer lassen, wenn unbekannt – bei Zeilen mit `one_time` nicht erlaubt, siehe [Ereignis hinzufügen](../events/). |
| `icon` | Nein | Ein MDI-Icon-Name (z. B. `mdi:cake-variant`), der das Standard-Icon des Typs überschreibt. |
| `vip` | Nein | Akzeptiert `1`/`true`/`yes`/`y`/`x` (Groß-/Kleinschreibung egal), um das Ereignis als VIP zu markieren. Sonst leer lassen oder die Spalte weglassen. |
| `deceased` | Nein | Dieselben Werte wie `vip`, bei `birthday`, `name_day`, `pet_birthday` und `wedding_anniversary`: ein Tag einer verstorbenen Person – siehe [Tage von Verstorbenen](../special-days/#tage-von-verstorbenen). Bei jedem anderen Typ ohne Wirkung. |
| `last_name` | Nein | Getrennt von `name` geführt – siehe [Ereignis hinzufügen](../events/). |
| `end_date` | Nein | Nur Zeilen mit `one_time` – ein ISO-Datum `YYYY-MM-DD` nach dem eigenen Datum der Zeile, das daraus ein mehrtägiges Ereignis macht (siehe [Mehrtägige Ereignisse](../one-time/#mehrtägige-ereignisse)). |
| `nth`, `weekday` | Nein | Nur Zeilen mit `custom`, und nur beide zusammen – die Wiederholungsregel, beschrieben unter [Termine, die eine Regel sind, kein Tag](../events/#termine-die-eine-regel-sind-kein-tag). `nth` ist `1` bis `4`, oder `-1` für den letzten im Monat; `weekday` ist `0` für Montag bis `6` für Sonntag. `month` in der Zeile ist der Monat, für den die Regel gilt, und `day` wird dann nicht gelesen. |
| `person` | Nein | Nur die sieben jährlichen Typen – die ID einer Entität `person.*`, deren Bild für das Ereignis steht, siehe [Ereignis hinzufügen](../events/). |
| `interval`, `interval_unit` | Nein | Nur Zeilen mit `custom`, nur beide zusammen und nur mit einem `year` – das Wiederholungsintervall, beschrieben unter [Termine, die sich alle paar Monate oder Jahre wiederholen](../events/#termine-die-sich-alle-paar-monate-oder-jahre-wiederholen). `interval` ist eine ganze Zahl, `interval_unit` ist `months` oder `years`. |
| `time`, `end_time` | Nein | Nur Zeilen mit `one_time` – `HH:MM`, siehe [Eine Uhrzeit](../one-time/#eine-uhrzeit). `end_time` braucht eine `time` und muss bei einer eintägigen Zeile danach liegen. |
| `keep_after`, `keep_days` | Nein | Nur Zeilen mit `one_time` – `keep_after`, mit denselben Werten wie `vip`, behält das Ereignis, nachdem es vorbei ist, `keep_days` ist die Zahl der Tage, die es dann bleibt (leer: bis du es löschst), siehe [Ein Ereignis nach dem Termin behalten](../one-time/#ein-ereignis-nach-dem-termin-behalten). |

Behalte jede Spalte, auch wenn ein Wert leer ist – fehlt einer Zeile ein Komma am Ende, rutschen die folgenden Werte nach links. Hat eine Zeile eine Zelle zu viel, wird sie ohne diese gelesen. Die Zellen dürfen durch Kommas, Semikolons oder Tabulatoren getrennt sein – je nachdem, was die Kopfzeile verwendet –, sodass eine Datei aus einer Tabellenkalkulation, die Semikolons schreibt, so importiert wird, wie sie ist.

```csv
name,type,day,month,year,icon,vip,last_name,end_date,nth,weekday,person,interval,interval_unit,time,end_time,deceased,keep_after,keep_days
Anna,birthday,12,4,1988,,,Miller,,,,person.anna,,,,,,,
Max,pet_birthday,3,9,2020,mdi:dog,,,,,,,,,,,,,
Acme Corp,work_anniversary,1,7,2015,,,,,,,,,,,,,,
Test Custom,custom,1,1,,mdi:test-tube,1,,,,,,,,,,,,
Family Vacation,one_time,15,7,2026,mdi:airplane,,,2026-07-29,,,,,,,,,,
Mothers Day,custom,1,5,,mdi:flower,,,,2,6,,,,,,,,
Dentist,custom,10,3,2026,mdi:tooth,,,,,,,6,months,,,,,
Concert,one_time,20,9,2026,mdi:music,,,,,,,,,20:00,22:30,,,
Moved In,one_time,1,3,2026,mdi:home,,,,,,,,,,,,1,
```

Importierst du dieselbe CSV später noch einmal – z. B. eine zentral gepflegte Datei, die nach Zeitplan abgeglichen wird –, entstehen keine doppelten Ereignisse. Jede Zeile wird mit vorhandenen Einträgen über Typ + Tag/Monat + Name abgeglichen (nicht über Jahr oder last_name; korrigierst du also ein falsches Geburtsjahr oder ergänzt einen bisher fehlenden Nachnamen, passt sie weiterhin zur selben Person); ein Treffer aktualisiert die Daten dieses Ereignisses an Ort und Stelle, statt ein zweites anzulegen. Die eine Ausnahme ist eine Zeile, deren Nachname von dem abweicht, den der passende Eintrag bereits hat: Anna Miller und Anna Smith, beide am 3. Mai geboren, sind zwei Menschen und bleiben zwei Ereignisse. Das gilt nur für per CSV importierte Ereignisse – von Hand hinzugefügte Ereignisse werden von einem späteren Import nie angefasst oder abgeglichen.

Für geplante oder automatische Importe (statt dich jedes Mal durch die Oberfläche zu klicken) rufst du die Aktion **`annuals.import_csv`** auf, aus einer Automation, einem Skript oder unter Einstellungen → Werkzeuge → Aktionen. Dieselben Spalten, dasselbe Verhalten gegen Duplikate wie beim Import von Hand. Gib die CSV entweder als Text direkt an oder als Pfad auf dem Home-Assistant-Host:

**Import aus einem Dateipfad**

```yaml
action: annuals.import_csv
data:
  file_path: /config/annuals/contacts.csv
```

**Import aus direkt angegebenem Inhalt**

```yaml
action: annuals.import_csv
data:
  content: |
    name,type,day,month,year,icon,vip,last_name
    Anna,birthday,12,4,1988,,,Miller
```

`file_path` muss in einem Verzeichnis liegen, das unter `homeassistant: allowlist_external_dirs` in `configuration.yaml` aufgeführt ist. Kombiniere das mit einem **Zeit-Auslöser**, um eine zentral gepflegte CSV nach Zeitplan abzugleichen, ganz ohne erneutes Hochladen von Hand.
