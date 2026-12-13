---
title: "Konfiguracja"
description: "Od instalacji do pierwszego wydarzenia na panelu."
---

Gdy po raz pierwszy przejdziesz do **Ustawienia → Urządzenia oraz usługi → Dodaj integrację → „Annuals”**, powstaje tylko **wpis centrum „Ustawienia Annuals”** i jego wspólne kalendarze – nie ma jeszcze formularza wydarzenia ani niczego do wypełnienia. Wydarzenia dodasz później, pojedynczo albo wszystkie naraz ([Ustawienia Annuals](../settings/)).

## Szybki start

1. **Zainstaluj** przez [Marketplace (HACS)](../installation/#marketplace-hacs) (lub [ręcznie](../installation/#ręcznie)).
2. **Ustawienia → Urządzenia oraz usługi → Dodaj integrację → „Annuals”** – to tworzy tylko wspólne centrum „Ustawienia Annuals”, jeszcze bez formularza wydarzenia.
3. Otwórz nowy kafelek **„Annuals”** i kliknij **Dodaj wpis**, aby utworzyć pierwsze wydarzenie – nazwa, typ (np. Urodziny) oraz dzień i miesiąc (rok opcjonalnie) ([Dodawanie wydarzenia](../events/)). Powtórz to dla każdego wydarzenia, wczytaj całą listę naraz przez import [CSV](../import-csv/), [ICS](../import-calendar/#kalendarz-ics) lub [vCard](../import-calendar/#plik-vcard-vcf) albo dodaj [święta](../holidays/) wybranego kraju.
4. Umieść wydarzenia na panelu, na jeden z dwóch sposobów:
   - Dodaj utworzone encje `calendar.annuals_*` do [wbudowanej karty Kalendarz](../card/#wbudowana-karta-kalendarz) albo do dowolnej innej istniejącej karty, która obsługuje encje kalendarza.
   - Albo użyj [własnej karty panelu](../card/), stworzonej specjalnie do widoku listy, kompaktowego i osi czasu, i w razie potrzeby dodaj do niej także swoje istniejące kalendarze ([Kalendarze zewnętrzne](../card-settings/#kalendarze-zewnętrzne)).
5. Chcesz dostać przypomnienie z wyprzedzeniem, zamiast tylko sprawdzać? Zaimportuj dołączony [schemat przypomnień](../blueprint/) i utwórz z niego automatyzację – bez YAML.
