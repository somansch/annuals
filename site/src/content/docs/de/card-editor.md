---
title: "Der visuelle Editor"
description: "Wie der Editor aufgebaut ist und warum er nur einen Teil von sich zeigt."
---

![Visueller Editor der Annuals-Karte](../../../assets/docs/annuals-card-editor.png)

Der Editor ist in zwei Bereiche geteilt. **Einstellungen** enthält, was die Karte zeigt – **Allgemein** (Titel, Sprache, Datumsformat), **Ereignisse** (welche Typen dabei sind, Feiertage, To-dos, externe Kalender) und **Zeitraum** (Tage im Voraus, Tage in der Vergangenheit, die Schwelle für „Bald“). **Layout** enthält, wie sie aussieht – **Allgemein** (Liste oder Timeline und die Ereignisfilter), **Listenansicht** (die Zeilenspalten, Trenner, Aktionen beim Antippen), **Timeline**, **Design** (ein Block pro Element: seine Farbe, seine Schrift, sein Stil), **Hervorheben** (Badges und die Farben je Status) und **Kartenhintergrund**.

Das sind viele Einstellungen, und ein Formular, das sie alle auf einmal aufführt, wäre nicht zu gebrauchen. Deshalb zeigt der Editor nur, was deine Karte tatsächlich verwenden kann, und sonst nichts. In den Tabs **Design** und **Hervorheben** ist außerdem jeder Block auf eine einzige Zeile eingeklappt: Der Tab führt auf, was sich einstellen lässt, und ein Klick auf eine Zeile öffnet sie – Farbe und Schrift eines Elements in Design, die Farben eines Ereignistyps oder eines eingebundenen Kalenders weiter unten im selben Tab, Icon und Farben eines Badges oder die eigenen Farben eines Status in Hervorheben. Öffnest du einen, schließt sich der vorige. Die Schalter auf so einer Zeile bleiben Schalter; ein Badge schaltest du also weiterhin in der Zeile ein, die es nennt, und legst dort fest, wo es sitzt. Ein Bedienelement erscheint, wenn eines von beidem zutrifft:

- **Die Daten sind vorhanden.** Die Einstellungen für Uhrzeit, Ort und Beschreibung warten, bis ein [externer Kalender](../card-settings/#externe-kalender) eingebunden ist; Filter und Badge für To-dos warten auf eine [To-do-Liste](../card-settings/#to-dos); die Feiertagseinstellungen warten, bis Feiertage unter den gewählten Ereignistypen sind, und jeder Ereignistyp bekommt nur dann seinen eigenen Block, solange er gewählt ist.
- **Die Funktion ist eingeschaltet.** Ein Farbfeld erscheint, sobald sein eigener Schalter an ist; der Block des Akzentbalkens erscheint, sobald diese Spalte in der Zeile ist; die drei Zeilen des Datumsblocks erscheinen mit der Spalte Datumsblock; jede Einstellung nur für die Liste verschwindet im Timeline-Layout und umgekehrt; und der ganze Bereich Timeline schrumpft auf einen einzeiligen Hinweis, solange die Karte im Listenlayout ist.

Zwei Regeln verhindern, dass dabei etwas verschwindet, das du noch brauchst. **Alles, was du tatsächlich eingestellt hast, bleibt sichtbar**, auch wenn seine Quelle wegfällt – entfernst du eine To-do-Liste, sind deine To-do-Einstellungen noch da, bereit für die nächste. Und ein `{placeholder}` in einer [Spalte „Freier Text“](../card-list/#zeilenspalten) zählt als Verwendung dieses Feldes; `{name} turns {occurrence}` hält also die Einträge für Name und Jubiläum in Design sichtbar.

Jede Zeile trägt ein **„i“** mit einem Satz dazu, was sie bewirkt, sodass du nichts allein aus der Beschriftung erraten musst.

## Wo du was findest

| Stelle im Editor | Beschrieben unter |
| --- | --- |
| Einstellungen → **Allgemein** | Kartentitel, ein Abschnitt **Schaltflächen** für [das + sowie Stift und Papierkorb der Zeile](../card-navigation/#ereignisse-über-die-karte-hinzufügen-bearbeiten-und-löschen), dann **Text und Format**: die [Zeile „keine Ereignisse“](../card/), [Datumsformat](../card-settings/#datumsformat), Sprache und Countdown |
| Einstellungen → **Ereignisse** | [Feiertage aus mehreren Orten](../card-settings/#feiertage-aus-mehreren-orten), [To-dos](../card-settings/#to-dos), [Externe Kalender](../card-settings/#externe-kalender) |
| Einstellungen → **Zeitraum** | [**Vorbei ist vorbei**](../card-settings/#was-vorbei-ist), Tage im Voraus, Tage in der Vergangenheit und die Schwelle für „Bald“ – ein Schalter und drei einfache Zahlenfelder; mit eingeschalteter [Kalendernavigation](../card-navigation/#kalendernavigation) bestimmen sie die Liste, mit der die Karte öffnet, und ein angeblätterter Zeitraum beachtet nur die Schwelle |
| Layout → **Allgemein** | Der Layout-Umschalter und die Filter für VIP / Important / offene To-dos |
| Layout → **Listenansicht** | [Kalendernavigation](../card-navigation/#kalendernavigation), [Zeilenspalten](../card-list/#zeilenspalten), [Tages-, Wochen- und Monatstrenner](../card-list/#tages--wochen--und-monatstrenner), [Verhalten beim Klicken oder Antippen einer Zeile](../card-list/#verhalten-beim-klicken-oder-antippen-einer-zeile) sowie das Einklappen und *Minimal* unter [Kartengröße](../card/#kartengröße) |
| Layout → **Timeline** | [Timeline-Layout](../card-timeline/) |
| Layout → **Design** und **Hervorheben** | [Zeilenfarben](../card-design/#zeilenfarben), [Icon-Animationen](../card-design/#icon-animationen) – und darüber Farbe und Schrift jedes einzelnen Elements, dazu ein Block **Schaltflächen** für [Größe, Icon und Farbe der drei Schaltflächen](../card-navigation/#ereignisse-über-die-karte-hinzufügen-bearbeiten-und-löschen) |
| Layout → **Kartenhintergrund** | Eine Farbe, ein Bild, seine Größenanpassung und seine Deckkraft, alles hinter einem Schalter |
