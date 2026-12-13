---
title: "Farben und Animationen"
description: "Farben je Element, Ereignistyp und Status, und Icon-Animationen."
---

## Zeilenfarben

Von Haus aus sagt die Farbe einer Zeile, wie nah ihr Ereignis ist: Gewöhnliche Zeilen nehmen die Farbe **Akzent**, die von heute **Heute** und die nächsten Tage **Bald**. Alles Weitere ist eine Kette, in der jeder Schritt den davor übersteuert; du gehst also so weit, wie du willst, und hörst dann auf:

1. **Die eigenen Standards der Karte** – so wird eine unveränderte Karte gezeichnet.
2. **Design** – die Farbe jedes Elements einer Zeile (Layout → Design): der Block Icon, der Akzentbalken, der Name, der Typ, der Countdown und so weiter. Hier eingestellt, gilt sie für jede Zeile.
3. **Ereignistypen** – schalte **Zeilen nach Ereignistyp gestalten** ein (Layout → Design), und jeder Typ übersteuert Design für seine eigenen Zeilen.
4. **Ereignis-Status** – die Blöcke **Vergangene Ereignisse**, **Heute** und **Bald** (Layout → Hervorheben) übersteuern beides, für die Zeilen in diesem Status.

**Zeilen nach Ereignistyp gestalten** gibt jedem Ereignistyp – und jedem [eingebundenen Kalender](../card-settings/#externe-kalender), der zu seinem Kalender gehört statt zu einem gemeinsamen Typ – einen eigenen Block, eingeklappt auf die Zeile, die ihn nennt. Im Listenlayout enthält jeder Block vier Einstellungen, jede hinter ihrem eigenen Schalter – **Icon**, **Akzentbalken** und **Ganze Zeile** stehen am Anfang des Blocks, jeweils mit einem **i**, das sagt, was sie färben, und jeweils mit der eigenen Farbzeile, die direkt darunter erscheint –, sodass der Block so kurz bleibt wie das, was du tatsächlich verwendest:

| Einstellung | Färbt |
| --- | --- |
| **Farbe der ganzen Zeile** | den Text, das Icon und den Akzentbalken der Zeile zusammen |
| **Farbe des Akzentbalkens** | nur die Spalte [Akzentbalken](../card-list/#zeilenspalten) – aufgeführt, solange diese Spalte verwendet wird |
| **Farbe des Icons** | nur das vordere Icon der Zeile |
| **Icon-Animation** | die Icons dieses Typs – Pulsieren, Hüpfen, Wackeln, Drehen oder Blinken |

Das Timeline-Layout hat keine Zeile zum Einfärben und keinen Balken; seine Blöcke enthalten deshalb **Farbe des Eintragstexts** (der Satz in der Kopfzeile und die Zeile des Ereignisses in der Details-Liste), **Farbe des Icons** (der Punkt und die Zeichen in Kopfzeile und Details-Liste) und dieselbe **Icon-Animation**.

Jedes Farbfeld ist standardmäßig leer, das heißt „die eigene Farbe dieses Typs“ – die, in der die Timeline seine Punkte zeichnet –, und das Farbmuster jedes Feldes zeigt eine Vorschau dieser Farbe; eine unveränderte Zeile zeigt also schon, wie sie gezeichnet wird. Jeder eingebundene Kalender beginnt mit der Farbe, die Home Assistant selbst für diese Kalender-Entität speichert, sodass sich zwei Kalender unterscheiden, bevor irgendetwas eingestellt ist.

**Ereignis-Status** (Layout → Hervorheben) hat das letzte Wort. Drei Blöcke – **Vergangene Ereignisse**, **Heute**, **Bald** – jeweils mit **Hintergrundfarbe** (eine Tönung über die ganze Zeile), **Farbe des gesamten Texts**, **Farbe des Akzentbalkens**, **Farbe des Icons** und **Icon-Animation**. Jede der letzten vier hat einen einfachen Ein/Aus-Schalter: Ist er aus, klappt die Einstellung weg, und die Zeile nimmt, was vorher galt – die Farbe des Ereignistyps, wo *Zeilen nach Ereignistyp gestalten* an ist, sonst den Standard aus Design. Heute und Bald beginnen mit übersteuerten Farben, deshalb fallen sie auf; Vergangene Ereignisse übersteuert nichts, und kein Status beginnt mit einer Animation, denn jede Animation beginnt bei *Keine*, und ein offenes Feld, das nichts ändert, ist nur eine Zeile im Weg. Die Timeline bekommt dieselben Blöcke, ohne *Hintergrundfarbe* und *Farbe des Akzentbalkens* – sie hat beides nicht.

## Icon-Animationen

Ein Icon kann eine sich wiederholende Animation tragen – **Pulsieren**, **Hüpfen**, **Wackeln**, **Drehen** oder **Blinken** –, und sie folgt derselben Kette wie die Farben; du kannst also eine für die ganze Karte setzen und sie dann dort übersteuern, wo es darauf ankommt:

1. **Layout → Design → Icon → Animation** setzt eine Animation für jedes Icon der Karte.
2. Jeder **Ereignistyp** kann sie in seiner eigenen Zeile *Icon-Animation* unter [Zeilen nach Ereignistyp gestalten](#zeilenfarben) übersteuern – ebenso jeder [eingebundene Kalender](../card-settings/#externe-kalender), in derselben Zeile.
3. Jeder **Ereignis-Status** kann beides übersteuern, in seiner eigenen Zeile *Icon-Animation* unter Layout → Hervorheben.

Alle drei gelten im Listen- und im Timeline-Layout gleichermaßen. Jeder Schritt beginnt bei *Keine*, nichts bewegt sich also, bevor du es willst – praktisch, damit heutige oder kommende Ereignisse auf einen Blick auffallen:

![Pulsierende Icon-Animation an einem kommenden Feiertag](/annuals/docs/holiday_small_animated.gif)

## Beispiel

Alles, was die Karte zeichnet, lässt sich in ihrem Editor einstellen, Element für Element: die Farben von Name, Typ, Badge, Datum und Icon einer Zeile, ihre Schriftgrößen und ihre Stile fett/kursiv/unterstrichen/groß, die Tönungen für Vergangenes, Heute und Bald, der eigene Hintergrund der Karte, aus welchen Spalten eine Zeile besteht und in welcher Reihenfolge, und dasselbe noch einmal für die Timeline, die Agenda und die Minimal-Zeile. Kein YAML, kein card-mod, kein CSS – und was eine Karte nicht festlegt, folgt deinem Home-Assistant-Theme, eine unveränderte Karte fügt sich also von selbst ein.

![Fünf Lesarten, komplett im Editor umgestaltet – eine Liste, eine Agenda, eine Minimal-Zeile, eine Timeline und eine kompakte Zeile, jede mit eigenen Farben, Schriften, Badges und Hervorhebungen – mit animierten Ereignis-Icons](/annuals/docs/annuals-card-presets-custom.gif)

Fünf Lesarten, dieselben Ereignisse, nichts gemeinsam außer den Daten. Um ein ganzes Dashboard auf einmal zu gestalten statt Karte für Karte, gibt es jede dieser Einstellungen auch als [CSS-Variable](../card-css/).
