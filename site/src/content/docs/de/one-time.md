---
title: "Einmalige Ereignisse"
description: "Ein Countdown zu einem einzelnen Datum: über mehrere Tage, mit Uhrzeit, und auf den eigenen Karten von Home Assistant."
---

Ein einmaliges Ereignis ist ein einzelnes Datum, das nicht wiederkommt: eine gebuchte Reise, ein Termin, eine Lieferung. Es braucht ein Jahr, hat keine Jubiläumszahl und wird um Mitternacht gelöscht, nachdem es vorbei ist – außer du [behältst es](#ein-ereignis-nach-dem-termin-behalten).

## Mehrtägige Ereignisse

Ein einmaliges Ereignis kann ein **Enddatum** haben – das macht aus einem einzelnen Datum eine Urlaubsreise, eine Konferenz oder einen Krankenhausaufenthalt. Lass es leer, und nichts ändert sich; fülle es aus, und das Ereignis läuft von seinem Startdatum bis einschließlich zu diesem Tag. Das Bildschirmfoto unter [Schulferien und andere mehrtägige Ferien](../holidays/#schulferien-und-andere-mehrtägige-ferien) zeigt eines: eine Reise, aufgeführt als Beginn und Ende, neben einem einfachen eintägigen einmaligen Ereignis, das gar keinen Zusatz trägt.

Was sich ändert, sobald es eines hat:

- Der Countdown zählt weiterhin bis zum **Beginn** herunter und **bleibt dann bei 0**, solange das Ereignis läuft, statt ins Negative zu gehen. `in_progress` unterscheidet die beiden Fälle.
- Weitere Attribute kommen dazu: `end_date`, `days_until_end`, `duration_days`, `in_progress` und `reminder_message_end` (die übersetzte Countdown-Formulierung für das *Ende*, z. B. „in 3 Tagen“). Bei eintägigen Ereignissen fehlen sie; was sie ausliest, kann ihr Vorhandensein also als „dieses geht über mehrere Tage“ werten.
- Das Ereignis wird **nach seinem letzten Tag entfernt**, nicht nach dem ersten – ein zweiwöchiger Urlaub bleibt die ganzen zwei Wochen auf dem Dashboard.
- In der **Kalender-Entität** ist es ein einziges ganztägiges Ereignis über den ganzen Zeitraum, statt eines einzelnen Tages am Anfang.
- Die **[Dashboard-Karte](../card/)** kann es mit seinem ersten Tag, seinem letzten Tag, beiden oder einer Zeile pro Tag aufführen – Ereignisse → *Mehrtägige Ereignisse*. Dieselbe Einstellung gilt für einen mehrtägigen Eintrag aus einem [eingebundenen Kalender](../card-settings/#externe-kalender), sie erscheint also, sobald eine der beiden Quellen einen liefern kann. Jede Zeile sagt, welcher Teil sie ist – `Vacation (start)`, `(end)`, `(day 3)`, in der Sprache, in der die Karte gelesen wird –, sodass sie sich nicht mit einer gewöhnlichen eintägigen Zeile verwechseln lässt. Jede Zeile zählt ab dem Tag, um den es in ihr geht, und unterliegt damit den Einstellungen der Karte für vergangene Ereignisse: Am fünften von vierzehn Tagen beginnt die tageweise Liste beim fünften Tag, und die Zeile für den *ersten Tag* ist weg, außer die Karte zeigt vergangene Ereignisse. Eine Karte mit *Nur der erste Tag* führt eine Reise deshalb nicht mehr auf, sobald sie begonnen hat – *Erster und letzter Tag* behält sie über ihre Endzeile, *Jeder Tag* über den laufenden Tag.
- Der **[Erinnerungs-Blueprint](../blueprint/)** kann bis zum Beginn, bis zum Ende oder bis zu beidem herunterzählen, jeweils mit denselben Werten für die „Tage vorher“ – Mehrtägige Ereignisse (Multi-day events) → *Erinnern an (Remind about)*. Ist die To-do-Verfolgung an, werden Abreise und Rückkehr zu zwei getrennten Einträgen statt zu einem, den beides abhaken könnte.

Die Spalte **end_date** ist auch in der [Ereignis-CSV](../export/) dabei, als ISO-Datum `YYYY-MM-DD`. Eine CSV aus der Zeit davor wird unverändert importiert.

## Eine Uhrzeit

Ein einmaliges Ereignis kann eine **Uhrzeit** bekommen – das Konzert um 20:00, der Flug um 06:15 – und auf Wunsch eine **Endzeit**. Der Countdown ändert sich nicht: Der Sensor zählt weiterhin Tage, und `in 5 days` bleibt `in 5 days`. Was sich ändert, ist, wo das Ereignis eine Uhrzeit zeigen kann:

- Die **Kalender-Entität** führt es als Eintrag mit Uhrzeit statt als ganztägigen, von der Uhrzeit bis zur Endzeit – oder eine Stunde lang, wo kein Ende angegeben ist, was jede Kalender-App bei einem Termin annimmt. Bei einem [mehrtägigen Ereignis](#mehrtägige-ereignisse) liegt die Uhrzeit auf dem ersten Tag und die Endzeit auf dem letzten; ohne Endzeit läuft es bis zum Ende dieses letzten Tages.
- Die **[Dashboard-Karte](../card/)** zeigt sie so, wie sie die Uhrzeit eines [eingebundenen Kalenders](../card-settings/#externe-kalender) zeigt: *20:00–22:30* in der Typ-Zelle, sobald **Uhrzeit** unter [Zeilenspalten](../card-list/#zeilenspalten) an ist, und im Platzhalter `{time}`. Ereignisse mit Uhrzeit sortieren sich innerhalb eines Tages nach ihrer Uhrzeit, hinter den ganztägigen.
- Der Sensor trägt `time` und `end_time` als Attribute und die [CSV](../import-csv/) zwei Spalten mit denselben Namen.

Eine Endzeit braucht eine Startzeit und muss bei einem eintägigen Ereignis danach liegen; bei einem mehrtägigen gehört sie zum letzten Tag, dort ist also jede Uhrzeit in Ordnung.

## Ein Ereignis nach dem Termin behalten

Schalte **Nach dem Termin behalten** ein, und das Ereignis wird nicht gelöscht, wenn es vorbei ist. Es zählt dann in die andere Richtung: die Tage seitdem. Das ist, was eine „Tage seit“-Karte braucht – der Tag des Einzugs, der Tag, an dem du mit dem Rauchen aufgehört hast.

![Die zwei Felder im Formular eines einmaligen Ereignisses: der Schalter Nach dem Termin behalten und Tage behalten](../../../assets/docs/one-time-keep-event.png)

- **Tage behalten** sagt, wie lange es bleibt: So viele Tage nach seinem Ende wird das Ereignis gelöscht. Leer gelassen bleibt es, bis du es selbst löschst. Die Zahl gilt nur, solange der Schalter an ist.
- Der Sensor zählt über null hinaus weiter: `-1` am Tag danach, `-2` am Tag darauf. Dieselbe Zahl ohne das Minus ist das Attribut `days_since`, das es erst gibt, wenn das Ereignis vorbei ist. `reminder_message` lautet „Gestern“ und „vor 12 Tagen“.
- Ein [mehrtägiges Ereignis](#mehrtägige-ereignisse) zählt ab seinem **letzten** Tag, und auch die Tage zum Behalten zählen ab dort.
- Die **[Dashboard-Karte](../card/)** führt es als vergangenes Ereignis – *vor 12 Tagen* –, solange es behalten wird, was auch immer *Tage in der Vergangenheit* an der Karte sagt. Ein mehrtägiges Ereignis ist dann eine Zeile, an seinem letzten Tag.
- Die **Kalender-Entität** behält es an seinem Datum, wie jeden vergangenen Eintrag.
- Der **[Erinnerungs-Blueprint](../blueprint/)** erinnert nicht daran: Seine „Tage vorher“ treffen nie auf eine negative Zahl.
- Die [CSV](../import-csv/) führt beides als die Spalten `keep_after` und `keep_days`.

![Die Karte führt vier behaltene einmalige Ereignisse als vergangene Zeilen, von gestern bis vor 3 Jahren, über den Ereignissen, die noch kommen](../../../assets/docs/one-time-keep-event-card.png)

Das Ereignis darf beim Anlegen schon in der Vergangenheit liegen. Eine Markdown-Karte, die von ihm aus hochzählt:

```yaml
type: markdown
content: >
  {% set event = 'sensor.annuals_one_time_moved_in' %}

  ## {{ state_attr(event, 'full_name') }}

  {% set days = state_attr(event, 'days_since') %}
  {% if days is none %}
  Not yet - {{ states(event) }} days to go
  {% else %}
  **{{ days }} days** since {{ state_attr(event, 'next_date') }}
  {% endif %}
```

## Auf den eigenen Karten von Home Assistant

![Ein Badge, eine Kachel-Karte und eine Markdown-Karte, die alle denselben Countdown eines einmaligen Ereignisses zeigen](../../../assets/docs/one-time-examples.png)

Der Sensor eines einmaligen Ereignisses (`state` = verbleibende Tage, dazu die Attribute `full_name` und `next_date`) funktioniert mit den eingebauten Karten von Home Assistant – ganz ohne eigene Karte. Drei Wege, ihn anzuzeigen, vom kleinsten zum flexibelsten:

- **Badge/Chip** (oben in einer Ansicht oder in einer Überschrift-Karte) – **Einstellungen** (Stift-Icon) → **Badge hinzufügen** → den Sensor des Ereignisses wählen. Zeigt Icon, Name und „X Tage“ als kleine Pille.
- **Kachel-Karte** – füge eine Karte hinzu und wähle den Sensor; die vorgeschlagene Kachel-Karte zeigt dasselbe als kleine eigenständige Karte.
- **Markdown-Karte** – für einen ganzen Satz, der sich anpasst, während der Countdown auf null zugeht (z. B. „Noch 3 Tage“ → „Morgen geht es los!“ → „Heute ist der Tag! 🎉“):

```yaml
type: markdown
content: >
  ## 🌴 {{ state_attr('sensor.annuals_one_time_vacation', 'full_name') }}

  {% set days = states('sensor.annuals_one_time_vacation') | int(0) %}
  {% if days == 0 %}
  **Today's the day!** 🎉
  {% elif days == 1 %}
  Starts **tomorrow**!
  {% else %}
  Still **{{ days }} days** to go
  {% endif %}

  📅 {{ state_attr('sensor.annuals_one_time_vacation', 'next_date') }}
```

Ersetze `sensor.annuals_one_time_vacation` durch die Entitäts-ID deines eigenen einmaligen Ereignisses, um jedes dieser Beispiele unverändert zu übernehmen.
