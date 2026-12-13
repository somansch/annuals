---
title: "Börsentage"
description: "Die Tage, an denen eine Börse geschlossen ist oder früher schließt."
---

Eine Börse schließt nicht an den gesetzlichen Feiertagen eines Landes, sie führt ihren eigenen Kalender. Die New York Stock Exchange handelt am Columbus Day und am Veterans Day, schließt aber am Karfreitag, und sie schließt früher – um 13 Uhr – am Tag nach Thanksgiving und an Heiligabend. Annuals importiert diese Tage als eigenen Ereignistyp, **Börse**: Es sind keine Feiertage, deshalb bekommen sie ihren eigenen Kalender (`calendar.annuals_market`), ihren eigenen Eintrag im Typfilter der Karte und ihre eigene Formulierung.

![Börsentage auf der Karte: New York geschlossen an Thanksgiving und geschlossen ab 13:00 Uhr am Tag danach und an Heiligabend, Sydney mit verkürztem Handel und London bis 12:30 Uhr an Heiligabend, und die Europäische Zentralbank geschlossen über Weihnachten und an Neujahr](../../../assets/docs/annuals-stock-exchange.png)

Wähle **„Ereignisse importieren“ → „Börsen“** und dann einen der Handelsplätze, für die die Bibliothek `holidays` einen Kalender hat – New York, Nasdaq, Chicago, Toronto, London, Frankfurt, Zürich, Tokio, Hongkong, Sydney und weitere, aufgeführt mit Namen und Börsencode (`New York Stock Exchange (XNYS)`). Wo es bei der Börse etwas zu wählen gibt, fragt der nächste Schritt, welche Arten von Tagen importiert werden und in welcher Sprache ihre Namen stehen. Angeboten werden nur die Arten, von denen die Börse in diesem Jahr Tage hat – Sydney führt zwar noch Tage ohne Abwicklung, hatte seit 2017 aber keinen mehr und bietet deshalb nur *Geschlossen* und *Verkürzter Handel* an:

| Art | Bedeutung |
|---|---|
| Geschlossen | Die Börse handelt nicht. |
| Verkürzter Handel | Die Börse handelt, schließt aber früher – ihre Daten sagen, wann, z. B. `Christmas Eve (markets close at 1:00pm)`. |
| Ohne Abwicklung | Die Börse handelt, aber an diesem Tag wird nichts abgewickelt (Buenos Aires). |

Ein Handelsplatz mit nur einer Art von Tag und einer Sprache – der TARGET-Kalender der Europäischen Zentralbank – überspringt diesen Schritt. Der letzte Schritt ist dieselbe Liste wie bei den Feiertagen: jeder Tag mit seinem nächsten Datum und einem Kontrollkästchen.

Jeder Tag heißt nach dem, was er für die Börse ist – `New York Stock Exchange closed`, `New York Stock Exchange closes at 1:00 PM`, `Australian Securities Exchange closes early`, wo ihre Daten keine Uhrzeit nennen –, in der Sprache, in der Home Assistant beim Import der Börse läuft. Der Feiertag, auf den er fällt, ist sein **Anlass**, und den zeigt die Karte dort, wo sonst ein Typ steht: *Thanksgiving Day*, *Christmas Eve*. So sagt eine Zeile, was passiert, auch wenn die Karte nur den Namen zeigt, und der Börsentag liest sich nie wie der Feiertag daneben. Wo ein Feiertag sein Land hat, steht der Code der Börse (`XNYS`). Die Sensoren heißen `sensor.annuals_market_<code>_<reason>` – `name` ist der Status, `reason` der Feiertag, `category` ist `public`, `half_day` oder `restricted_settlement`, und `country` enthält den Börsencode –, und der Kalender führt einen Tag als `New York Stock Exchange closed (Thanksgiving Day)`. **Ereignisse entfernen → Börsen** entfernt sie wieder, eine Börse nach der anderen oder alle auf einmal.
