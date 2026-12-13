---
title: "Einrichtung"
description: "Von der Installation bis zum ersten Ereignis auf einem Dashboard."
---

Wenn du zum ersten Mal **Einstellungen → Geräte & Dienste → Integration hinzufügen → „Annuals“** öffnest, wird nur der **Hub-Eintrag „Annuals-Einstellungen“** mit seinen gemeinsamen Kalendern angelegt – kein Ereignisformular, noch nichts auszufüllen. Deine Ereignisse fügst du danach hinzu, entweder einzeln oder alle auf einmal ([Annuals-Einstellungen](../settings/)).

## Schnellstart

1. **Installiere** Annuals über den [Marketplace (HACS)](../installation/#marketplace-hacs) (oder [manuell](../installation/#manuell)).
2. **Einstellungen → Geräte & Dienste → Integration hinzufügen → „Annuals“** – das richtet nur den gemeinsamen Hub „Annuals-Einstellungen“ ein, noch kein Ereignisformular.
3. Öffne die neue Kachel **„Annuals“** und klicke auf **Eintrag hinzufügen**, um dein erstes Ereignis anzulegen – ein Name, ein Typ (z. B. Geburtstag) und Tag/Monat (Jahr optional) ([Ereignis hinzufügen](../events/)). Wiederhole das für jedes Ereignis, übernimm eine ganze Liste auf einmal per Import aus [CSV](../import-csv/), [ICS](../import-calendar/#ics-kalender) oder [vCard](../import-calendar/#vcard-datei-vcf), oder füge die gesetzlichen [Feiertage](../holidays/) eines Landes hinzu.
4. Bring die Ereignisse auf ein Dashboard, auf einem von zwei Wegen:
   - Nimm die angelegten Entitäten `calendar.annuals_*` in die [native Kalenderkarte](../card/#native-kalenderkarte) oder in eine andere vorhandene Karte auf, die Kalender-Entitäten unterstützt.
   - Oder verwende die [eigene Dashboard-Karte](../card/) mit einer dafür gemachten Listen-, Kompakt- oder Timeline-Ansicht, und füge dort auf Wunsch auch deine schon vorhandenen Kalender hinzu ([Externe Kalender](../card-settings/#externe-kalender)).
5. Du willst rechtzeitig erinnert werden, statt nur nachzusehen? Importiere den mitgelieferten [Erinnerungs-Blueprint](../blueprint/) und erstelle daraus eine Automation – ganz ohne YAML.
