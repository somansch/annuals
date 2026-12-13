---
title: "Überblick"
description: "Was Annuals macht und wofür es gut ist."
---

![Sechs Lesarten derselben Ereignisse nebeneinander: die Liste mit ihrem Suchfeld, die Timeline, eine kompakte einzeilige Karte, die Minimal-Zeile, die verfolgten To-dos und eine Agenda, deren Kalendernavigation über einem Datumsblock pro Tag steht](../../../assets/docs/annuals-card-summary.png)

Geburtstage, Feiertage, Jahrestage und andere jährliche Termine im Blick zu behalten heißt meist: entweder eine eigene App, an die du denken musst, oder ein Kalendereintrag, der nur „Annas Geburtstag“ sagt, ohne dir zu verraten, dass es dieses Jahr ihr 30. ist. Annuals bringt das stattdessen nach Home Assistant. So kann es auf deinem Dashboard stehen, deine vorhandenen Benachrichtigungs-Automationen speisen und die Frage „Wie viele Tage noch bis X, und das wievielte Mal ist es?“ beantworten, ohne dass du jedes Jahr etwas von Hand pflegen musst.

## Wofür es gut ist

- **Nie wieder einen Geburtstag oder Jahrestag verpassen** – lass dich am Morgen des Tages benachrichtigen oder eine Woche vor einem Meilenstein vorwarnen, mit deiner vorhandenen Benachrichtigung (mobile App, Alexa, Sprachausgabe, was immer du schon hast) oder mit dem mitgelieferten [Erinnerungs-Blueprint](blueprint/), der das ohne YAML für dich einrichtet.
- **Auf einen Blick wissen, das wievielte Mal es ist** – „Anna wird 30“ statt nur „Annas Geburtstag“, automatisch berechnet aus dem Jahr, das du einmal eingegeben hast.
- **Mehr als Geburtstage verfolgen** – Feiertage, Namenstage, Hochzeitstage, Todestage, Tiergeburtstage, Firmenjubiläen oder etwas frei Wählbares, jeweils mit eigenem Icon und Sammelkalender.
- **Die gesetzlichen Feiertage eines ganzen Landes importieren**, mit wenigen Klicks und nach Kategorien sortiert (gesetzlich, Banken, Schulferien, religiös, ...) – und genau die auswählen, die du willst.
- **Wissen, wann die Börse geschlossen ist** – importiere die Tage, an denen New York, London, Frankfurt, Tokio oder ein anderer Handelsplatz geschlossen ist oder früher schließt, als [Börsentage](stock-exchange/) mit eigenem Kalender: *New York Stock Exchange geschlossen ab 13:00* für den Tag nach Thanksgiving.
- **Die wichtigsten hervorheben** – markiere enge Familie als **VIP**, damit sie immer auffällt, und lass runde Meilensteine (18., 30., 50., ...) sich automatisch selbst als **Important** markieren, sowohl auf der mitgelieferten Dashboard-Karte als auch in deinen eigenen Automationen.
- **Eine ganze Kontaktliste auf einmal übernehmen**, per Import aus CSV, ICS-Kalender oder vCard, statt Einträge einzeln anzulegen.
- **Auf ein einzelnes Datum herunterzählen, das nicht wiederkommt** – ein gebuchter Urlaub, ein Termin, ein Lieferdatum – mit einem **einmaligen Ereignis**, das sich am Tag danach automatisch selbst aufräumt.
- **Sehen, was noch zu tun ist** – gib der Karte deine To-do-Listen, und jedes Ereignis mit einem offenen Eintrag bekommt ein Pin-Badge an seinem Icon, auf das du klicken kannst, um den Eintrag abzuhaken ([To-dos](card-settings/#to-dos)).
- **Alles an einem Ort sehen** – binde deine vorhandenen Kalender aus Home Assistant (Google, CalDAV, Lokaler Kalender, ...) neben den eigenen Ereignissen von Annuals in dieselbe Dashboard-Karte ein, als Zeilenliste, als kompakter einzeiliger Satz oder als horizontale Timeline.

## So funktioniert es

Annuals verfolgt jährlich wiederkehrende Ereignisse – Geburtstage, Feiertage, Jahrestage, Namenstage, Hochzeitstage, Todestage oder etwas frei Wählbares – und meldet für jedes, wie viele Tage es bis zum nächsten Mal noch sind und das wievielte Mal das sein wird (z. B. der 30. Geburtstag von jemandem).

Jedes Ereignis ist ein eigener Konfigurationseintrag, nach demselben Muster, das Home Assistant für Integrationen im „Helfer“-Stil verwendet (Generic Thermostat, Threshold, Derivative, ...). Um ein bestimmtes Ereignis später zu finden und zu bearbeiten, braucht es deshalb keine eigene Auswahl in dieser Integration – **Einstellungen → Geräte & Dienste** hat bereits ein Suchfeld, und ein Klick auf **Konfigurieren** an einem Eintrag öffnet das Formular dieses einen Ereignisses, vorausgefüllt und bereit zum Bearbeiten.

**Fragen, Feedback, oder willst du einfach sehen, was andere damit machen?** Diskutiere mit im [Thread der Home Assistant Community](https://community.home-assistant.io/t/annuals-more-than-just-a-birthday-tracker/1017120).
