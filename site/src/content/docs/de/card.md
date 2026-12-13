---
title: "Die Karte"
description: "Die Karte hinzufügen, ihre Sprache, ihre Größe und die eigene Kalenderkarte von Home Assistant."
---

Annuals bringt seine eigene Lovelace-Karte mit (`custom:annuals-card`). Ein gesondertes Frontend-Paket musst du nicht installieren: Sie wird mit der Integration ausgeliefert und meldet sich automatisch selbst an.

Füge sie einem Dashboard auf dem üblichen Weg hinzu – suche in der Kartenauswahl nach „Annuals Card“ – oder füge sie **Nach Entität** hinzu. Wählst du dort den Sensor eines Annuals-Ereignisses, einen der eigenen Kalender von Annuals oder einen anderen Kalender, steht die Karte unter den Vorschlägen, bereits eingerichtet für das, was du gewählt hast.

Alles Weitere stellst du im visuellen Editor ein, ohne YAML: welche Ereignistypen erscheinen, das Zeitfenster, die Filter für VIP und Important, das Aussehen jedes Elements einer Zeile, wie vergangene, heutige und baldige Zeilen aussehen, und auf Wunsch ein Hintergrundbild oder eine Hintergrundfarbe. Hast du von einem Feiertag das tatsächliche *und* das nachgeholte Datum importiert, fasst **Nachgeholtes Datum bevorzugen** (Einstellungen → Ereignisse) das Paar zu einem Eintrag zusammen – der Zusatz „(observed)“ entfällt, und das Duplikat wird ausgeblendet.

Der eigene Oberflächentext der Karte (nicht die Entitäten und Formulare der Integration, die der Spracheinstellung deines Servers folgen) richtet sich nach **der Sprache deines persönlichen Profils** – **Sprache** auf deiner Profilseite (klicke auf deinen Namen unten in der Seitenleiste) – und ist in denselben 18 Sprachen verfügbar wie der Rest der Integration.

Um das für eine einzelne Karte zu übersteuern, stelle **Sprache** (Einstellungen → Allgemein) auf einen dieser 18 Sprachcodes: Die Karte liest sich dann für alle gleich, egal mit wessen Profil sie betrachtet wird – nützlich für ein Tablet an der Wand, ein gemeinsames Dashboard im Haushalt oder einfach eine Karte, die du in einer bestimmten Sprache haben willst. Das umfasst den eigenen Text der Karte und ihr Datums- und Zeitformat zusammen, damit beides nie in verschiedenen Sprachen steht. Bleibt es auf **Automatisch**, sehen alle weiterhin ihre eigene Sprache, genau wie zuvor. Der *Editor* der Karte bleibt immer in der Sprache deines eigenen Profils; wenn du eine Karte auf eine Sprache festlegst, die du nicht liest, sitzt du also nie in einem Formular fest, aus dem du nicht mehr herausfindest. Fehlt eine Sprache? Der Link **„Deine Sprache fehlt?“** direkt darunter öffnet dafür eine vorausgefüllte Anfrage.

**Text ohne Ereignisse** (Einstellungen → Allgemein) ist das, was die Karte anstelle der Liste schreibt, wenn sie nichts anzuzeigen hat. Leer gelassen bleibt es die eingebaute Formulierung, übersetzt in die Sprache, in der die Karte gelesen wird – genauso wie ein leerer **Kartentitel** den Standardtitel behält. Das Aussehen stellst du unter Layout → **Design** ein, in einem Block direkt unter Kartentitel: eine Farbe, eine Größe und die vier Stil-Schalter, wie bei jedem anderen Element. Beide Layouts greifen auf dieselbe Zeile zurück, deshalb ist der Block immer aufgeführt und richtet sich nicht nach den Zeilenspalten.

Eine Integration, sechs Wege, dieselben Ereignisse zu lesen – die Listenansicht, die Timeline, eine kompakte einzeilige Karte, die Minimal-Zeile, die verfolgten To-dos und eine Liste im Agenda-Stil:

![Sechs Lesarten derselben Ereignisse nebeneinander: die Liste mit ihrem Suchfeld, die Timeline, eine kompakte einzeilige Karte, die Minimal-Zeile, die verfolgten To-dos und eine Agenda, deren Kalendernavigation über einem Datumsblock pro Tag steht](../../../assets/docs/annuals-card-summary.png)

## Kartengröße

Die Größe einer Karte in einer Ansicht mit **Abschnitten** lässt sich ändern: Öffne ihren Editor und wähle den Tab **Layout**; ein Schieberegler stellt die Breite in Zwölfteln des Abschnitts ein, der andere die Höhe in Zeilen zu 56px. Die Karte nimmt genau das, was sie bekommt. Die Höhe folgt dem Inhalt, bis du eine Zeilenzahl festlegst – **Automatische Höhe** –, denn das ist diese Karte: eine Liste, so lang wie die Ereignisse darin. Ist sie niedriger festgelegt, als ihre Ereignisse brauchen, scrollt die Liste innerhalb der Höhe, die sie hat.

Das Minimum ist **eine Zeile** und im Listenlayout **sechs von zwölf Spalten**: Unter etwa 240px laufen die Zeilen über ihre eigene Breite hinaus, und Namen brechen um, bis die Karte doppelt so hoch ist. Die **Timeline** verlangt vier, denn sie ist eine einzelne horizontale Achse, die auch viel schmaler noch funktioniert.

![Eine hohe Listenkarte, nach fünf Ereignissen eingeklappt mit einem Pfeil darunter, eine Timeline-Karte und eine Karte von einer Zeile Höhe mit einem einzelnen Ereignis](../../../assets/docs/annuals-card-flexible-sizing.png)

**Rest einklappen** (Layout → **Listenansicht**) zeigt nur die ersten paar Ereignisse und legt den Rest hinter einen Pfeil; **Sichtbare Ereignisse** sagt, wie viele davor stehen – drei, solange du nichts anderes einstellst. Der Rest wird gar nicht erst aufgebaut, bis du den Pfeil antippst, eine lange Liste dahinter kostet also nichts. Der Pfeil sitzt unter der Liste statt in ihr und bleibt an seinem Platz, während die Liste darunter scrollt. Ihn anzutippen ist nur ein Blick, keine Einstellung: Es wird nie ins Dashboard geschrieben; klappst du eine Karte auf deinem Handy auf, klappt sie also nicht für alle anderen auf. Nur im Listenlayout – die [Timeline](../card-timeline/) hat unter der Achse bereits ihr eigenes **Details**.

**Minimal (eine Zeile, schmaler Rand)** steht im selben Tab direkt unter *Kompakt* und wird angeboten, solange Kompakt an ist. Es verringert den eigenen Rand der Karte von 16px auf 6px und den Abstand der Zeile von 6px auf 2px; genau damit passt eine einzelne Zeile in eine Karte von einer Rasterzeile Höhe – der übliche Rand allein nimmt mehr als die Hälfte davon, und eine Zeile mit Icon braucht 42px der 56. Die Zeile wird in der übrigen Höhe zentriert, statt an der Oberkante zu hängen. Beides ist für eine Karte mit **einem Ereignis** gedacht: Bei mehreren wird der Rest abgeschnitten oder muss gescrollt werden, genau wie zuvor.

## Native Kalenderkarte

Füge eine Karte **Kalender** hinzu, die auf eine oder mehrere der Entitäten `calendar.annuals_<type>` zeigt, um eine native Kalenderansicht zu bekommen:

![Die Kalender je Typ](../../../assets/docs/calendars.png)

**Die eigenen Entitäten `calendar.annuals_*` von Annuals funktionieren genau wie jeder andere Kalender in Home Assistant** – nimm sie in die native Kalenderkarte auf oder in jede andere eigene Karte, die Kalender-Entitäten unterstützt. **Oder dreh es um:** Verwende die eigene Dashboard-Karte von Annuals und hole deine *vorhandenen* Kalender (Google, CalDAV, Lokaler Kalender, ...) neben den Ereignissen von Annuals in dieselbe Karte – siehe [Externe Kalender](../card-settings/#externe-kalender).
