---
title: "Annuals-Einstellungen"
description: "Meilensteine, To-do-Listen, Import, Export und Entfernen, alles an einem Ort."
---

Eine Handvoll Werkzeuge, die für alle Ereignisse gelten – Schwellen für Meilensteine, Zuordnung von To-do-Listen, Import/Export im Ganzen, Übersetzungen von Feiertagsnamen und Entfernen im Ganzen –, liegt an einem Ort, getrennt vom einzelnen Ereignis: im **Hub-Eintrag „Annuals-Einstellungen“**, der bei der [ersten Einrichtung](../setup/) angelegt wird. Du findest ihn unter **Einstellungen → Geräte & Dienste → Annuals**; klicke dort auf **Konfigurieren**:

![Menü des Hubs Annuals-Einstellungen](../../../assets/docs/annuals-settings-summary.png)

## Annual-Einstellungen (automatische Meilensteine)

Neben der von Hand gesetzten Markierung **VIP Annual** ([Ereignis hinzufügen](../events/)) kann Annuals ein Ereignis anhand seiner kommenden Jubiläumszahl automatisch als **Important** markieren – z. B. einen 18., 30. oder 50. Geburtstag oder einen 25. Hochzeitstag. Das wird je Ereignistyp aus einer Liste von Jubiläumszahlen berechnet, die du unter **Annuals-Einstellungen → Konfigurieren → Annual-Einstellungen** bearbeitest.

Jeder Ereignistyp bekommt seine eigene, durch Kommas getrennte Liste von Jubiläumszahlen (z. B. `18,21,30,40,50,60,65,70,75,80,85,90,95,100` für Geburtstage), vorausgefüllt mit sinnvollen kulturell üblichen Werten – runde Zahlen und die traditionell „besonderen“ Geburtstage, 5-Jahres-Schritte bei Firmenjubiläen und so weiter. Ändere ein Feld, um seine Meilensteine zu ändern, oder leere es ganz, um die Erkennung als „Important“ für diesen Typ abzuschalten. Für Namenstage und frei wählbare Ereignisse gibt es keine kulturelle Konvention, deshalb sind sie standardmäßig leer (nie automatisch „Important“), solange du keine eigene Liste einträgst.

Sowohl `vip` als auch `important` stehen als Sensorattribute bereit (siehe [Angelegte Entitäten](../entities/)), und beide fließen in die Filter und Badges der [eigenen Dashboard-Karte](../card/) ein – VIP ist eine von Hand gesetzte, dauerhafte Markierung an einem Ereignis; Important ist automatisch und trifft nur in dem Jahr zu, in dem ein Meilenstein erreicht wird.

Dasselbe Formular endet mit einem Feld **To-do-Listen**, in dem du die `todo.*`-Listen wählst, deren noch offene Einträge ein Ereignis kennzeichnen sollen. Jeder Ereignissensor trägt dann ein Attribut `todo` (siehe [Angelegte Entitäten](../entities/)) – `true`, solange ihm mindestens ein offener Eintrag zugeordnet ist, sonst `false` –, sodass ein Template, eine Automation oder jede andere Karte auf „für dieses Ereignis ist noch etwas zu tun“ reagieren kann, ohne den Umweg über die Annuals-Karte. Ein Eintrag wird genauso zugeordnet, wie die [Dashboard-Karte](../card-settings/#to-dos) es macht: zuerst über sein Fälligkeitsdatum, dann danach, ob sein eigener Text das Ereignis nennt (vollständiger Name, Name, Typ, Jubiläumszahl); ein Eintrag, der gleich gut zu zwei Ereignissen passt, bleibt ohne Zuordnung. Das Attribut wird aktualisiert, sobald sich eine der gewählten Listen ändert, und noch einmal nach Mitternacht, wenn das nächste Datum jedes Ereignisses weiterrückt; lass das Feld leer, um die Funktion abzuschalten, dann ist `todo` einfach überall `false`.

Dieses Feld ist bewusst von der eigenen Option **To-dos** der Dashboard-Karte getrennt: Dieses hier arbeitet auf dem Server und gilt für alles, was den Sensor liest; das der Karte gilt je Karte und gibt ihr auch die Einträge selbst, die sie braucht, um das Abhaken anzubieten. Meist stehen beide auf denselben Listen, aber keines setzt das andere voraus.

## Ereignisse importieren

![Auswahl der Quelle für den Import von Ereignissen](../../../assets/docs/annuals-settings-import.png)

Wähle eine Quelle für den Import – praktisch, um eine ganze Kontaktliste, einen Kalender oder die Feiertage eines Landes auf einmal zu übernehmen, statt Ereignisse einzeln hinzuzufügen:

- **[CSV](../import-csv/)** – eine einfache Tabellendatei, eine Zeile pro Ereignis.
- **[ICS-Kalender](../import-calendar/#ics-kalender)** – ein exportierter „Geburtstags“-Kalender.
- **[vCard](../import-calendar/#vcard-datei-vcf)** – eine exportierte Kontaktkarte, entweder die Geburtstage oder alle anderen Termine des Kontakts (Jahrestage, ...).
- **[Feiertage](../holidays/)** – die gesetzlichen Feiertage eines ganzen Landes (und auf Wunsch eines Bundeslandes bzw. einer Provinz).
- **[Börsen](../stock-exchange/)** – die Tage, an denen eine Börse geschlossen ist, und die Tage, an denen sie früher schließt.

## Ereignisse als CSV exportieren

Erzeugt eine CSV mit jedem Ereignis, das du hinzugefügt oder aus einer CSV-, ICS- oder vCard-Datei importiert hast, bereit zum unveränderten Wiedereinlesen oder als Sicherung – siehe [Ereignisse exportieren](../export/).

## Ereignisse entfernen

Entfernt nur die Ereignisse, die eine bestimmte Quelle tatsächlich angelegt hat – **ICS-importiert**, **vCard-importiert**, **Feiertage** oder **Börsen** –, ohne von Hand hinzugefügte Ereignisse, per CSV importierte Ereignisse oder Ereignisse aus einer anderen Quelle anzufassen. Die Seite zum jeweiligen Import erklärt das Entfernen im Zusammenhang. Feiertage lassen sich gruppenweise nach Land/Region entfernen, mehrere zugleich, oder alle auf einmal.

## Alle Annuals-Daten löschen

Entfernt dauerhaft jeden Ereigniseintrag, die gemeinsamen Kalender und den Hub selbst – die gesamte Integration und alles, was sie angelegt hat. Bevor etwas gelöscht wird, musst du einen Warnhinweis bestätigen; rückgängig machen lässt sich das nicht.
