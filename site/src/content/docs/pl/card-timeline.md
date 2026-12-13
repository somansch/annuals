---
title: "Timeline"
description: "Wydarzenia jako pozioma oś."
---

**Układ karty** (Układ → Ogólne) przełącza całą kartę z klasycznej listy wierszy na **Timeline**: zwartą poziomą oś z punktem dla każdego widocznego wydarzenia (wielkość i położenie zależą od tego, jak blisko jest dzisiaj), zdaniem w nagłówku dla najbliższego lub ostatniego dnia oraz przełącznikiem „Szczegóły”, który rozwija pełną chronologiczną listę. Przydaje się w wąskiej kolumnie widoku Sekcje, gdzie pełna lista wierszy się nie mieści.

![Układ Timeline, zwinięty](../../../assets/docs/annuals-card-timeline-example-1.png)

Dotknięcie **Szczegóły** rozwija tę samą oś w pełną chronologiczną listę, od najstarszego do najdalszego wydarzenia:

![Układ Timeline, rozwinięta lista Szczegóły](../../../assets/docs/annuals-card-timeline-example-2.png)

- **Nagłówek** (Układ → Timeline): domyślnie nagłówek pokazuje jedno zdanie dla każdego wydarzenia przypadającego na ten sam najbliższy (lub ostatni) dzień, bez limitu i bez sięgania po późniejsze dni. **Maks. wydarzeń dziennie** ogranicza, ile wierszy nagłówka może dostarczyć jeden dzień z jednoczesnymi wydarzeniami – wszystko ponad limit tego dnia nadal ma własny punkt na osi, tylko bez wiersza nagłówka. **Zawsze pokazuj N nadchodzących** pokazuje zawsze łącznie co najmniej tyle wierszy nagłówka, w razie potrzeby sięgając po dni późniejsze niż najbliższy (każdy nadal podlega powyższemu limitowi). Oba pola są opcjonalne; zostaw je puste, aby zachować pierwotne działanie: jeden dzień bez limitu.
- **Opcje** (Układ → Timeline): **Pokaż pełne imię i nazwisko** pokazuje pełne imię i nazwisko każdego wydarzenia zamiast samego imienia, wszędzie tam, gdzie układ używa nazwy – w nagłówku, dymku punktu i rozwijanej liście. **Pokaż sufiks święta** dopisuje po nazwie święta zaimportowany kraj (+ region), np. „Pioneer Day (US-UT)”. **Pokaż datę** dodaje na samym końcu krótką datę w nawiasie, np. „... — za 3 dni (6 sie)” – pomijaną w dniu wydarzenia, bo zdanie kończy się wtedy już słowami „... — dzisiaj”. **Pokaż lokalizację** / **Pokaż godzinę** / **Pokaż opis** dodają do tego samego nawiasu na końcu lokalizację, przedział godzin i opis [wydarzenia z osadzonego kalendarza zewnętrznego](../card-settings/#kalendarze-zewnętrzne) – szczegóły są tam; **Pokaż godzinę** pokazuje też [godzinę wydarzenia jednorazowego](../one-time/#godzina-wydarzenia). **Data po kliknięciu odliczania** (domyślnie wyłączone) sprawia, że dotknąć można samego odliczania na końcu zdania, które zmienia się z „... — za 2 dni” na „... — pon, 3 sie 2026” i z powrotem – w nagłówku, dymku punktu i rozwiniętej liście, w każdym miejscu niezależnie. Inaczej niż **Pokaż datę**, ta opcja działa także w dniu wydarzenia, bo „którego dnia jest to »dzisiaj«?” to dokładnie to, co chcesz sprawdzić dotknięciem.
- **Przycisk „Więcej”** (Układ → Timeline): przycisk w stopce obok „Szczegóły” wykonuje własną, konfigurowalną akcję – zwykle Przejdź, do panelu z pełnym układem Lista – i jest całkowicie ukryty, dopóki ustawione jest „Nic”.
- Karta **Wygląd** (Układ → Wygląd) wymienia własne elementy tego układu, i to tylko wtedy, gdy aktywny jest układ Timeline. **Nagłówek**, **Dymek**, **Lista (Szczegóły)** i **Przycisk Szczegóły / Więcej** mają po jednym kolorze i czcionce. **Linia osi czasu** i **Linia rozdzielająca** mają grubość, styl (ciągła, przerywana lub kropkowana) i kolor – druga z nich dotyczy pionowej linii między minionymi a przyszłymi wydarzeniami, rysowanej tylko wtedy, gdy widoczne są minione wydarzenia. Pod nimi [Formatuj wiersze według typu wydarzenia](../card-design/#kolory-wierszy) steruje kolorem punktu i ikony każdego typu na osi, w nagłówku i na liście, zastępując wbudowaną paletę domyślną.

Odznaki VIP, Important i [zadań](../card-settings/#zadania) mają po jednym kolorze tylko dla Timeline (Układ → Wyróżnienie), niezależnym od koloru w układzie Lista, bo oba układy rysują je inaczej: tutaj gwiazdka VIP zastępuje sam punkt, wykrzyknik Important stoi bezpośrednio po jego lewej stronie, a pinezka zadania bezpośrednio po prawej – na liście jest to odznaka w rogu ikony wiersza. Widoczne jest tylko pole koloru aktywnego układu, bo każde z nich koloruje dokładnie jeden układ.

Wszystko powyżej – kolory punktów według typu wydarzenia, czcionki i kolory nagłówka, dymka i listy, ikony – można dostosować tak samo jak w klasycznym układzie Lista:

![Układ Timeline z własnymi czcionkami, kolorami i kolorami typów wydarzeń](/annuals/docs/annuals-card-timeline-example-3.gif)
