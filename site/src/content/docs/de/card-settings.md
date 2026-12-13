---
title: "Was die Karte zeigt"
description: "Datumsformat, Countdown, Feiertage aus mehreren Orten, To-dos und externe Kalender."
---

## Datumsformat

**Datumsformat** (Einstellungen → Allgemein) bestimmt, wie die [Datums-Spalte](../card-list/#zeilenspalten) das Datum eines Ereignisses schreibt. Acht Optionen, in der Auswahlliste jeweils als echtes Datum statt mit einem Namen aufgeführt, sodass du am Ergebnis auswählst:

| Option | en-US | de |
|---|---|---|
| Kurz (Standard) | Aug 11 | 11. Aug. |
| Kurz, mit Jahr, wenn nötig | Aug 11 / Aug 11, 2027 | 11. Aug. / 11. Aug. 2027 |
| Kurz mit Wochentag | Wed, Aug 11 | Mi., 11. Aug. |
| Numerisch | 8/11 | 11.8. |
| Numerisch mit Jahr | 8/11/2027 | 11.8.2027 |
| Lang | August 11, 2027 | 11. August 2027 |
| Nur Wochentag | Wednesday | Mittwoch |
| Vollständig | Wed, Aug 11, 2027 | Mi., 11. Aug. 2027 |

Reihenfolge von Tag und Monat, Trennzeichen und Schreibweise der Monate stammen aus den Sprachdaten des Browsers, jede der 18 Sprachen bekommt also ihre eigenen Konventionen, ohne dass du etwas einstellst. Die zweite Option ergänzt das Jahr nur bei Daten außerhalb des laufenden Jahres – praktisch auf einer Karte mit jährlich wiederkehrenden Ereignissen, wo das Jahr überflüssig ist, bis auf den einen Eintrag, bei dem es das nicht ist (ein [einmaliges Ereignis](../one-time/#auf-den-eigenen-karten-von-home-assistant) in zwei Jahren oder ein Ereignis, das gerade über den Jahreswechsel gerutscht ist).

Dieselbe Einstellung gilt für den Platzhalter `{date}` in [Spalten „Freier Text“](../card-list/#zeilenspalten) und für **Datum anzeigen** im [Timeline-Layout](../card-timeline/), sodass sich eine Karte einheitlich liest. Das vollständige Datum, das ein Tipp auf einen Countdown zeigt, ist bewusst davon ausgenommen: Es soll den Tag eindeutig ausschreiben, egal worauf die Spalten eingestellt sind.

**„Heute“ schreiben** (direkt darunter) bestimmt, ob die Datums-Spalte am Tag des Ereignisses „Heute“ statt des Datums schreibt. Standardmäßig an; schalte es aus für eine Karte, die sich als reine Datumsliste lesen soll.

## Countdown in Wochen und Monaten

**Countdown** (Einstellungen → Allgemein) bestimmt, wie ein Abstand in Tagen geschrieben wird. **Wochen, Monate und Jahre**, der Standard, behält die Tage für alles, was näher als zwei Wochen liegt – *heute*, *morgen*, *in 9 Tagen* –, und rundet ab da auf die Einheit, die sich natürlich liest: *in 2 Wochen* bei 14 Tagen, *in 8 Wochen* bei 55, *in 2 Monaten* bei 60, *in 2 Jahren* bei 730. **Tage** ist durchgehend *in 47 Tagen* und *vor 120 Tagen*, so wie es jede Karte geschrieben hat, bevor es diese Einstellung gab. Die Formulierung kommt vom Browser, in der Sprache der Karte; *za 3 tygodnie* zählt Wochen also so, wie es das Polnische tut, ohne dass die Karte wissen muss, wie das geht. Das gilt überall, wo die Karte zählt: in der Spalte Countdown, im Platzhalter `{when}` und im Satz der [Timeline](../card-timeline/).

## Feiertage aus mehreren Orten

Sobald eine Karte Feiertage aus mehr als einem Land oder einer Region enthält, bestimmen drei Einstellungen im Tab Einstellungen → Ereignisse, wie sich das liest.

**Länderübergreifend gleiche Feiertage zusammenfassen** macht aus einem Feiertag, der an mehreren Orten begangen wird, eine einzige Zeile und nennt die Orte hinter dem Namen. **Regionsformat** schreibt eine Region als `US (California)` statt als `US (CA)`; das Land bleibt in jedem Fall ein Code.

![Feiertage aus fünf US-Bundesstaaten auf einer Karte, gemeinsame Feiertage in einer Zeile zusammengefasst](../../../assets/docs/annuals-card-holiday-joined-2.png)

Landesweite Feiertage zeigen nur das Land (`US`), denn dort gelten sie; eine zusammengefasste Zeile führt jeden Ort auf, aus dem sie stammt (`US (Hawaii) · US (Illinois)`).

**Länder und Regionen** beschränkt die Karte auf einen Teil dessen, was du importiert hast. Sind alle gewählt, wird nicht gefiltert; ein später importiertes Land erscheint also, ohne dass du die Einstellung noch einmal anfassen musst. Beachte, dass landesweite Feiertage keine Region tragen: Wählst du nur `US (California)`, siehst du die eigenen Feiertage Kaliforniens ohne die bundesweiten – nimm `US` dazu, um diese zurückzuholen.

### Wenn nicht zusammengefasst wird

Zusammengefasst wird nach dem **Namen**; zwei Orte, die denselben Tag verschieden nennen, bleiben also getrennt – `Day After Thanksgiving` und `Friday After Thanksgiving` im Bildschirmfoto oben sind derselbe Freitag. Genau dafür gibt es [Name und Übersetzungen](../holidays/#feiertagsnamen-in-deiner-sprache): Benenne einen so um, dass er zum anderen passt, und beim nächsten Zeichnen werden sie zusammengefasst.

Über Länder hinweg ist das eher die Regel als die Ausnahme, weil die Bibliothek `holidays` die Namen jedes Landes in dessen eigenen Sprachen führt – und es gibt keinen Grund, warum ein spanischer oder französischer Kalender auch ins Deutsche übersetzt sein sollte. Importiere den 15. August aus Bayern, dem Saarland, Spanien, Frankreich und Italien, und du bekommst `Mariä Himmelfahrt`, `Asunción de la Virgen`, `Assomption` und `Ferragosto`: ein Feiertag, fünf Einträge und vier verschiedene Namen, zusammengefasst werden also nur die beiden deutschen.

Gib den drei nichtdeutschen einmal den deutschen Namen, und alle zusammen werden zu einer Zeile:

![Ein Feiertag, der an fünf Orten in vier Ländern begangen wird, in einer einzigen Zeile zusammengefasst](../../../assets/docs/annuals-card-holiday-joined.png)

Derselbe Kniff hilft bei einem Land, dessen Sprache die Bibliothek gar nicht abdeckt: Egal unter welchem Namen es importiert wurde, du kannst ihm in jeder der 18 Sprachen einen Namen geben, und die Karte verwendet den, der zu ihrer eigenen Einstellung Sprache passt.

## To-dos

Einstellungen → Ereignisse → **To-dos** gibt der Karte eine oder mehrere deiner vorhandenen `todo.*`-Listen. Jedes Ereignis, zu dem dort noch ein Eintrag offen ist, bekommt ein kleines Pin-Badge an seinem Icon – eine Erinnerung, dass dafür noch etwas zu tun ist, genau dort, wo du ohnehin hinschaust:

![Pin-Badges für To-dos im Listen- und im Timeline-Layout](../../../assets/docs/annuals-card-todo-tasks.png)

Du musst nichts von Hand verknüpfen. Die Karte findet selbst heraus, welcher Eintrag zu welchem Ereignis gehört:

- **Zuerst das Fälligkeitsdatum**, immer. Ein Eintrag ohne Fälligkeitsdatum oder einer, der an einem anderen Tag als das Ereignis fällig ist, wird nie zugeordnet – egal, was sein Text sagt.
- **Dann der eigene Text des Eintrags**, bewertet nach **vollständigem Namen**, **Namen**, **Typ** und **Jubiläumszahl** des Ereignisses, in dieser Reihenfolge. „Geschenk für Anna Miller kaufen“ schlägt also ein einfaches „Geschenk kaufen“, das nur zufällig dasselbe Datum hat.
- **Ein Gleichstand bleibt offen.** Passt ein Eintrag gleich gut zu zwei Ereignissen dieses Tages, wird er keinem zugeordnet, statt zu raten – das Badge erscheint nur dort, wo die Karte wirklich sicher ist.

Das passt gut zur optionalen To-do-Verfolgung des mitgelieferten [Erinnerungs-Blueprints](../blueprint/), der Datum und Namen des Ereignisses bereits in jeden Eintrag schreibt – von Hand geschriebene Einträge funktionieren aber genauso gut, solange das Fälligkeitsdatum stimmt.

**Von der Karte abhaken** (standardmäßig an, im selben Abschnitt): Ein Klick auf das Icon eines Ereignisses mit Badge fragt nach und markiert dann alle offenen Einträge dieses Ereignisses als erledigt. Das funktioniert am Zeilen-Icon im Listenlayout sowie am Icon der Kopfzeile und in der aufgeklappten Details-Liste im [Timeline-Layout](../card-timeline/). Schalte es aus, um das Badge als reine Anzeige zu behalten. Das Badge an einem Punkt der Timeline-Achse ist in jedem Fall nur Anzeige, weil ein Klick auf einen Punkt bereits seinen Tooltip öffnet.

![Ein Klick auf das Icon eines Ereignisses mit Badge hakt dessen To-do-Eintrag direkt auf der Karte ab](/annuals/docs/annuals-card-todo-tasks.gif)

**Nur offene To-dos** (Layout → Allgemein → **Ein- und ausblenden**) macht aus derselben Zuordnung einen Filter: Es erscheinen nur Ereignisse, zu denen noch ein Eintrag offen ist. Er schränkt die benachbarten Schalter **Nur VIP** / **Nur Important** weiter ein, statt sich mit ihnen zu vereinen – diese beiden gelten untereinander als „eines von beiden“, und dieser kommt dann noch dazu; sind alle drei an, heißt das also „die Ereignisse mit VIP oder Important, für die noch etwas zu tun ist“. Wie die anderen beiden schränkt er nur die eigenen Ereignisse von Annuals ein: Ein Ereignis aus einem eingebundenen [externen Kalender](#externe-kalender) kann nie ein To-do tragen, das die Karte sieht; es bleibt deshalb in der Liste, statt an einer Prüfung zu scheitern, die es nie bestehen könnte.

Icon und Farben des Badges stehen bei den anderen Badges unter Layout → Hervorheben: ein Ein/Aus-Schalter **To-dos**, das verwendete MDI-Icon (standardmäßig `mdi:pin`) und getrennte Farben für Liste und Timeline (standardmäßig das Rot des Themes) – genau dieselben Einstellungen wie bei VIP und Important.

## Externe Kalender

Mit Einstellungen → Ereignisse → **Externe Kalender** bindest du eine oder mehrere deiner vorhandenen Entitäten `calendar.*` aus Home Assistant (Google, CalDAV, ein Helfer Lokaler Kalender, der Kalender einer anderen Integration, ...) neben den eigenen Ereignissen von Annuals in dieselbe Karte ein. Anders als ein Annuals-Ereignis liegt ein Ereignis aus einem externen Kalender auf seinem eigenen echten Datum – nicht auf einem jährlich wiederkehrenden „nächsten Mal“ – und sortiert sich innerhalb eines Tages, den es mit anderen teilt, nach seiner eigenen Uhrzeit (zuerst ganztägige Ereignisse, dann die mit Uhrzeit, das früheste zuerst); ein Annuals-Ereignis sortiert sich, als wäre es ganztägig, außer es ist ein [einmaliges Ereignis mit Uhrzeit](../one-time/#eine-uhrzeit).

Wähle in der Entitätsauswahl beliebig viele Kalender; die Ereignisse jedes Kalenders innerhalb des eingestellten Tagesfensters der Karte (`days_ahead`/`days_past`/`soon_days`, wie bei allem anderen) kommen automatisch dazu – kein Importschritt, kein eigener Eintrag und keine Wirkung auf die eigenen Filter von Annuals (`types`/`categories`/VIP/Important), die für ein Kalenderereignis einfach nicht gelten.

Ein Eintrag über mehrere Tage – ein Urlaub in einem gemeinsamen Familienkalender, eine Konferenz, Schulferien – folgt **Mehrtägige Ereignisse** (Einstellungen → Ereignisse), derselben Einstellung wie ein [einmaliges Ereignis mit Enddatum](../one-time/#mehrtägige-ereignisse): sein erster Tag, sein letzter Tag, beide oder eine Zeile pro Tag. Jede Zeile sagt, welcher Teil sie ist, *Skiurlaub (Beginn)* / *(Ende)* / *(Tag 3)*, in der eigenen Sprache der Karte. Ein ganztägiger Eintrag wird so gelesen, wie Home Assistant ihn meldet, nämlich mit einem Ende am Morgen danach – ein Eintrag von Montag bis Freitag hat also fünf Tage, nicht sechs –, und einer mit Uhrzeit, der über Mitternacht läuft, zählt die Tage, die er tatsächlich berührt, und behält seine Startzeit in der ersten Zeile und seine Endzeit in der letzten. Ein gewöhnlicher Termin, der am selben Tag beginnt und endet, bleibt unberührt.

So zeigst du die Zeitspanne, den Ort oder die Beschreibung eines Kalenderereignisses:

- **Listenlayout**: Füge eine Spalte **Uhrzeit**, **Ort** und/oder **Beschreibung** hinzu ([Zeilenspalten](../card-list/#zeilenspalten)), oder verwende dieselben drei Schalter direkt am Typ-Feld selbst (die Gruppe **Nur externe Kalender** unter [Zeilenspalten](../card-list/#zeilenspalten)) – in beiden Fällen bleiben sie bei einem Ereignis leer, das nichts davon hat.
- **Timeline-Layout**: Schalte **Uhrzeit anzeigen** / **Ort anzeigen** / **Beschreibung anzeigen** ein (Layout → Timeline → Optionen) – jedes hängt sich in dieselbe Klammer am Ende an, die **Datum anzeigen** schon verwendet, z. B. „... ist in 3 Tagen (15:00–16:00 · Zuhause · Wöchentliche Besprechung)“. Alle vier sind unabhängige Schalter; jede Kombination (oder keiner) kann zugleich an sein.

Das Icon eines Kalenderereignisses stammt vom eigenen Icon des Quellkalenders. Die Farbe seines Punkts/Texts folgt der eigenen **Kalenderfarbe** genau dieses Kalenders – jeder eingebundene Kalender behält seine eigene Farbe, statt sich eine zu teilen. Sein „Typ“-Text – überall, wo eine Zeile oder ein Timeline-Satz sonst einen zeigen würde – ist standardmäßig der eigene Name des Quellkalenders, z. B. „Teambesprechung - Familie“, so wie ein Annuals-Ereignis „Anna - Geburtstag“ zeigt (schalte das mit **Kalendername** aus, sobald Uhrzeit/Ort/Beschreibung schon genug sagen).

Uhrzeit, Ort und Beschreibung bekommen jeweils ihre eigene Zeile unter **Externe Kalenderfelder** im Tab Design, egal ob das Feld in einer eigenen Spalte steht oder direkt in einer Typ-Spalte; eine lange Beschreibung lässt sich also verkleinern, ohne die Uhrzeit darüber mit zu schrumpfen. Alle drei nehmen standardmäßig die sekundäre Textfarbe des Themes. Sie von den Annuals-Feldern ringsum abzusetzen reicht meist, um einen eingebundenen Kalendereintrag auf einen Blick von einem Annuals-Ereignis zu unterscheiden, ohne eine Spalte, die das ausdrücklich sagt. Die Gruppe erscheint erst, wenn tatsächlich ein Kalender eingebunden ist.

## Was vorbei ist

**Vorbei ist vorbei** (Einstellungen → Zeitraum) nimmt ein Ereignis von heute von der Karte, sobald seine Endzeit vorüber ist. Ein Termin von 14 bis 15 Uhr ist um 15 Uhr weg, und einer mit Beginn, aber ohne Ende, in dem Moment, in dem er beginnt. Die Zeile verschwindet von selbst: Die Karte stellt sich einen Timer auf diese Minute, statt zu warten, bis etwas anderes sie neu zeichnet; ein offen gelassenes Dashboard bleibt also aktuell.

Betroffen sind nur Ereignisse mit Uhrzeit – die Termine eines [externen Kalenders](#externe-kalender) und ein Annuals-Ereignis, das eine **Uhrzeit** bekommen hat. Ein ganztägiges Ereignis bleibt wie immer, bis der Tag vorbei ist, und ebenso alles an einem anderen Tag. Ist über die [Kalendernavigation](../card-navigation/#kalendernavigation) ein Zeitraum zu sehen, wird in jedem Fall der ganze Zeitraum gezeigt, samt vergangener Tage.

Von Anfang an eingeschaltet. Ist es aus, bleiben die Ereignisse von heute bis Mitternacht.
