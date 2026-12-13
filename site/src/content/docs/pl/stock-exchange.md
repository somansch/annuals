---
title: "Dni giełdowe"
description: "Dni, w które giełda jest zamknięta lub kończy wcześniej."
---

Giełda nie zamyka się w święta danego kraju, tylko ma własny kalendarz. New York Stock Exchange prowadzi handel w Columbus Day i Veterans Day, ale jest zamknięta w Wielki Piątek, a wcześniej – o 13:00 – kończy w dzień po Thanksgiving i w Wigilię. Annuals importuje te dni jako osobny typ wydarzenia, **Giełda**: to nie są święta, więc mają własny kalendarz (`calendar.annuals_market`), własną pozycję w filtrze typów na karcie i własne brzmienie.

![Dni giełdowe na karcie: Nowy Jork zamknięty w Thanksgiving Day i kończący o 13:00 następnego dnia oraz w Wigilię, Sydney kończące wcześniej i Londyn o 12:30 w Wigilię, a Europejski Bank Centralny zamknięty w Boże Narodzenie i Nowy Rok](../../../assets/docs/annuals-stock-exchange.png)

Wybierz **„Importuj wydarzenia” → „Giełdy”**, a potem jeden z rynków, dla których biblioteka `holidays` ma kalendarz – Nowy Jork, Nasdaq, Chicago, Toronto, Londyn, Frankfurt, Zurych, Tokio, Hongkong, Sydney i inne, wymienione z nazwy i z kodem rynku (`New York Stock Exchange (XNYS)`). Jeśli rynek daje wybór, następny krok pyta, jakie rodzaje dni zaimportować i w jakim języku mają być ich nazwy. Dostępne są tylko te rodzaje, które dany rynek ma w tym roku – Sydney nadal wymienia dni bez rozliczenia, ale od 2017 roku żadnego nie było, więc oferuje tylko *Zamknięta* i *Skrócona sesja*:

| Rodzaj | Znaczenie |
|---|---|
| Zamknięta | Rynek nie prowadzi handlu. |
| Skrócona sesja | Rynek prowadzi handel, ale kończy wcześniej – dane mówią kiedy, np. `Christmas Eve (markets close at 1:00pm)`. |
| Bez rozliczenia | Rynek prowadzi handel, ale tego dnia nic nie jest rozliczane (Buenos Aires). |

Rynek z tylko jednym rodzajem dni i jednym językiem – kalendarz TARGET Europejskiego Banku Centralnego – pomija ten krok. Ostatni krok to taka sama lista jak przy świętach: każdy dzień z najbliższą datą i polem wyboru.

Każdy dzień jest nazwany tym, czym jest dla rynku – `New York Stock Exchange closed`, `New York Stock Exchange closes at 1:00 PM`, `Australian Securities Exchange closes early`, gdy dane nie podają godziny – w języku, w którym działa Home Assistant w chwili importu rynku. Święto, w które wypada, to jego **powód**, i to właśnie karta pokazuje w miejscu typu: *Thanksgiving Day*, *Christmas Eve*. Wiersz mówi więc, co się dzieje, nawet gdy karta pokazuje samą nazwę, a dzień rynku nigdy nie wygląda jak święto obok niego. Kod rynku stoi tam, gdzie święto ma swój kraj (`XNYS`). Sensory to `sensor.annuals_market_<code>_<reason>` – `name` to status, `reason` święto, `category` przyjmuje wartość `public`, `half_day` lub `restricted_settlement`, a `country` zawiera kod rynku – a kalendarz podaje dzień jako `New York Stock Exchange closed (Thanksgiving Day)`. **Usuń wydarzenia → Giełdy** usuwa je z powrotem, po jednym rynku lub wszystkie naraz.
