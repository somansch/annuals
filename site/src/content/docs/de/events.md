---
title: "Ereignis hinzufügen"
description: "Die Arten von Ereignissen, ihre Felder, und Termine, die einer Regel oder einem Intervall folgen."
---

Klicke unter **Einstellungen → Geräte & Dienste** auf die Kachel der Integration **„Annuals“**, um die Liste der vorhandenen Einträge zu öffnen, und dann auf **Eintrag hinzufügen** – einmal pro Ereignis. (**Integration hinzufügen** durchläufst du nur einmal, bei der [Einrichtung](../setup/); jedes weitere Ereignis fügst du über die Kachel „Annuals“ hinzu.)

Der erste Schritt fragt, **um welche Art von Ereignis es geht**, denn davon hängt ab, was das Formular danach abfragen muss:

| | Art | Umfasst |
|---|---|---|
| 🎂 | **Ein jährliches Ereignis für jemanden** | Geburtstag, Jahrestag, Namenstag, Hochzeitstag, Todestag, Tiergeburtstag, Firmenjubiläum |
| ⏳ | **Ein einmaliges Ereignis** | Einmaliges Ereignis – ein einzelnes Datum, das automatisch gelöscht wird, sobald es vorbei ist, außer du behältst es |
| 🗓️ | **Ein frei wählbares Ereignis** | Frei wählbar – dein eigener jährlicher Termin, an einem Tag oder nach einer [Regel](#termine-die-eine-regel-sind-kein-tag) |

Jede Art bekommt dann ein Formular mit nur ihren eigenen Feldern, statt eines einzigen Formulars mit allen Feldern und Beschriftungen, die erklären, für welche Typen sie nicht gelten. Wenn du ein Ereignis später bearbeitest, entfällt dieser Schritt: Das Ereignis hat seine Art bereits, also öffnet **Konfigurieren** direkt sein Formular.

![Der erste Schritt beim Hinzufügen eines Ereignisses, mit der Wahl zwischen einem jährlichen Ereignis für jemanden, einem einmaligen Ereignis und einem frei wählbaren Ereignis](../../../assets/docs/annuals-add-event.png)

| Feld | Beschreibung |
|---|---|
| **Name** | Wessen Ereignis das ist (z. B. „Anna“). Wird zum Titel des Eintrags und zum Namen der Entität (zusammen mit dem Nachnamen, falls gesetzt). |
| **Nachname** | Optional, bei Feiertagen nicht vorhanden. Damit bleiben Vor- und Nachname getrennt – z. B. nur der Vorname für eine kompakte Karte und anderswo der vollständige Name. Steht in den Sensorattributen `last_name` und `full_name` (Vor- + Nachname, oder nur der Vorname, wenn kein Nachname gesetzt ist) sowie in der [eigenen Dashboard-Karte](../card/) als Platzhalter `{last_name}`/`{full_name}` und als eigene Spaltentypen bereit. |
| **Person** | Optional, nur bei den sieben jährlichen Typen. Eine Person in Home Assistant, deren Bild für dieses Ereignis steht: Der Sensor trägt es als `entity_picture`, die [Dashboard-Karte](../card/) zeichnet es anstelle des Icons, und der [Erinnerungs-Blueprint](../blueprint/) hängt es an die Push-Benachrichtigung an. Ein neues Foto bei der Person ist auch hier ein neues Foto. |
| **Ereignistyp** | Die Typen, die diese Art umfasst – jeder bekommt ein passendes Icon und seinen eigenen Sammelkalender. Einmalig und Frei wählbar umfassen jeweils nur einen Typ, deshalb sagt ihre Auswahlliste, welcher es ist, statt eine Wahl anzubieten. Aus demselben Grund lässt sich ein Ereignis nicht von einer Art in eine andere ändern; lösche es und füge es neu hinzu. |
| **Tag** / **Monat** | Das wiederkehrende Datum. Bewusst getrennte Felder statt einer Datumsauswahl – mit der müsstest du dich Monat für Monat bis zu einem Geburtsjahr wie 1970 zurückklicken. Ein **frei wählbares** Ereignis kann statt eines Tages eine Regel bekommen – *der erste Sonntag im September* –, siehe [Termine, die eine Regel sind, kein Tag](#termine-die-eine-regel-sind-kein-tag) weiter unten. |
| **Jahr** | Tippe es direkt ein (ganz ohne Datumsauswahl). Optional bei einem jährlichen oder frei wählbaren Ereignis – lass es leer, wenn es unbekannt ist; dann wird das Attribut `occurrence_number` ausgeblendet, weil es sich ohne Startjahr nicht berechnen lässt. Pflicht bei einem **einmaligen Ereignis**, das ein genaues Datum ist und kein unbekanntes Jahr haben kann. |
| **Enddatum** | **Nur bei einmaligen Ereignissen**, optional – siehe [Mehrtägige Ereignisse](../one-time/#mehrtägige-ereignisse). |
| **Uhrzeit** / **Endzeit** | **Nur bei einmaligen Ereignissen**, optional – siehe [Eine Uhrzeit](../one-time/#eine-uhrzeit). |
| **Nach dem Termin behalten** / **Tage behalten** | **Nur bei einmaligen Ereignissen**, optional – siehe [Ein Ereignis nach dem Termin behalten](../one-time/#ein-ereignis-nach-dem-termin-behalten). |
| **Wiederholt sich am** / **…Wochentag des Monats** | **Nur bei frei wählbaren Ereignissen**, optional, beide zusammen – siehe [Termine, die eine Regel sind, kein Tag](#termine-die-eine-regel-sind-kein-tag). |
| **Wiederholt sich alle** / **…Monate oder Jahre** | **Nur bei frei wählbaren Ereignissen**, optional, beide zusammen – siehe [Termine, die sich alle paar Monate oder Jahre wiederholen](#termine-die-sich-alle-paar-monate-oder-jahre-wiederholen). |
| **Icon überschreiben** | Optional. Die eigene Icon-Auswahl von Home Assistant. Leer lassen, um das Standard-Icon des Typs zu verwenden. |
| **VIP Annual** | Optional, standardmäßig aus. Markiert dieses eine Ereignis als VIP – unabhängig von Typ und Jubiläumszahl, z. B. der Geburtstag eines nahen Familienmitglieds, der immer auffallen soll. Eine reine Anzeige-Markierung: Die [eigene Dashboard-Karte](../card/) kann nur VIPs anzeigen und ihnen ein eigenes Badge geben. |
| **Verstorben** | Optional, standardmäßig aus, für Geburtstage, Namenstage, Tiergeburtstage und Hochzeitstage: Die Person ist verstorben. Der Tag bleibt und wird markiert – der Sensor trägt `deceased: true`, seine Erinnerung lautet *Wäre heute gewesen*, und die Karte sagt, was der Tag gewesen wäre. Siehe [Tage von Verstorbenen](../special-days/#tage-von-verstorbenen). |

| Typ | Standard-Icon |
|---|---|
| Geburtstag | `mdi:cake-variant` |
| Jahrestag | `mdi:calendar-star` |
| Namenstag | `mdi:calendar-account` |
| Hochzeitstag | `mdi:ring` |
| Todestag | `mdi:candle` |
| Tiergeburtstag | `mdi:paw` |
| Firmenjubiläum | `mdi:briefcase` |
| Frei wählbar | `mdi:calendar-heart` |
| Einmaliges Ereignis | `mdi:timer-sand` |

Ein **einmaliges Ereignis** unterscheidet sich von allen anderen Typen: Es kehrt nie wieder, deshalb ist sein Jahr Pflicht (nicht optional), und es gibt für es weder eine Jubiläumszahl noch einen Meilenstein in den Annual-Einstellungen. Ist sein Datum vorbei, wird es um die folgende Mitternacht automatisch gelöscht – du musst nichts von Hand aufräumen. Es ist für ein einzelnes Datum gedacht, auf das du herunterzählen willst, z. B. ein gebuchter Familienurlaub, der danach keinen Grund mehr hat, stehen zu bleiben. Wo es einen gibt – ein Datum, ab dem die Tage gezählt werden –, schalte [Nach dem Termin behalten](../one-time/#ein-ereignis-nach-dem-termin-behalten) ein.

Zwei weitere Typen, **Feiertag** und **Börse**, werden in diesem Formular nicht angeboten – ein Feiertag hat keinen eigenen festen Tag/Monat/Jahr (das Datum eines gesetzlichen Feiertags verschiebt sich je nach Land und Jahr), deshalb entsteht er nur über [Gesetzliche Feiertage importieren](../holidays/) und der Tag einer Börse über [deren eigenen Import](../stock-exchange/).

Um ein Ereignis später zu bearbeiten oder zu entfernen, suche seinen Eintrag unter **Einstellungen → Geräte & Dienste → Annuals** und verwende **Konfigurieren** (bearbeiten) oder das Menü „⋮“ (löschen).

Wie du viele Ereignisse auf einmal statt einzeln hinzufügst, steht unter [Annuals-Einstellungen](../settings/).

## Termine, die eine Regel sind, kein Tag

Manche Termine sind kein festes Datum. Der Muttertag ist der zweite Sonntag im Mai, also in einem Jahr der 10. Mai und im nächsten der 9. Mai; der Vatertag in Australien ist der erste Sonntag im September. Solche Tage sind eher Gedenk- und Aktionstage als gesetzliche Feiertage, deshalb kennt die Datenbank hinter [Gesetzliche Feiertage importieren](../holidays/) sie meist nicht – und ein fester Tag und Monat wäre in einem Jahr richtig und in jedem anderen falsch.

Deshalb kann ein **frei wählbares** Ereignis statt eines Tages eine Regel bekommen. Sein Formular hat dafür zwei weitere Felder: **Wiederholt sich am** (*Ersten*, *Zweiten*, *Dritten*, *Vierten* oder *Letzten*) und **…Wochentag des Monats**. Zusammen mit dem **Monat** darüber ist das die ganze Regel. Lass beide leer – so öffnet sich das Formular –, und das Ereignis behält den einfachen Tag und Monat, den du eingegeben hast, genau wie zuvor.

Die beiden Felder stehen im Formular des frei wählbaren Ereignisses und in keinem anderen; genau das ist der Gewinn daran, zuerst die Art des Ereignisses zu wählen. Jeder andere Typ ist der eigene Tag einer bestimmten Person: Ein Geburtstag fällt auf den Tag, an dem er stattfand, nicht auf den zweiten Sonntag von irgendetwas.

| Anlass | Regel |
|---|---|
| Muttertag (USA und die meisten Länder) | Zweiter Sonntag im Mai |
| Vatertag (USA, Vereinigtes Königreich, Kanada) | Dritter Sonntag im Juni |
| Vatertag (Australien, Neuseeland) | Erster Sonntag im September |
| Friendship Day (USA) | Erster Sonntag im August |
| Sweetest Day (USA) | Dritter Samstag im Oktober |

Ein paar Hinweise zu den Grenzfällen:

- **Die beiden Felder gehören zusammen.** Nur eines zu setzen wird abgelehnt, statt halb angewendet zu werden, damit ein Ereignis nie auf einem Datum landet, das niemand gewählt hat.
- **Das Feld Tag wird nicht gelesen, solange eine Regel gesetzt ist** – es bleibt genau so stehen, wie du es eingegeben hast; entfernst du die Regel, liegt das Ereignis wieder auf diesem Datum.
- **Es gibt kein *Fünften*.** Zwei von drei Monaten haben keinen fünften Sonntag, die Wahl würde also in den meisten Jahren stillschweigend nichts ergeben. ***Letzten*** ist das, was damit eigentlich gemeint ist, und eine eigenständige Regel: *letzter Montag im Mai* ist in manchen Jahren der vierte Montag und in anderen der fünfte.
- **Der Valentinstag gehört nicht dazu**, obwohl er so aussieht – er ist jedes Jahr am 14. Februar. Füge ihn wie bisher als frei wählbares Ereignis mit Tag und Monat hinzu.
- **Zwei Formen kann eine solche Regel nicht ausdrücken**: ein Datum, das von einem anderen aus gezählt wird (der Black Friday ist der Tag nach Thanksgiving; der Wahltag in den USA ist der Dienstag nach dem ersten Montag im November), und alles, was an Ostern hängt, das sich nach einer eigenen Berechnung verschiebt. Beides braucht weiterhin jedes Jahr ein festes Datum oder einen eigenen Kalender.
- **Feiertage, die in der Feiertagsdatenbank *stehen*, sind nicht betroffen.** Thanksgiving, Memorial Day und die übrigen werden ohnehin schon für jedes Jahr richtig bestimmt – importiere sie wie gewohnt, nichts von hier gilt für sie.

Der Sensor meldet in `next_date`, wohin die Regel gefallen ist, wie bei jedem Ereignis, und trägt die Regel selbst in den Attributen `weekday` (Montag = 0) und `nth` (`-1` für den letzten). Ein Ereignis ohne Regel hat keines von beiden und bleibt in jeder Hinsicht unverändert.

## Termine, die sich alle paar Monate oder Jahre wiederholen

Nicht alles, worauf sich ein Countdown lohnt, kommt einmal im Jahr. Der Zahnarzt will dich alle sechs Monate sehen, die Fahrzeugprüfung steht alle zwei Jahre an, ein Reisepass alle zehn – und ein Ereignis nach Art eines Geburtstags, das sich jedes Jahr an seinem Tag wiederholt, kann das nicht ausdrücken. Deshalb kann ein **frei wählbares** Ereignis stattdessen ein Intervall bekommen: **Wiederholt sich alle** mit einer Zahl und **…Monate oder Jahre** daneben. Zusammen mit Tag, Monat und Jahr darüber ist das die ganze Regel – *ab dem 10. März 2026, alle 6 Monate* –, und das Ereignis fällt auf den 10. September 2026, den 10. März 2027 und so weiter. Der Tag des Monats bleibt erhalten und wird auf den letzten Tag zurückgezogen, wenn ein Monat keinen 31. hat.

Was daraus folgt:

- **Das Jahr wird gebraucht.** Ein Intervall zählt ab dem gespeicherten Datum, und ein Datum ohne Jahr bietet keinen Startpunkt – das Formular sagt das, statt zu raten.
- **Die Jubiläumszahl zählt Schritte**, nicht Jahre: Das gespeicherte Datum ist 0, ein Intervall später ist 1. Das Badge auf der Karte und `occurrence_number` am Sensor zeigen beide diesen Wert, und die [Meilensteine](../settings/#annual-einstellungen-automatische-meilensteine) für Frei wählbar gelten für ihn wie für jede andere Zahl.
- **Nicht zusammen mit einer Regel.** *Alle 6 Monate* und *der erste Sonntag des Monats* sind zwei verschiedene Formen der Wiederholung; das Formular lehnt beides zugleich ab.
- **Der Kalender führt jeden Schritt im Zeitraum auf** – ein halbjährliches Ereignis zweimal im Jahr, ein fünfjährliches meist gar nicht –, und die [Kalendernavigation](../card-navigation/#kalendernavigation) der [Dashboard-Karte](../card/) macht beim Blättern durch die Monate dasselbe.
- **Die CSV enthält es** in zwei Spalten, `interval` und `interval_unit` – siehe [Ereignisse aus einer CSV-Datei importieren](../import-csv/).

Der Sensor meldet `interval` und `interval_unit` als Attribute; bei jedem Ereignis ohne Intervall fehlen sie. Bleiben beide Felder leer, liegt das Ereignis einmal im Jahr auf seinem Tag, genau wie zuvor.
