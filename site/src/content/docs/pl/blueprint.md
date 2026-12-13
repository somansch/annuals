---
title: "Schemat przypomnień"
description: "Przypomnienia z wyprzedzeniem, bez pisania YAML."
---

Gotowy do użycia [schemat](https://github.com/somansch/annuals/blob/main/blueprints/automation/annuals/annual_reminders.yaml) automatyzacji obsługuje typowy przypadek „przypomnij mi z wyprzedzeniem” bez samodzielnego pisania YAML:

[![Otwórz swój Home Assistant i pokaż okno importu schematu z wypełnionym konkretnym schematem.](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fraw.githubusercontent.com%2Fsomansch%2Fannuals%2Fmain%2Fblueprints%2Fautomation%2Fannuals%2Fannual_reminders.yaml)

- **Wybierz** ręcznie ułożoną listę wydarzeń albo wszystkie wydarzenia jednego lub kilku typów (np. wszystkie urodziny i rocznice ślubu) – bez wymieniania encji po kolei i bez aktualizowania automatyzacji po dodaniu nowego wydarzenia.
- **Filtr** według VIP i/lub Important, każdy ustawiany niezależnie na „musi być” (must be) lub „NIE może być” (must NOT be) – a gdy oba są aktywne, wybierasz, czy muszą pasować razem (AND), czy wystarczy jeden z nich (OR).
- **Wydarzenia wielodniowe (Multi-day events)**: dla wydarzenia jednorazowego z datą zakończenia (wyjazd wakacyjny, konferencja) odliczaj do dnia, w którym się zaczyna, do dnia, w którym się kończy, albo do obu – za każdym razem z tymi samymi progami „dni przed”. Przypomnienie o końcu dostaje własne zadanie, więc odhaczenie „spakować walizki” nie połyka przypomnienia o powrocie do domu.
- **Filtry świąt (Holiday filters)** według **kategorii** (Państwowe, Szkolne, Bankowe, …) i według tego, która **część wielodniowej przerwy** może przypominać – początek, koniec czy poszczególne dni. Wszystko, czego filtr nie dotyczy, przechodzi przez niego, więc *Państwowe + Szkolne* z *Początek przerwy (Start of the break)* przypomina o każdym święcie państwowym, a o feriach szkolnych tylko w dniu ich rozpoczęcia, a nie w każdy z czterdziestu pięciu dni. Oba to zwykłe filtry zawężające i nie wchodzą do logiki AND-OR dla VIP i Important.
- **Kilka terminów naraz**, np. `7,1,0` na tydzień wcześniej, dzień wcześniej i sam dzień – każdy to jednorazowe przypomnienie, a nie powtarzające się ponaglanie.
- **Powiadomienia w dowolnym miejscu**, każde w osobnej zwijanej sekcji – łącz je dowolnie:
  - **Powiadomienie w aplikacji mobilnej (Mobile App Notify)**: push na jedno lub więcej urządzeń przez Companion App, każde z przyciskiem „Gotowe” (Done) do dotknięcia – i ze zdjęciem osoby, jeśli wydarzenie je ma (zobacz **Osoba** w [Dodawanie wydarzenia](../events/)).
  - **Powiadomienia (Notifications)**: pokaż je pod dzwonkiem powiadomień Home Assistant i/lub aktualizuj pomocnika ze statusem na panelu (`input_text`) dla karty Markdown lub Encje.
  - **Komunikat głosowy (Text-to-Speech Announcement)**: odczytaj przypomnienie na jednym lub kilku odtwarzaczach multimedialnych przez dowolny silnik TTS – kilka przypomnień z tego samego dnia jest odczytywanych jedno po drugim, nigdy naraz.
  - **Własne akcje (Custom Actions)**: wszystko inne w zwykłym edytorze akcji – e-mail/SMTP, WhatsApp/Telegram/Signal/ntfy, cokolwiek.
- **Własny tekst**: tytuł i treść powiadomienia to szablony, które możesz edytować, ze zmiennymi dla nazwy wydarzenia, typu, numeru wystąpienia, liczby pozostałych dni i innych – typ wydarzenia i fraza odliczania (`{{ ev_type }}`, `{{ reminder_message }}`) są już przetłumaczone na język ustawiony w Home Assistant.
- **Opcjonalne śledzenie na liście zadań**: każde przypadające przypomnienie staje się zadaniem na wybranej liście, z gotowym tytułem powiadomienia jako treścią – termin (data i godzina) oraz opis są ustawiane automatycznie na podstawie daty wydarzenia i treści powiadomienia, więc nie trzeba niczego dodatkowo wypełniać. Ukończenie go (na liście, przyciskiem „Gotowe” (Done) w powiadomieniu na telefonie albo prosto z [karty panelu](../card-settings/#zadania)) załatwia przypomnienie na dobre: po odhaczeniu to wydarzenie jest pomijane także przez wszystkie powyższe kanały i nie tworzy go ponownie późniejszy termin ani ręczne uruchomienie.

Pełne szczegóły każdej opcji znajdziesz w opisach pól samego schematu (widocznych podczas tworzenia z niego automatyzacji).
