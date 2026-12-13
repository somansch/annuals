---
title: "Święta"
description: "Import świąt wybranego kraju, ferie szkolne i nazwy w twoim języku."
---

Znajdź **wpis centrum „Ustawienia Annuals”** w **Ustawienia → Urządzenia oraz usługi → Annuals**, kliknij **Konfiguruj** i wybierz **„Importuj wydarzenia” → „Święta”**. Annuals używa biblioteki Pythona [`holidays`](https://pypi.org/project/holidays/) – jest już zależnością tej integracji, nie trzeba jej osobno pobierać – która obejmuje **ponad 250 krajów i terytoriów oraz ponad 150 języków** nazw świąt, więc święta większości krajów są dostępne od razu. Lista oferuje 249 z nich, które rozpoznaje wybór kraju w samym Home Assistant – Wielka Brytania występuje jako `GB` (jej kod ISO), a nie jako alias `UK` z biblioteki, a Kosowo jest niedostępne, bo w ogóle nie ma oficjalnego kodu dwuliterowego.

Kreator ma trzy kroki:

1. **Kraj** – wybierz z pełnej listy obsługiwanej przez bibliotekę `holidays`.
2. **Co zaimportować dla tego kraju** – pięć wyborów:
   - **Która data**: **rzeczywista data** każdego święta, **data zastępcza**, w której faktycznie się je obchodzi, albo obie jako osobne wydarzenia. Domyślnie tylko rzeczywista. Wiele krajów przenosi święto wypadające w weekend na najbliższy dzień roboczy – federalne święto USA wypadające w sobotę obchodzi się w poprzedzający piątek.
   - **Które części wielodniowej przerwy**, dla krajów, które je mają – zobacz [Ferie szkolne](#ferie-szkolne-i-inne-przerwy-wielodniowe) poniżej.
   - **Regiony (województwa/prowincje)**: zostaw puste, aby uwzględnić tylko święta ogólnokrajowe; wybranie regionów dodaje ich własne święta.
   - **Kategorie**, takie jak `public`, `bank`, `school` czy `catholic`. To, które są dostępne, zależy wyłącznie od tego, co udostępniają dane o świętach danego kraju – zobacz tabelę poniżej.
   - **Język** nazw świąt, także zależny od kraju.

   Niektóre kategorie istnieją tylko dla niektórych regionów – indyjska *Opcjonalne (dla kobiet)* dotyczy wyłącznie stanu Himachal Pradesh, a niemieckie ferie szkolne są ustalane w każdym kraju związkowym osobno. Gdy wybierzesz taką kategorię bez jednego z tych regionów, krok o tym poinformuje i wymieni regiony, które ją mają, zamiast przejść dalej i niczego nie zaimportować.
3. **Które święta** – każde święto wynikające z tych wyborów, z najbliższą datą (`Thanksgiving Day - 26.11.2026`), w kolejności występowania i z polem wyboru przy każdym. Importowane są tylko zaznaczone. Gdy wybrano kilka kategorii, kategoria każdego święta jest podana w nawiasie. Odznaczenie święta, które już jest w Annuals, pozostawia je bez zmian; do usuwania służy **Usuń wydarzenia → Święta**.

Święto obchodzone w całym kraju jest zapisywane **raz**, bez regionu, niezależnie od tego, ile regionów tego kraju zaimportujesz; osobno dla regionu trzymane są tylko święta, które ma on na wyłączność. Import Kalifornii i Utah daje więc jedno Thanksgiving oraz Cesar Chavez Day dla Kalifornii i Pioneer Day dla Utah.

| Kategoria | Znaczenie |
|---|---|
| Państwowe | Ustawowe święta ogólnokrajowe |
| Bankowe | Dni wolne w bankach |
| Urzędowe | Zamknięte urzędy państwowe i administracja |
| Szkolne | Ferie i przerwy szkolne (wielodniowe, np. wakacje letnie – zobacz [Ferie szkolne](#ferie-szkolne-i-inne-przerwy-wielodniowe)) |
| Opcjonalne | Święta opcjonalne, do wyboru |
| Opcjonalne (dla kobiet) | Święta opcjonalne tylko dla pracownic (Indie: Himachal Pradesh – Raksha Bandhan, Karwa Chouth, Bhai Duj) |
| Nieoficjalne | Obchodzone, ale nieustanowione prawem |
| De facto | Faktycznie obchodzone w całym kraju, bez formalnego statusu prawnego (np. Szwajcaria, Szwecja) |
| Pół dnia | Święto trwające pół dnia |
| Wojskowe | Dni obchodzone w wojsku |
| Dzień roboczy | Dzień pracujący mimo sąsiedztwa święta (dzień odpracowywany) |
| Katolickie / Chrześcijańskie / Protestanckie / Prawosławne / Żydowskie / Islamskie / Hinduskie / Sabejskie / Jazydzkie | Święta religijne |
| Albańskie / Ormiańskie / Bośniackie / Romskie / Serbskie / Tureckie / Wołoskie | Święta społeczności etnicznych i mniejszości (głównie wieloetniczny kalendarz Macedonii Północnej) |

To, które kategorie są dostępne dla danego kraju, zależy wyłącznie od tego, co udostępniają jego dane w bibliotece `holidays` – większość krajów ma tylko Państwowe (i czasem Bankowe/Szkolne); wymienione wyżej kategorie etniczne i mniejszościowe to rzadkie wyjątki pojedynczych krajów.

Ponowne uruchomienie kreatora później dla tego samego kraju (i regionu) aktualizuje zaznaczone wydarzenia, które już istnieją, zamiast tworzyć duplikaty. Święto, które kraj w międzyczasie dodał, pojawia się na liście odznaczone – zaznacz je, aby je dodać. Wynik mówi, co jest czym, np. `16 holiday event(s) queued for US (7 new, 9 updated)`. Święto jest dopasowywane po nazwie w domyślnym języku biblioteki, bez względu na wielkość liter – biblioteka czasem zmienia w nazwie same wielkie litery i nic więcej (pięć z dziesięciu holenderskich świąt państwowych zmieniło się tak między dwoma wydaniami), przez co ponowny import dodawał dawniej drugą kopię każdego z nich. Jeśli taka para już istnieje, pierwsze uruchomienie po aktualizacji do v3.2.0 zachowuje wersję z wielkimi literami, przenosi na nią wpisane przez ciebie nazwy świąt i usuwa drugą, wymieniając obie w dzienniku.

Wybranie **kilku kategorii naraz zawsze dawało jeden wpis na święto** tam, gdzie obejmują tę samą datę – biblioteka umieszcza święto ustawowe zarówno w *public*, jak i w *government*, często pod inną nazwą w każdej z nich. Od v3.2.0 dotyczy to także kategorii importowanych jedna po drugiej oraz kategorii już zaimportowanych: **pierwszeństwo ma public**. Święto państwowe zastępuje wszystko inne w swoim dniu, import innej kategorii jest pomijany tam, gdzie coś już ten dzień zajmuje, a między dwiema kategoriami innymi niż public zostaje ta zaimportowana wcześniej. Nie dotyczy to wielodniowych przerw szkolnych ani wpisu święta z dopiskiem *(observed)*, który jest celowo oddzielony od daty rzeczywistej.

## Ferie szkolne i inne przerwy wielodniowe

![Karta z początkiem i końcem ferii szkolnych dwóch niemieckich krajów związkowych oraz początkiem i końcem wielodniowego wyjazdu wakacyjnego](../../../assets/docs/annuals-card-holiday-school-and-vacation.png)

Większość świąt trwa jeden dzień. Ferie szkolne nie, a import traktuje je jako przerwy, którymi są. O tym, co dostaniesz, decydują trzy pola wyboru, w dowolnej kombinacji:

| Opcja | Tworzy | Domyślnie |
|---|---|---|
| **Importuj pierwszy dzień ferii** | `Summer Break (start)` | Włączone |
| **Importuj ostatni dzień ferii** | `Summer Break (end)` | Wyłączone |
| **Importuj każdy dzień ferii** | `Summer Break (day 1)` … `(day 45)`, po jednym wydarzeniu | Wyłączone |

Te dopiski są tłumaczone na język samego Home Assistant – niemiecki serwer pisze `(Beginn)`, `(Ende)`, `(Tag 3)`. Brzmienie jest ustalane w chwili tworzenia wpisu, więc późniejsza zmiana języka serwera nie zmienia nazw wydarzeń, które już masz.

Opcje pojawiają się tylko dla krajów, których dane o świętach rzeczywiście zawierają takie przerwy – w praktyce dla tych kilku, które mają kategorię **Szkolne**. Wszystko inne importuje się dokładnie jak dotąd.

**Pierwszy i ostatni dzień są obliczane, a nie brane z danych.** Kalendarz szkolny wymienia tylko dni szkolne: bawarskie ferie jesienne 2026 są podane jako pon. 2 lis. do pt. 6 lis. Lekcje kończą się jednak w piątek wcześniej, a zaczynają znów w następny poniedziałek, więc przerwa trwa naprawdę od sob. 31 paź. do niedz. 8 lis. – i to właśnie jest importowane. Pierwszy dzień znajduje się, licząc wstecz przez weekend i przylegające święta, a ostatni tak samo w przód. Weekend pochodzi z danych samego kraju, a nie z założenia, że to sobota i niedziela, więc izraelski weekend piątek/sobota także daje poprawne daty. Dołączane jest również święto sąsiadujące z przerwą: berlińska przerwa podana jako sam piątek po Wniebowstąpieniu jest importowana od czwartku do niedzieli, ponieważ czwartek to Wniebowstąpienie.

**Jedna nazwa może obejmować kilka przerw.** Bawaria zapisuje zarówno przerwę lutową, jak i wielkanocną jako `Oster-/Frühjahrsferien`; każdy niemiecki kraj związkowy zapisuje koniec jednych ferii bożonarodzeniowych i początek następnych jako `Weihnachtsferien`. Przerwy są więc wykrywane jako ciągi kolejnych dni, a nie po nazwie, a przerwa przechodząca przez Nowy Rok pozostaje jedną przerwą i nie jest dzielona 1 stycznia. Nie dzieli jej też święto *wewnątrz* przerwy, choć nie jest dniem szkolnym i dlatego nie ma go na liście – ferie wielkanocne w Badenii-Wirtembergii mają w środku Wielki Piątek, weekend i Poniedziałek Wielkanocny. Dwie przerwy powstają dopiero wtedy, gdy między nimi jest zwykły dzień roboczy.

**Połączone nazwy są rozdzielane.** Gdy dwie przerwy mają wspólną złożoną nazwę, każda dostaje własną: `Oster-/Frühjahrsferien` staje się `Osterferien` i `Frühjahrsferien`, a po angielsku `Easter/Spring Break` staje się `Easter Break` i `Spring Break`. O tym, która część należy do której przerwy, decydują święta, które przerwa rzeczywiście zawiera, nigdy kolejność zapisu – Bawaria pisze najpierw o Wielkanocy, ale to *późniejsza* przerwa jest wielkanocna, a lutowa wiosenna. Przerwa bez żadnego święta dostaje tę część, której żadne święto nigdzie nie wiąże; dlatego bawarska przerwa lutowa i hamburska marcowa wychodzą jako `Frühjahrsferien`. Gdy język buduje nazwę złożoną odwrotnie – ukraiński i tajski stawiają wspólne słowo na początku, a ukośnikiem dzielą końcówkę – nazwa pozostaje w całości, zamiast zostać błędnie podzielona. Przerwy, których nie da się w ten sposób rozróżnić, zachowują połączoną nazwę z numerem `(2)`, `(3)`.

Zrzut ekranu powyżej to jedna karta, która pokazuje to wszystko naraz – ferie szkolne Bawarii i Badenii-Wirtembergii zaimportowane z zaznaczonym **pierwszym dniem** i **ostatnim dniem**, do tego wielodniowy wyjazd wakacyjny ([Wydarzenia trwające kilka dni](../one-time/#wydarzenia-trwające-kilka-dni)) oraz, pod nazwą *Vacation*, zwykłe jednodniowe wydarzenie jednorazowe, które nie ma dopisku, bo nie ma czego rozróżniać. Warto zwrócić uwagę na dwa szczegóły:

- **Oba kraje związkowe różnią się tam, gdzie naprawdę się różnią.** Ich ferie jesienne zaczynają się w odstępie tygodnia (24 paź. i 31 paź.), a bożonarodzeniowe w odstępie jednego dnia (23 gru. i 24 gru.), więc pozostają osobnymi wierszami. Jednak obie przerwy bożonarodzeniowe *kończą się* w tę samą niedzielę i przy włączonej opcji *Scal święta wspólne dla wielu krajów* ten jeden wiersz wymienia oba miejsca: `DE (Baden-Württemberg) · DE (Bayern)`. Scalanie odbywa się dla każdej części przerwy, a nie dla całej przerwy.
- **Każda data jest obliczona, żadna nie pochodzi z listy.** Sob. 24 paź., sob. 31 paź., niedz. 1 lis., niedz. 8 lis. – same dni weekendu, żaden nie jest dniem szkolnym i żadnego nie ma w bazie świąt. To dni, w których ferie naprawdę się zaczynają i kończą.

> **Uwaga:** Jeśli ferie szkolne zostały zaimportowane we wcześniejszej wersji, zaimportuj ponownie ten sam kraj i region: wpisy są aktualizowane w miejscu i przechodzą z pierwszego wymienionego dnia szkolnego na dzień, w którym ferie naprawdę się zaczynają. Nic się nie duplikuje i niczego nie trzeba wcześniej usuwać.

## Nazwy świąt w twoim języku

Każde zaimportowane święto zachowuje nazwę, pod którą je zaimportowano. Jeśli biblioteka `holidays` nie ma tłumaczenia na twój język – albo po prostu wolisz inne brzmienie – użyj **Konfiguruj** przy tym święcie i wybierz **Nazwa i tłumaczenia**: wybierz język, wpisz nazwę, gotowe. Zaimportowaną nazwę także można edytować, więc `Assumption Day` może stać się `Assumption of Mary`.

Dzień giełdowy ma tam dwa pola, po jednym na każde brzmienie: **Nazwa**, czyli status rynku (`European Central Bank closed`), wstępnie wypełniona tak, jak Annuals formułuje ją w wybranym języku, oraz **Powód**, czyli święto, w które ten dzień wypada (`New Year's Day`). Karta pokazuje każde z nich w języku patrzącej osoby, jeśli je w nim wpisano.

Nazwy te mają własny plik CSV do eksportu i importu, oddzielny od eksportu wydarzeń: **Konfiguruj → Tłumaczenia świąt**. Są w nim tylko święta, którym rzeczywiście nadano nazwę. Jego kolumny to `country,subdivision,category,holiday_key,observed,language,name,status` – dla dnia giełdowego `name` to powód, a `status` jego własna nazwa, dla święta `status` pozostaje puste. Plik z czasów, gdy kolumny `status` jeszcze nie było, importuje się tak jak zawsze.

Nadanie tej samej nazwy wersjom jednego święta z kilku krajów pozwala też karcie zwinąć je w jeden wiersz – zobacz [Święta z kilku miejsc](../card-settings/#święta-z-kilku-miejsc).
