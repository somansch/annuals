---
title: "Kalender oder Kontakte importieren"
description: "Ereignisse aus einem ICS-Kalender oder einer vCard-Datei übernehmen."
---

## ICS-Kalender

1. **Lade** die `.ics`-Datei hoch. Es werden nur ganztägige Einträge gelesen; Einträge mit Uhrzeit (die keine Geburtstage sind) werden automatisch übersprungen.
2. **Einstellungen** – drei, alle optional:
   - **Vor-/Nachname für alle Einträge vertauschen**, auf einmal, für einen Quellkalender, der den Nachnamen zuerst nennt.
   - **Das Jahr aus der Beschreibung des Eintrags verwenden statt das des Startdatums.** Viele exportierte „Geburtstags“-Kalender setzen jedes Ereignis auf ein festes Platzhalterjahr und verstecken das echte Geburtsjahr als Text in der Beschreibung, z. B. „born 1985“. Diese Option sucht dort nach einem plausiblen Jahr und verwendet es, wenn sie eines findet, sonst das Jahr des Startdatums.
   - **Ereignistyp**, als der importiert wird – standardmäßig Geburtstag.
3. **Prüfung** – jeder Eintrag, bei großen Kontaktlisten Seite für Seite, mit der vorgeschlagenen Aufteilung in Vor- und Nachname (getrennt am letzten Leerzeichen, z. B. „Anna Maria Miller“ → Vorname „Anna Maria“, Nachname „Miller“) und dem Geburtstag selbst, alles vorausgefüllt und bearbeitbar, dazu ein Kontrollkästchen, um Einträge auszulassen, die du nicht willst. Das Feld **Zurück zur vorherigen Seite** ganz oben führt zur vorherigen Seite zurück, oder von der ersten Seite zum Schritt Einstellungen, ohne dass etwas schon Eingegebenes verloren geht. Die Feldbeschriftungen auf dieser Seite werden unabhängig von deiner Spracheinstellung nur auf Englisch angezeigt.

Überschneiden sich Tag/Monat und Name eines Eintrags mit einem Ereignis, das du schon hast (vom selben Typ), wird er gleich in der Prüfung als mögliches Duplikat gekennzeichnet, mit dem Namen des bestehenden Eintrags – lass das Kästchen „Als neuen Eintrag anlegen“ leer, um diesen bestehenden Eintrag zu aktualisieren, statt einen zweiten anzulegen, oder hake es an, um beide nebeneinander zu haben.

Wie beim CSV-Import aktualisiert ein späterer erneuter Import desselben Kalenders genau passende Einträge an Ort und Stelle (über Typ + Tag/Monat + Name), statt Duplikate anzulegen – und alles, was in der Prüfung nicht aufgefallen ist, lässt sich danach jederzeit über **Konfigurieren** am jeweiligen Eintrag korrigieren, wie bei jedem von Hand hinzugefügten Ereignis.

## vCard-Datei (.vcf)

Suche den **Hub-Eintrag „Annuals-Einstellungen“**, klicke auf **Konfigurieren** und wähle **„Ereignisse importieren“ → „vCard“** – das öffnet zuerst die Wahl zwischen zwei Zweigen:

- **Geburtstage importieren** – der Assistent ist derselbe wie beim ICS-Import: hochladen, dann Einstellungen (Vor-/Nachname vertauschen, Ereignistyp wählen), dann die seitenweise Prüfung mit bearbeitbarem Namen und Datum, der Erkennung von Duplikaten, der Wahl „als neuen Eintrag anlegen oder bestehenden aktualisieren“ und dem Feld **Zurück zur vorherigen Seite**. Es werden nur Kontakte mit gesetztem Geburtstag gelesen – alles andere wird übersprungen.
- **Weitere Termine importieren (Jahrestage, ...)** – liest jeden Termin eines Kontakts *außer* dem Geburtstag: das Standardfeld „Jahrestag“ (Anniversary) und jeden individuell beschrifteten Termin, den deine Kontakte-App pro Kontakt erlaubt (z. B. „Anniversary“, „Other“ oder eine selbst eingetippte Beschriftung). Da das nicht alles Ereignisse derselben Art sind, gibt es vorab keinen einzelnen Ereignistyp zu wählen – der Schritt Einstellungen bietet nur das Vertauschen der Namen, und jeder Eintrag in der Prüfung bekommt seine eigene Typauswahl, vorbelegt mit Hochzeitstag für alles, was mit „Anniversary“ beschriftet ist, und sonst mit Frei wählbar (die erkannte Beschriftung steht neben jedem Eintrag, damit eine falsche Vermutung leicht zu sehen und zu korrigieren ist).

Führst du einen der beiden Zweige später für dieselben Kontakte/Termine erneut aus, werden genau passende Einträge an Ort und Stelle aktualisiert, wie beim ICS-/CSV-Import.
