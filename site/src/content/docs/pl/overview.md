---
title: "Przegląd"
description: "Co robi Annuals i do czego się przydaje."
---

![Sześć odsłon tych samych wydarzeń obok siebie: lista z polem wyszukiwania, Timeline, jednowierszowa karta kompaktowa, wiersz minimalny, śledzone zadania oraz terminarz, którego pasek nawigacji kalendarza stoi nad blokami daty, po jednym na każdy dzień](../../../assets/docs/annuals-card-summary.png)

Pamiętanie o urodzinach, świętach, rocznicach i innych corocznych datach oznacza zwykle albo osobną aplikację, do której trzeba pamiętać, żeby zajrzeć, albo wpis w kalendarzu, który mówi tylko „urodziny Anny”, ale nie to, że w tym roku są to jej 30. urodziny. Annuals przenosi to do Home Assistant, dzięki czemu daty mogą pojawić się na twoim panelu, zasilać istniejące automatyzacje powiadomień i odpowiadać na pytanie „ile dni zostało do X i który to już raz” – bez corocznego ręcznego pilnowania.

## Do czego się przydaje

- **Nigdy więcej nie przegapisz urodzin ani rocznicy** – powiadomienie rano w dniu wydarzenia albo tydzień przed okrągłą datą, przez sposób powiadamiania, którego już używasz (aplikacja mobilna, Alexa, TTS, cokolwiek masz), albo przez dołączony [schemat przypomnień](blueprint/), który ustawi to za ciebie bez YAML.
- **Od razu widać, który to już raz** – „Anna kończy 30 lat” zamiast samego „urodziny Anny”, obliczane automatycznie na podstawie roku wpisanego jeden raz.
- **Więcej niż urodziny** – święta, imieniny, rocznice ślubu, rocznice śmierci, urodziny zwierzaków, jubileusze pracy albo cokolwiek własnego, a każdy typ ma własną ikonę i zbiorczy kalendarz.
- **Import świąt całego kraju** w kilka kliknięć, z podziałem na kategorie (państwowe, bankowe, ferie szkolne, religijne, ...) – i z wyborem dokładnie tych, które chcesz.
- **Wiadomo, kiedy giełda jest zamknięta** – zaimportuj dni, w które Nowy Jork, Londyn, Frankfurt, Tokio lub inny rynek jest zamknięty albo kończy wcześniej, jako [dni giełdowe](stock-exchange/) z własnym kalendarzem: *New York Stock Exchange zamknięta od 13:00* w dzień po Thanksgiving.
- **Wyróżnij to, co najważniejsze** – oznacz najbliższą rodzinę jako **VIP**, aby zawsze rzucała się w oczy, a okrągłe jubileusze (18., 30., 50., ...) niech same oznaczają się jako **Important**, zarówno na dołączonej karcie panelu, jak i w twoich automatyzacjach.
- **Cała lista kontaktów naraz** przez import z CSV, kalendarza ICS lub vCard, zamiast dodawania wpisów jeden po drugim.
- **Odliczanie do pojedynczej daty, która się nie powtórzy** – zarezerwowany urlop, wizyta, termin dostawy – jako **wydarzenie jednorazowe**, które samo znika dzień po swoim upływie.
- **Widać, co jeszcze zostało do zrobienia** – wskaż karcie swoje listy zadań, a każde wydarzenie z otwartym zadaniem dostanie na ikonie odznakę z pinezką, którą można kliknąć, aby odhaczyć zadanie ([Zadania](card-settings/#zadania)).
- **Wszystko w jednym miejscu** – osadź istniejące kalendarze Home Assistant (Google, CalDAV, kalendarz lokalny, ...) obok własnych wydarzeń Annuals na tej samej karcie, jako listę wierszy, zwięzłe jednowierszowe zdanie albo poziomą oś czasu.

## Jak to działa

Annuals śledzi wydarzenia powtarzające się co roku – urodziny, święta, rocznice, imieniny, rocznice ślubu, rocznice śmierci i cokolwiek własnego – i dla każdego podaje, ile dni zostało do następnego wystąpienia i które to będzie z kolei (np. czyjeś 30. urodziny).

Każde wydarzenie jest osobnym wpisem konfiguracji, zgodnie z tym samym wzorcem, którego Home Assistant używa dla integracji typu „pomocnik” (Generic Thermostat, Threshold, Derivative, ...). Dzięki temu późniejsze znalezienie i edycja konkretnego wydarzenia nie wymaga osobnej wyszukiwarki w tej integracji – **Ustawienia → Urządzenia oraz usługi** mają już pole wyszukiwania, a kliknięcie **Konfiguruj** przy wpisie otwiera wypełniony formularz tego jednego wydarzenia, gotowy do edycji.

**Masz pytania, uwagi albo po prostu chcesz zobaczyć, co robią z tym inni?** Dołącz do dyskusji w [wątku na forum Home Assistant Community](https://community.home-assistant.io/t/annuals-more-than-just-a-birthday-tracker/1017120).
