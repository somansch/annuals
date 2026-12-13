---
title: "Zmienne CSS"
description: "Jeden motyw dla wszystkich kart Annuals naraz."
---

Każdy kolor, rozmiar i styl czcionki, który można ustawić w edytorze karty, jest też niestandardową właściwością CSS, z łańcuchem wartości zastępczych, który kończy się na zmiennych motywu samego Home Assistant. A więc:

- Pozostawienie pola **pustego** w edytorze karty sprawia, że dziedziczy ono z twojego **motywu** (lub dowolnego własnego CSS), zamiast przyjmować wartość zapisaną na stałe.
- Ustawienie go w edytorze nadpisuje motyw dla tej jednej karty, jak każde inne ustawienie karty.

Aby nadać wygląd wszystkim kartom Annuals naraz, ustaw te zmienne w sekcji `styles` motywu albo globalnie przez `card-mod`/własny CSS skierowany na `annuals-card`.

**Nazewnictwo.** Każda zmienna ma postać `--annuals-<scope>-<element>-<property>`:

| Część | Wartości |
| --- | --- |
| **scope** (zakres) | `card` (karta jako całość), `row` (wszystko w wierszu Listy), `timeline` (własne elementy układu Timeline), `status` (cztery kolory wspólne dla obu układów) |
| **element** | nazwa samego pola, w pełnym brzmieniu – `full-name-type-name`, `day-separator-label`, `vip-badge` |
| **property** (właściwość) | `color`, `background-color`, `size`, `weight`, `style`, `transform`, `decoration`, `spacing`, `width`, `image`, `opacity`, `repeat` |

## Spis zmiennych

Gdy wiersz wymienia właściwości czcionki razem (`-size` / `-weight` / …), każda jest osobną zmienną, np. `--annuals-row-name-size` i `--annuals-row-name-weight`.

Kolumnę **Od** czyta się tak: **3.0.0** – dokładnie ta nazwa działa od 3.0.0; **3.0.0 · zmieniona nazwa** – zmienna istniała już wtedy pod inną nazwą, zobacz tabele w części [Przejście z 3.0.0](#przejście-z-300); **3.1.0** – nowa, wcześniej nie było czego ustawiać. Wiersz z dwoma wydaniami ma dwie połówki, które pojawiły się w różnym czasie, i to wiersze odznak trzeba czytać uważnie.

### Karta

| Zmienna | Dotyczy | Wartość zastępcza | Od |
| --- | --- | --- | --- |
| `--annuals-card-title-color` | Kolor tekstu tytułu karty | dziedziczona | 3.0.0 |
| `--annuals-card-title-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` | Czcionka tytułu karty | `1.2em` / normalna | 3.0.0 · zmieniona nazwa |
| `--annuals-card-no-events-color` | [Tekst przy braku wydarzeń](../card/) | `--secondary-text-color` | 3.1.0 |
| `--annuals-card-no-events-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` | Czcionka tego tekstu | dziedziczona / normalna | 3.1.0 |
| `--annuals-card-background-color` / `-image` / `-size` / `-repeat` / `-opacity` | Tło karty | przezroczyste / brak | 3.0.0 · zmieniona nazwa |
| `--annuals-card-nav-label-color` | Okres na pasku [nawigacji kalendarza](../card-navigation/#nawigacja-kalendarza) | `--primary-text-color` | 3.3.0 |
| `--annuals-card-nav-label-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` | Czcionka tego okresu | `12px` / `500` | 3.3.0 |
| `--annuals-card-nav-button-color` / `-background-color` | Strzałki paska, przyciski trybu i przycisk kalendarza | `--secondary-text-color` / `--secondary-background-color` | 3.3.0 |
| `--annuals-card-nav-button-height` | Wysokość i najmniejsza szerokość każdego przycisku na pasku | `26px` | 3.3.0 |
| `--annuals-card-nav-button-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` | Litera na przyciskach Dzień, Tydzień, Miesiąc i Rok | `11px` / `500` | 3.3.0 |
| `--annuals-card-nav-active-color` / `-background-color` | Wybrany tryb oraz przycisk kalendarza, gdy fokus ma jego wybór daty | `--text-primary-color` / `--primary-color` | 3.3.0 |
| `--annuals-card-add-button-color` / `--annuals-card-edit-button-color` / `--annuals-card-delete-button-color` | **+** obok tytułu oraz ołówek i kosz w wierszu ([Dodawanie, edycja i usuwanie z poziomu karty](../card-navigation/#dodawanie-edycja-i-usuwanie-z-poziomu-karty)) | `--secondary-text-color` | 3.3.0 |
| `--annuals-card-add-button-hover-color` / `--annuals-card-edit-button-hover-color` / `--annuals-card-delete-button-hover-color` | Te same trzy, gdy wskaźnik jest nad nimi lub gdy mają fokus klawiatury | `--primary-color`, dla kosza `--error-color` | 3.3.0 |
| `--annuals-card-add-button-size` / `--annuals-card-edit-button-size` / `--annuals-card-delete-button-size` | Szerokość i wysokość tych trzech; znak się dopasowuje | `28px` dla **+**, `26px` dla dwóch w wierszu (`22px` na karcie kompaktowej lub minimalnej, `18px` na liście układu Timeline) | 3.3.0 |
| `--annuals-card-search-color` / `-background-color` / `-size` | [Pole wyszukiwania](../card-navigation/#pole-wyszukiwania) | `--primary-text-color` / `--secondary-background-color` / `12px` | 3.3.0 |

### Status – wspólne dla obu układów

| Zmienna | Dotyczy | Wartość zastępcza | Od |
| --- | --- | --- | --- |
| `--annuals-status-accent-color` | Wydarzenia bez szczególnego statusu | `--primary-text-color` | 3.0.0 · zmieniona nazwa |
| `--annuals-status-today-color` | Dzisiejsze wydarzenia | `--error-color` | 3.0.0 · zmieniona nazwa |
| `--annuals-status-soon-color` | Wydarzenia w progu „wkrótce” | `--warning-color` | 3.0.0 · zmieniona nazwa |
| `--annuals-status-past-color` | Minione wydarzenia | `--secondary-text-color` | 3.1.0 |

### Wiersz – układ Lista

| Zmienna | Dotyczy | Wartość zastępcza | Od |
| --- | --- | --- | --- |
| `--annuals-row-icon-color` | Jeden stały kolor dla ikon wszystkich wierszy | kolor statusu danego wiersza | 3.1.0 |
| `--annuals-row-name-color` + czcionka | [Kolumna Nazwa](../card-list/#kolumny-wiersza) | dziedziczona / normalna | 3.0.0 · zmieniona nazwa |
| `--annuals-row-last-name-color` + czcionka | Kolumna Nazwisko | dziedziczona / normalna | 3.0.0 · zmieniona nazwa |
| `--annuals-row-full-name-color` + czcionka | Kolumna Pełne imię i nazwisko | dziedziczona / normalna | 3.0.0 · zmieniona nazwa |
| `--annuals-row-type-color` + czcionka | Kolumna Typ | dziedziczona / normalna | 3.0.0 · zmieniona nazwa |
| `--annuals-row-info-name-color` / `--annuals-row-info-type-color` + czcionki | Dwa wiersze w kolumnie **Nazwa + typ** | dziedziczona / normalna | 3.1.0 |
| `--annuals-row-full-name-type-name-color` / `--annuals-row-full-name-type-type-color` + czcionki | Dwa wiersze w kolumnie **Pełne imię i nazwisko + typ** | dziedziczona / normalna | 3.1.0 |
| `--annuals-row-badge-color` / `--annuals-row-badge-background-color` + czcionka | Odznaka wystąpienia, tekst i pigułka | dziedziczona / `rgba(128, 128, 128, 0.25)` | 3.0.0 · zmieniona nazwa |
| `--annuals-row-when-color` + czcionka | Kolumna Odliczanie | dziedziczona / normalna | 3.0.0 · zmieniona nazwa |
| `--annuals-row-date-color` + czcionka | [Kolumna Data](../card-settings/#format-daty) | dziedziczona / normalna | 3.0.0 · zmieniona nazwa |
| `--annuals-row-custom-text-color` + czcionka | [Kolumna Własny tekst](../card-list/#kolumny-wiersza) | dziedziczona / normalna | 3.0.0 · zmieniona nazwa |
| `--annuals-row-date-block-weekday-color` / `-day-` / `-month-` + czcionki | Trzy wiersze kolumny [Blok daty](../card-list/#kolumny-wiersza) | drugorzędny / podstawowy / drugorzędny kolor tekstu | 3.1.0 |
| `--annuals-row-accent-bar-color` / `-width` | Kolumna [Pasek akcentu](../card-list/#kolumny-wiersza) | kolor danego wiersza / `3px` | 3.1.0 |
| `--annuals-row-calendar-color` + czcionka | Wspólna wartość zastępcza dla pól [wydarzenia z kalendarza zewnętrznego](../card-settings/#kalendarze-zewnętrzne) | `--secondary-text-color` | 3.0.0 · zmieniona nazwa |
| `--annuals-row-calendar-time-color` / `-location-` / `-description-` + czcionki | Te trzy pola, każde osobno | `--annuals-row-calendar-color` | 3.1.0 |
| `--annuals-row-highlight-past-color` / `-today-` / `-soon-` | Zabarwienie wiersza według statusu | `--secondary-text-color` / kolor odpowiedniego statusu | 3.0.0 · zmieniona nazwa |
| `--annuals-row-vip-badge-color` / `-background-color` | Odznaka VIP – gwiazdka i tarcza za nią | biały / `--error-color` | 3.1.0 / 3.0.0 |
| `--annuals-row-important-badge-color` / `-background-color` | Odznaka Important – znak i tarcza | biały / `--annuals-status-soon-color` | 3.1.0 / 3.0.0 |
| `--annuals-row-todo-badge-color` / `-background-color` | Pinezka [zadania](../card-settings/#zadania) – znak i tarcza | `--error-color` / przezroczysta | 3.0.0 / 3.1.0 |
| `--annuals-row-day-separator-color` / `-width` / `-style` | Linia [separatora dni](../card-list/#separatory-dni-tygodni-i-miesięcy) | `--primary-text-color` / `1px` / kropkowana | 3.1.0 |
| `--annuals-row-week-separator-…` / `--annuals-row-month-separator-…` | Te same trzy, osobno dla każdego okresu | przerywana / ciągła | 3.1.0 |
| `--annuals-row-day-separator-label-color` / `-background-color` + czcionka | [Etykieta](../card-list/#separatory-dni-tygodni-i-miesięcy) tej linii i jej tło | `--primary-text-color` / tło karty / `0.75em` | 3.1.0 |
| `--annuals-row-week-separator-label-…` / `--annuals-row-month-separator-label-…` | To samo, osobno dla każdego okresu | jak wyżej | 3.1.0 |

Trzy kolejne zapisuje w każdym wierszu sama karta, a nie odczytuje ich z motywu; są tu wymienione tylko po to, aby mogła je odczytać reguła `card-mod`: `--annuals-row-resolved-icon-color`, `--annuals-row-resolved-bar-color` i `--annuals-row-resolved-text-color` zawierają to, co ten wiersz ostatecznie przyjął po przejściu [całego łańcucha](../card-design/#kolory-wierszy). Ustawienie ich w motywie nie ma żadnego skutku.

### Timeline

| Zmienna | Dotyczy | Wartość zastępcza | Od |
| --- | --- | --- | --- |
| `--annuals-timeline-header-color` + czcionka | Zdanie w nagłówku | dziedziczona / normalna | 3.0.0 |
| `--annuals-timeline-tooltip-color` + czcionka | Dymek punktu | `--secondary-text-color` / normalna | 3.0.0 |
| `--annuals-timeline-list-color` + czcionka | Rozwijana lista Szczegóły | dziedziczona / normalna | 3.0.0 |
| `--annuals-timeline-button-color` + czcionka | Przycisk Szczegóły / Więcej | `--secondary-text-color` / normalna | 3.0.0 |
| `--annuals-timeline-line-color` / `-width` / `-style` | Pozioma oś | `--divider-color` / `4px` / ciągła | 3.0.0 |
| `--annuals-timeline-divider-color` / `-width` / `-style` | Pionowa linia między przeszłością a przyszłością | `--divider-color` / `4px` / ciągła | 3.0.0 |
| `--annuals-timeline-vip-badge-color` / `--annuals-timeline-important-badge-color` / `--annuals-timeline-todo-badge-color` | Gwiazdka VIP / znak Important / pinezka [zadania](../card-settings/#zadania), na punktach oraz w nagłówku i na liście Szczegóły | `--error-color` / `--annuals-status-soon-color` / `--error-color` | 3.0.0 · zmieniona nazwa |

## Przejście z 3.0.0

Wszystkie zmienne przeszły na ten schemat nazw, więc motyw napisany dla 3.0.0 wymaga aktualizacji nazw Annuals. W konfiguracji samej karty nic się nie zmieniło i żadna karta nie wygląda inaczej – zmieniły się tylko nazwy, do których odwołuje się motyw lub reguła `card-mod`. Jak wygląda sytuacja:

| | |
| --- | --- |
| **83 nazwy bez zmian** | każda `--annuals-row-<field>-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing`, a także `--annuals-card-title-color` oraz cztery zmienne tekstu i linii układu Timeline. Nic nie trzeba robić. |
| **40 zmienionych nazw** | wymienione poniżej. |
| **125 nowych nazw** | oznaczone *3.1.0* w [spisie zmiennych](#spis-zmiennych). |

> **Dwie z nich zmieniły znaczenie, a nie tylko pisownię.** W 3.0.0 `--annuals-vip-badge-color` i `--annuals-important-badge-color` kolorowały **tarczę** za odznaką, a symbol na niej był zawsze biały. W 3.1.0 obie połówki są rozdzielone, a nazwa bez `background` to **symbol**. Te dwie muszą więc stać się `--annuals-row-vip-badge-background-color` i `--annuals-row-important-badge-background-color` – zwróć uwagę na **background** w środku. Samo dodanie zakresu `row` sprawiłoby, że niepostrzeżenie kolorowana byłaby druga połówka. Odznaki zadania to nie dotyczy: jej `-color` zawsze oznaczał symbol i nadal tak jest.

**Wszystkie 40 zmian nazw**

**Kolory statusu zyskują zakres `status`**

| 3.0.0 | 3.1.0 |
| --- | --- |
| `--annuals-accent-color` | `--annuals-status-accent-color` |
| `--annuals-soon-color` | `--annuals-status-soon-color` |
| `--annuals-today-color` | `--annuals-status-today-color` |

**Własny tytuł i tło karty zyskują zakres `card`**

| 3.0.0 | 3.1.0 |
| --- | --- |
| `--annuals-bg-color` | `--annuals-card-background-color` |
| `--annuals-bg-image` | `--annuals-card-background-image` |
| `--annuals-bg-opacity` | `--annuals-card-background-opacity` |
| `--annuals-bg-repeat` | `--annuals-card-background-repeat` |
| `--annuals-bg-size` | `--annuals-card-background-size` |
| `--annuals-title-decoration` | `--annuals-card-title-decoration` |
| `--annuals-title-size` | `--annuals-card-title-size` |
| `--annuals-title-spacing` | `--annuals-card-title-spacing` |
| `--annuals-title-style` | `--annuals-card-title-style` |
| `--annuals-title-transform` | `--annuals-card-title-transform` |
| `--annuals-title-weight` | `--annuals-card-title-weight` |

**Pola wiersza zyskują zakres `row`, który ich właściwości czcionki już miały**

| 3.0.0 | 3.1.0 |
| --- | --- |
| `--annuals-badge-bg-color` | `--annuals-row-badge-background-color` |
| `--annuals-badge-color` | `--annuals-row-badge-color` |
| `--annuals-calendar-color` | `--annuals-row-calendar-color` |
| `--annuals-date-color` | `--annuals-row-date-color` |
| `--annuals-full-name-color` | `--annuals-row-full-name-color` |
| `--annuals-highlight-past-color` | `--annuals-row-highlight-past-color` |
| `--annuals-highlight-soon-color` | `--annuals-row-highlight-soon-color` |
| `--annuals-highlight-today-color` | `--annuals-row-highlight-today-color` |
| `--annuals-last-name-color` | `--annuals-row-last-name-color` |
| `--annuals-name-color` | `--annuals-row-name-color` |
| `--annuals-row-template` | `--annuals-row-grid-template` |
| `--annuals-row-text-decoration` | `--annuals-row-custom-text-decoration` |
| `--annuals-row-text-size` | `--annuals-row-custom-text-size` |
| `--annuals-row-text-spacing` | `--annuals-row-custom-text-spacing` |
| `--annuals-row-text-style` | `--annuals-row-custom-text-style` |
| `--annuals-row-text-transform` | `--annuals-row-custom-text-transform` |
| `--annuals-row-text-weight` | `--annuals-row-custom-text-weight` |
| `--annuals-text-color` | `--annuals-row-custom-text-color` |
| `--annuals-type-color` | `--annuals-row-type-color` |
| `--annuals-when-color` | `--annuals-row-when-color` |

**W odznakach Timeline układ stoi na początku, jak w każdej innej zmiennej timeline**

| 3.0.0 | 3.1.0 |
| --- | --- |
| `--annuals-important-badge-timeline-color` | `--annuals-timeline-important-badge-color` |
| `--annuals-todo-badge-timeline-color` | `--annuals-timeline-todo-badge-color` |
| `--annuals-vip-badge-timeline-color` | `--annuals-timeline-vip-badge-color` |

**Obie połówki odznaki noszą teraz nazwę tego, co kolorują**

| 3.0.0 | 3.1.0 |
| --- | --- |
| `--annuals-important-badge-color` | `--annuals-row-important-badge-background-color` |
| `--annuals-todo-badge-color` | `--annuals-row-todo-badge-color` |
| `--annuals-vip-badge-color` | `--annuals-row-vip-badge-background-color` |
