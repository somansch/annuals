---
title: "Gesetzliche Feiertage"
description: "Feiertage und Schulferien eines Landes importieren, mit Namen in deiner Sprache."
---

Suche den **Hub-Eintrag „Annuals-Einstellungen“** unter **Einstellungen → Geräte & Dienste → Annuals**, klicke auf **Konfigurieren** und wähle **„Ereignisse importieren“ → „Feiertage“**. Annuals verwendet die Python-Bibliothek [`holidays`](https://pypi.org/project/holidays/) – ohnehin eine Abhängigkeit dieser Integration, kein eigener Download –, die **mehr als 250 Länder und Gebiete und mehr als 150 Sprachen** für Feiertagsnamen abdeckt; die Feiertage der meisten Länder sind also sofort verfügbar. Die Auswahl bietet die 249 davon an, die die Länderauswahl von Home Assistant kennt – das Vereinigte Königreich erscheint als `GB` (sein ISO-Code) statt unter dem Alias `UK` der Bibliothek, und der Kosovo ist nicht verfügbar, weil er gar keinen offiziellen zweistelligen Code hat.

Der Assistent hat drei Schritte:

1. **Land** – wähle aus der vollständigen Liste, die die Bibliothek `holidays` unterstützt.
2. **Was für dieses Land importiert wird** – fünf Entscheidungen:
   - **Welches Datum**: das **tatsächliche Datum** jedes Feiertags, sein **nachgeholtes Datum**, an dem er praktisch begangen wird, oder beide als getrennte Ereignisse. Standardmäßig nur das tatsächliche. Viele Länder verschieben einen Feiertag, der auf ein Wochenende fällt, auf einen Werktag in der Nähe – ein bundesweiter US-Feiertag an einem Samstag wird am Freitag davor begangen.
   - **Welche Teile mehrtägiger Ferien**, bei Ländern, die welche haben – siehe [Schulferien](#schulferien-und-andere-mehrtägige-ferien) weiter unten.
   - **Bundesländer/Provinzen**: leer lassen für nur landesweite Feiertage; wählst du welche aus, kommen die eigenen Feiertage dieser Regionen dazu.
   - **Kategorien** wie `public`, `bank`, `school` oder `catholic`. Welche angeboten werden, hängt ganz davon ab, was die Feiertagsdaten dieses Landes enthalten – siehe die Tabelle weiter unten.
   - **Sprache** der Feiertagsnamen, ebenfalls vom Land abhängig.

   Manche Kategorien gibt es nur für manche Regionen – Indiens *Optional (Frauen)* gehört allein zu Himachal Pradesh, Deutschlands Schulferien gelten je Bundesland. Wählst du so eine Kategorie ohne eine dieser Regionen, sagt der Schritt das und nennt die Regionen, die sie haben, statt am Ende nichts zu importieren.
3. **Welche Feiertage** – jeder Feiertag, der sich aus dieser Auswahl ergibt, mit seinem nächsten Datum (`Thanksgiving Day - 26.11.2026`), in der Reihenfolge, in der sie kommen, und mit einem Kontrollkästchen. Nur die angehakten werden importiert. Sind mehrere Kategorien gewählt, steht die Kategorie jedes Feiertags dahinter in Klammern. Einen Feiertag abzuwählen, der schon in Annuals ist, lässt ihn, wie er ist; zum Entfernen gibt es **Ereignisse entfernen → Feiertage**.

Ein Feiertag, den das ganze Land begeht, wird **einmal** gespeichert, ohne Region, egal wie viele Regionen dieses Landes du importierst; nur Feiertage, die eine Region für sich allein hat, werden je Region geführt. Importierst du also Kalifornien und Utah, bekommst du ein Thanksgiving, dazu den Cesar Chavez Day für Kalifornien und den Pioneer Day für Utah.

| Kategorie | Bedeutung |
|---|---|
| Gesetzlich | Gesetzlich festgelegte landesweite Feiertage |
| Banken | Speziell Bankfeiertage |
| Behörden | Regierungs- und Verwaltungsstellen geschlossen |
| Schulferien | Schulfreie Tage und Schulferien (mehrtägig, z. B. Sommerferien – siehe [Schulferien](#schulferien-und-andere-mehrtägige-ferien)) |
| Optional | Optionale Feiertage nach eigener Wahl |
| Optional (Frauen) | Optionale Feiertage nur für weibliche Beschäftigte (Indien: Himachal Pradesh – Raksha Bandhan, Karwa Chouth, Bhai Duj) |
| Inoffiziell | Begangen, aber nicht gesetzlich vorgeschrieben |
| De facto | Praktisch landesweit begangen, ohne formalen Rechtsstatus (z. B. Schweiz, Schweden) |
| Halber Tag | Halber Feiertag |
| Streitkräfte | Militärische Gedenktage |
| Arbeitstag | Ein Arbeitstag trotz Nähe zu einem Feiertag (Ersatzarbeitstag) |
| Katholisch / Christlich / Protestantisch / Orthodox / Jüdisch / Islamisch / Hinduistisch / Sabäisch / Jesidisch | Religiöse Feiertage |
| Albanisch / Armenisch / Bosnisch / Roma / Serbisch / Türkisch / Walachisch | Feiertage ethnischer Gruppen und Minderheiten (meist aus dem multiethnischen Kalender Nordmazedoniens) |

Welche Kategorien für ein Land angeboten werden, hängt ganz davon ab, was die Daten der Bibliothek `holidays` für dieses Land enthalten – die meisten kennen nur Gesetzlich (und vielleicht Banken/Schulferien); die ethnischen und minderheitenspezifischen oben sind seltene, länderspezifische Ausnahmen.

Führst du den Assistenten später für dasselbe Land (und dasselbe Bundesland bzw. dieselbe Provinz) erneut aus, werden die angehakten Ereignisse, die schon vorhanden sind, aktualisiert, statt Duplikate anzulegen. Ein Feiertag, den das Land seitdem eingeführt hat, erscheint ohne Haken in der Liste – hake ihn an, um ihn hinzuzufügen. Das Ergebnis sagt, was was ist, z. B. `16 holiday event(s) queued for US (7 new, 9 updated)`. Ein Feiertag wird an seinem Namen in der eigenen Standardsprache der Bibliothek erkannt, ohne Beachtung der Groß- und Kleinschreibung – diese Bibliothek ändert gelegentlich nur die Großbuchstaben eines Namens und sonst nichts (fünf der zehn niederländischen gesetzlichen Feiertage haben sich zwischen zwei Versionen so geändert), was früher dazu führte, dass ein erneuter Import von jedem ein zweites Exemplar anlegte. Wo es so ein Paar schon gibt, behält der erste Start nach dem Update auf v3.2.0 die großgeschriebene Form, überträgt selbst eingegebene Feiertagsnamen darauf und entfernt die andere; beide werden im Log genannt.

Wählst du **mehrere Kategorien auf einmal, entstand schon immer ein Eintrag pro Feiertag**, wo sie dasselbe Datum betreffen – die Bibliothek führt einen gesetzlichen Feiertag gleichermaßen unter *public* und *government*, oft mit jeweils anderem Namen. Seit v3.2.0 gilt das auch, wenn die Kategorien nacheinander importiert werden, und über die bereits importierten Kategorien hinweg: **Gesetzlich gewinnt**. Ein gesetzlicher Feiertag ersetzt, was sonst auf seinem Datum steht, der Import einer anderen Kategorie wird übersprungen, wo schon etwas das Datum abdeckt, und zwischen zwei nicht gesetzlichen Kategorien bleibt die zuerst importierte. Mehrtägige Schulferien sind davon ausgenommen, ebenso der Eintrag *(observed)* eines Feiertags, der bewusst von seinem tatsächlichen getrennt ist.

## Schulferien und andere mehrtägige Ferien

![Eine Karte mit Beginn und Ende der Schulferien zweier deutscher Bundesländer sowie Beginn und Ende einer mehrtägigen Urlaubsreise](../../../assets/docs/annuals-card-holiday-school-and-vacation.png)

Die meisten Feiertage sind ein einzelner Tag. Schulferien nicht, und der Import behandelt sie als das, was sie sind: zusammenhängende Ferien. Drei Kontrollkästchen legen in beliebiger Kombination fest, was du bekommst:

| Option | Legt an | Standard |
|---|---|---|
| **Ferienbeginn importieren** | `Summer Break (start)` | An |
| **Ferienende importieren** | `Summer Break (end)` | Aus |
| **Jeden Ferientag importieren** | `Summer Break (day 1)` … `(day 45)`, je ein Ereignis | Aus |

Diese Zusätze werden in die Sprache von Home Assistant übersetzt – ein deutscher Server schreibt `(Beginn)`, `(Ende)`, `(Tag 3)`. Der Wortlaut steht fest, sobald der Eintrag angelegt ist; ein späterer Wechsel der Serversprache benennt vorhandene Ereignisse also nicht um.

Die Optionen erscheinen nur bei Ländern, deren Feiertagsdaten tatsächlich solche Ferien enthalten – praktisch die wenigen mit einer Kategorie **Schulferien**. Alles andere wird genau wie zuvor importiert.

**Der erste und der letzte Tag werden berechnet, nicht aus den Daten übernommen.** Ein Schulkalender führt nur Schultage auf: Bayerns Herbstferien 2026 stehen dort als Mo., 2. Nov. bis Fr., 6. Nov. Die Schule endet aber am Freitag davor und beginnt wieder am Montag danach, die Ferien laufen also in Wirklichkeit von Sa., 31. Okt. bis So., 8. Nov. – und genau das wird importiert. Der erste Tag ergibt sich, indem über das Wochenende und angrenzende gesetzliche Feiertage zurückgezählt wird, der letzte Tag, indem auf dieselbe Weise vorwärts gezählt wird. Das Wochenende stammt vom Land selbst und wird nicht pauschal als Samstag und Sonntag angenommen, sodass auch Israels Wochenende aus Freitag und Samstag die richtigen Daten ergibt. Ein gesetzlicher Feiertag direkt neben den Ferien wird ebenfalls einbezogen: Berliner Ferien, die nur als der einzelne Freitag nach Christi Himmelfahrt aufgeführt sind, werden als Do. bis So. importiert, weil der Donnerstag Christi Himmelfahrt ist.

**Ein Name kann mehrere Ferien umfassen.** Bayern führt sowohl seine Ferien im Februar als auch seine Osterferien als `Oster-/Frühjahrsferien`; jedes deutsche Bundesland führt das Ende der einen Weihnachtsferien und den Beginn der nächsten als `Weihnachtsferien`. Ferien werden deshalb als Folgen aufeinanderfolgender Tage erkannt statt über den Namen, und Ferien über Neujahr hinweg bleiben ein Stück, statt am 1. Januar geteilt zu werden. Auch ein gesetzlicher Feiertag *innerhalb* der Ferien teilt sie nicht, obwohl er kein Schultag ist und deshalb nicht aufgeführt wird – mitten in den Osterferien Baden-Württembergs liegen Karfreitag, ein Wochenende und Ostermontag. Nur ein gewöhnlicher Arbeitstag dazwischen macht zwei Ferien daraus.

**Zusammengesetzte Namen werden getrennt.** Teilen sich zwei Ferien einen zusammengesetzten Namen, bekommt jede ihren eigenen: Aus `Oster-/Frühjahrsferien` werden `Osterferien` und `Frühjahrsferien`, und im Englischen werden aus `Easter/Spring Break` `Easter Break` und `Spring Break`. Welche Hälfte zu welchen Ferien gehört, entscheiden die gesetzlichen Feiertage, die tatsächlich in den Ferien liegen, nie die Reihenfolge, in der die Hälften geschrieben sind – Bayern schreibt Ostern zuerst, aber die Osterferien sind dort die *späteren*, und die Ferien im Februar sind die Frühjahrsferien. Ferien ganz ohne gesetzlichen Feiertag bekommen die Hälfte, die nirgends an einem Feiertag verankert ist; so heißen Bayerns Ferien im Februar und Hamburgs Ferien im März am Ende beide `Frühjahrsferien`. Wo eine Sprache die Zusammensetzung andersherum bildet – Ukrainisch und Thailändisch stellen das gemeinsame Wort voran und trennen das Ende mit einem Schrägstrich –, bleibt der Name ganz, statt falsch geteilt zu werden. Ferien, die sich so nicht unterscheiden lassen, behalten den gemeinsamen Namen, nummeriert mit `(2)`, `(3)`.

Das Bildschirmfoto oben zeigt all das auf einer Karte – die Schulferien Bayerns und Baden-Württembergs, importiert mit Haken bei **erster Tag** und **letzter Tag**, dazu eine mehrtägige Urlaubsreise ([Mehrtägige Ereignisse](../one-time/#mehrtägige-ereignisse)) und, bei *Vacation*, ein gewöhnliches eintägiges einmaliges Ereignis, das keinen Zusatz trägt, weil es nichts zu unterscheiden gibt. Zwei Einzelheiten sind erwähnenswert:

- **Die beiden Bundesländer unterscheiden sich dort, wo sie sich wirklich unterscheiden.** Ihre Herbstferien beginnen eine Woche versetzt (24. Okt. und 31. Okt.) und ihre Weihnachtsferien einen Tag versetzt (23. Dez. und 24. Dez.), also bleiben das getrennte Zeilen. Aber beide Weihnachtsferien *enden* am selben Sonntag, und mit eingeschaltetem *Länderübergreifend gleiche Feiertage zusammenfassen* nennt diese eine Zeile beide Orte: `DE (Baden-Württemberg) · DE (Bayern)`. Zusammengefasst wird je Teil der Ferien, nicht je Ferien.
- **Jedes Datum ist berechnet, keines davon ist so aufgeführt.** Sa., 24. Okt., Sa., 31. Okt., So., 1. Nov., So., 8. Nov. – alles Wochenendtage, keiner davon ein Schultag, keiner davon in der Feiertagsdatenbank. Es sind die Tage, an denen die Ferien tatsächlich beginnen und enden.

> **Hinweis:** Wenn du Schulferien mit einer früheren Version importiert hast, importiere dasselbe Land und dieselbe Region noch einmal: Diese Einträge werden an Ort und Stelle aktualisiert und rücken vom ersten aufgeführten Schultag auf den Tag, an dem die Ferien tatsächlich beginnen. Nichts wird dupliziert, und du musst vorher nichts entfernen.

## Feiertagsnamen in deiner Sprache

Jeder importierte Feiertag behält den Namen, unter dem er importiert wurde. Wo die Bibliothek `holidays` keine Übersetzung für deine Sprache hat – oder wo du einfach eine andere Formulierung willst –, öffne bei diesem Feiertag **Konfigurieren** und wähle **Name und Übersetzungen**: Sprache wählen, Namen eintippen, fertig. Auch der importierte Name lässt sich ändern, aus `Assumption Day` kann also `Assumption of Mary` werden.

Ein Börsentag hat dort zwei Felder, eines je Formulierung: seinen **Namen**, den Status der Börse (`European Central Bank closed`), vorbelegt damit, wie Annuals ihn in der gewählten Sprache formuliert, und seinen **Anlass**, den Feiertag, auf den er fällt (`New Year's Day`). Die Karte zeigt beide in der Sprache der betrachtenden Person, wo du eine eingetragen hast.

Diese Namen lassen sich über eine eigene CSV aus- und wieder einlesen, getrennt vom Export der Ereignisse: **Konfigurieren → Feiertags-Übersetzungen**. Nur Feiertage, denen du tatsächlich einen Namen gegeben hast, stehen darin. Die Spalten sind `country,subdivision,category,holiday_key,observed,language,name,status` – bei einem Börsentag ist `name` sein Anlass und `status` sein eigener Name, bei einem Feiertag bleibt `status` leer. Eine Datei aus der Zeit vor `status` wird importiert wie immer.

Gibst du den Versionen eines Feiertags aus mehreren Ländern denselben Namen, kann die Karte sie außerdem in einer Zeile zusammenfassen – siehe [Feiertage aus mehreren Orten](../card-settings/#feiertage-aus-mehreren-orten).
