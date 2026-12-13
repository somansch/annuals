---
title: "Ustawienia Annuals"
description: "Progi, listy zadań, import, eksport i usuwanie w jednym miejscu."
---

Kilka narzędzi dotyczących wszystkich wydarzeń – progi jubileuszy, dopasowywanie list zadań, zbiorczy import i eksport, tłumaczenia nazw świąt oraz zbiorcze usuwanie – jest w jednym miejscu, niezależnie od pojedynczych wydarzeń: we **wpisie centrum „Ustawienia Annuals”**, utworzonym podczas [pierwszej konfiguracji](../setup/). Znajdziesz go w **Ustawienia → Urządzenia oraz usługi → Annuals**; kliknij **Konfiguruj**:

![Menu centrum Ustawienia Annuals](../../../assets/docs/annuals-settings-summary.png)

## Ustawienia Annual (automatyczne progi)

Oprócz ręcznego oznaczenia **VIP Annual** ([Dodawanie wydarzenia](../events/)) Annuals może automatycznie oznaczyć wydarzenie jako **Important** na podstawie numeru nadchodzącego wystąpienia – np. 18., 30. lub 50. urodziny albo 25. rocznicę ślubu. Jest to obliczane dla każdego typu wydarzenia z listy numerów wystąpień, którą można edytować w **Ustawienia Annuals → Konfiguruj → Ustawienia Annual**.

Każdy typ wydarzenia ma własną listę numerów wystąpień rozdzielonych przecinkami (np. `18,21,30,40,50,60,65,70,75,80,85,90,95,100` dla urodzin), wstępnie wypełnioną sensownymi, przyjętymi zwyczajowo wartościami – okrągłe liczby i tradycyjne „szczególne” urodziny, co 5 lat dla jubileuszy pracy i tak dalej. Edytuj pole, aby zmienić progi, albo całkiem je wyczyść, aby wyłączyć wykrywanie „Important” dla danego typu. Imieniny i typ Inne nie mają takiego zwyczaju, więc domyślnie są puste (nigdy automatycznie „Important”), dopóki nie ustawisz własnej listy.

Zarówno `vip`, jak i `important` są dostępne jako atrybuty sensora (zobacz [Encje](../entities/)) i oba zasilają filtry i odznaki [własnej karty panelu](../card/) – VIP to ręczne, stałe oznaczenie jednego wydarzenia; Important jest automatyczne i obowiązuje tylko w tym konkretnym roku, w którym próg zostaje osiągnięty.

Ten sam formularz kończy się polem **Listy zadań**, w którym wybiera się listy `todo.*`, których wciąż otwarte pozycje mają oznaczać wydarzenie. Każdy sensor wydarzenia ma wtedy atrybut `todo` (zobacz [Encje](../entities/)) – `true`, dopóki przypisana jest do niego co najmniej jedna otwarta pozycja, w przeciwnym razie `false` – więc szablon, automatyzacja lub dowolna inna karta może zareagować na „przy tym wydarzeniu jest jeszcze coś do zrobienia” bez pośrednictwa karty Annuals. Pozycja jest dopasowywana tak samo, jak robi to [karta panelu](../card-settings/#zadania): najpierw po terminie, a potem po tym, czy jej treść wymienia wydarzenie (pełne imię i nazwisko, imię, typ, numer wystąpienia); pozycja pasująca równie dobrze do dwóch wydarzeń pozostaje nieprzypisana. Atrybut aktualizuje się przy każdej zmianie jednej z wybranych list oraz ponownie po północy, gdy przesuwają się najbliższe daty wydarzeń; zostaw pole puste, aby to wyłączyć, a `todo` będzie wszędzie po prostu `false`.

To pole jest celowo oddzielone od opcji **Zadania** na samej karcie: to tutaj działa po stronie serwera i jest wspólne dla wszystkiego, co odczytuje sensor, a opcja karty dotyczy jednej karty i przekazuje jej także same zadania, których potrzebuje, aby móc je odhaczać. Zwykle ustawia się w obu te same listy, ale żadne nie wymaga drugiego.

## Importuj wydarzenia

![Wybór źródła importu wydarzeń](../../../assets/docs/annuals-settings-import.png)

Wybierz źródło importu – przydaje się do wczytania całej listy kontaktów, kalendarza lub świąt danego kraju naraz, zamiast dodawania wydarzeń jedno po drugim:

- **[CSV](../import-csv/)** – zwykły plik arkusza, jeden wiersz na wydarzenie.
- **[Kalendarz ICS](../import-calendar/#kalendarz-ics)** – wyeksportowany kalendarz „Urodziny”.
- **[vCard](../import-calendar/#plik-vcard-vcf)** – wyeksportowane kontakty, albo urodziny, albo wszystkie inne daty kontaktu (rocznice, ...).
- **[Święta](../holidays/)** – święta całego kraju (i opcjonalnie regionu: województwa/prowincji).
- **[Giełdy](../stock-exchange/)** – dni, w które giełda jest zamknięta, oraz dni, w które kończy wcześniej.

## Eksportuj wydarzenia do CSV

Tworzy plik CSV ze wszystkimi wydarzeniami dodanymi przez ciebie lub zaimportowanymi z pliku CSV, ICS lub vCard, gotowy do ponownego importu bez zmian albo do przechowania jako kopia zapasowa – zobacz [Eksport wydarzeń](../export/).

## Usuń wydarzenia

Usuwa tylko wydarzenia, które rzeczywiście utworzyło dane źródło – **Zaimportowane z ICS**, **Zaimportowane z vCard**, **Święta** lub **Giełdy** – bez naruszania wydarzeń dodanych ręcznie, zaimportowanych z CSV ani pochodzących z innego źródła. Strona każdego importu opisuje jego własną opcję usuwania w kontekście. Święta można usuwać partiami według kraju i regionu, po kilka naraz albo wszystkie za jednym razem.

## Usuń wszystkie dane Annuals

Trwale usuwa wszystkie wpisy wydarzeń, wspólne kalendarze i samo centrum – całą integrację i wszystko, co utworzyła. Zanim cokolwiek zostanie usunięte, trzeba potwierdzić ekran ostrzeżenia; tej operacji nie można cofnąć.
