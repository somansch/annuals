---
title: "Besondere Tage"
description: "Schaltjahre und die Tage von Verstorbenen."
---

## Schaltjahre

Die Integration berücksichtigt Schaltjahre (29. Februar), wenn sie die Tage bis zum nächsten Jahrestag berechnet.

Wenn dein Geburtstag auf den 29. Februar fällt, wird er richtig berechnet und rutscht nicht auf den 1. März – stattdessen fällt er in Jahren ohne Schalttag auf den 28. Februar.

Konkret:
- Schaltjahr (z. B. 2028): Das Ereignis fällt genau auf den 29. Februar.
- Kein Schaltjahr (2025, 2026, 2027, 2029, …): Das Ereignis fällt auf den 28. Februar.

Das ist eine bewusste Entscheidung: Sie stellt sicher, dass es das Ereignis jedes Jahr gibt (nicht nur alle vier Jahre), und `occurrence_number` (z. B. „wird 30“) zählt weiterhin richtig, denn sie wird einfach als Zieljahr - Geburtsjahr berechnet, unabhängig vom genauen Tag.

## Tage von Verstorbenen

Ein Geburtstag bleibt oft bestehen, nachdem die Person gestorben ist – um sich an den Tag zu erinnern, nicht um zu lesen, dass jemand „heute 90 wird“. Das Formular für jährliche Ereignisse hat dafür den Schalter **Verstorben**, bei Geburtstagen, Namenstagen, Tiergeburtstagen und Hochzeitstagen. Beim Hinzufügen eines Ereignisses ist der Schalter bei jedem Typ zu sehen, weil der Typ im selben Formular gewählt wird und ein Formular ein Feld nicht abhängig vom Wert eines anderen ausblenden kann; bei den übrigen Typen bleibt er ohne Wirkung, und das Formular sagt das auch. Beim Bearbeiten steht der Typ fest, und der Schalter ist nur bei diesen vier vorhanden. Das Ereignis bleibt, mit seinem Jahr und seiner Jubiläumszahl, und drei Dinge ändern sich:

- Der Sensor trägt `deceased: true`, sodass ein Template oder eine Automation einen solchen Tag erkennen kann, ohne jemanden beim Namen zu nennen – `selectattr('attributes.deceased', 'equalto', false)` behält die Lebenden.
- Seine `reminder_message` lautet *Wäre heute gewesen* / *Wäre in 7 Tagen gewesen* statt *Heute* / *in 7 Tagen*, in der Sprache des Servers – und genau das sagt auch die Benachrichtigung des mitgelieferten Erinnerungs-Blueprints.
- Die Karte formuliert den Timeline-Satz als *Annas 90. Geburtstag wäre heute gewesen*, und die Zeile ist standardmäßig gedämpft; **Ereignisse Verstorbener** unter Layout → Allgemein stellt sie auf gedämpft, ausgeblendet oder wie jedes andere Ereignis. **Nur Verstorbene** neben den Filtern für VIP und Important schränkt die Karte auf diese Tage ein – eine eigene Karte für Gedenktage.

Die Markierung wird nie aus einem Todestag erschlossen: Der Sterbetag ist oft unbekannt, und ein Name ist keine Identität. CSV-Import und -Export führen sie als Spalte `deceased`.

![Die Karte im Timeline-Layout: als Satz über der Achse, dass morgen Matthews 95. Geburtstag gewesen wäre, und in der Liste darunter dieser und Coopers 5. Tiergeburtstag gedämpft zwischen den anderen Ereignissen, beide mit „wäre gewesen“ formuliert](../../../assets/docs/annuals-card-deceased.png)
