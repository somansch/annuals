---
title: "Een evenement toevoegen"
description: "De soorten evenementen, hun velden, en datums die een regel of een interval volgen."
---

Klik onder **Instellingen → Apparaten en diensten** op de integratietegel **"Annuals"** om de lijst met bestaande items te openen, en dan op **Item toevoegen** - één keer per evenement. (Door **Integratie toevoegen** ga je maar één keer, bij het [instellen](../setup/); elk evenement daarna voeg je toe vanuit de tegel "Annuals".)

Het eerste scherm vraagt **wat voor evenement dit is**, omdat het antwoord bepaalt wat het formulier erna moet vragen:

| | Soort | Omvat |
|---|---|---|
| 🎂 | **Een jaarlijkse datum van iemand** | Verjaardag, Jaardag, Naamdag, Trouwdag, Sterfdag, Verjaardag huisdier, Werkjubileum |
| ⏳ | **Een eenmalig evenement** | Eenmalig evenement - één datum, automatisch verwijderd zodra die voorbij is, tenzij je het bewaart |
| 🗓️ | **Een aangepast evenement** | Aangepast - je eigen jaarlijkse datum, op een dag of volgens een [regel](#datums-die-een-regel-zijn-geen-dag) |

Elke soort krijgt daarna een formulier met alleen zijn eigen velden, in plaats van één formulier met alle velden en labels die uitleggen voor welke types ze niet gelden. Bij het later bewerken van een evenement wordt dit scherm overgeslagen: het evenement heeft zijn soort al gekozen, dus **Configureer** opent direct het juiste formulier.

![Het eerste scherm bij het toevoegen van een evenement, met de keuze uit een jaarlijkse datum van iemand, een eenmalig evenement of een aangepast evenement](../../../assets/docs/annuals-add-event.png)

| Veld | Beschrijving |
|---|---|
| **Naam** | Van wie dit evenement is (bijv. "Anna"). Wordt de titel van het item en de naam van de entiteit (samen met Achternaam, indien ingevuld). |
| **Achternaam** | Optioneel, niet beschikbaar voor feestdagen. Hiermee houd je voor- en achternaam apart - gebruik bijv. alleen de voornaam voor een compacte kaart, of elders de volledige naam. Beschikbaar als de sensorattributen `last_name` en `full_name` (voor- + achternaam, of alleen de voornaam als er geen achternaam is), en als de plaatshouders `{last_name}`/`{full_name}` en eigen kolomtypes in de [eigen dashboardkaart](../card/). |
| **Persoon** | Optioneel, alleen bij de zeven jaarlijkse types. Een persoon in Home Assistant wiens foto voor dit evenement staat: de sensor heeft die als zijn `entity_picture`, de [dashboardkaart](../card/) tekent hem in plaats van het icoon, en de [herinneringsblueprint](../blueprint/) voegt hem toe aan de pushmelding. Een nieuwe foto bij de persoon is ook hier een nieuwe foto. |
| **Type evenement** | De types die deze soort omvat - elk krijgt een passend icoon en een eigen verzamelkalender. Eenmalig en Aangepast omvatten elk maar één type, dus hun keuzelijst zegt welk het is in plaats van een keuze te bieden. Om dezelfde reden kun je een evenement niet van de ene naar de andere soort omzetten; verwijder het en voeg het opnieuw toe. |
| **Dag** / **Maand** | De terugkerende datum. Bewust aparte velden in plaats van een datumkiezer - met een kiezer zou je maand voor maand terug moeten klikken naar een geboortejaar als 1970. Een **Aangepast** evenement kan een regel krijgen in plaats van een dag - *de eerste zondag van september* - zie [Datums die een regel zijn, geen dag](#datums-die-een-regel-zijn-geen-dag) hieronder. |
| **Jaar** | Typ het direct in (geen kiezer nodig). Optioneel bij een jaarlijks of aangepast evenement - laat het leeg als het onbekend is, en het attribuut `occurrence_number` wordt verborgen, omdat het zonder beginjaar niet te berekenen is. Verplicht bij een **eenmalig evenement**, dat één exacte datum is en dus geen onbekend jaar heeft om leeg te laten. |
| **Einddatum** | **Alleen eenmalige evenementen**, optioneel - zie [Evenementen van meerdere dagen](../one-time/#evenementen-van-meerdere-dagen). |
| **Tijd** / **Eindtijd** | **Alleen eenmalige evenementen**, optioneel - zie [Een tijdstip](../one-time/#een-tijdstip). |
| **Na de datum bewaren** / **Dagen bewaren** | **Alleen eenmalige evenementen**, optioneel - zie [Een evenement na zijn datum bewaren](../one-time/#een-evenement-na-zijn-datum-bewaren). |
| **Positie in de maand** / **Dag van de week** | **Alleen aangepaste evenementen**, optioneel, beide samen - zie [Datums die een regel zijn, geen dag](#datums-die-een-regel-zijn-geen-dag). |
| **Herhaalt zich elke** / **…maanden of jaren** | **Alleen aangepaste evenementen**, optioneel, beide samen - zie [Datums die zich om de paar maanden of jaren herhalen](#datums-die-zich-om-de-paar-maanden-of-jaren-herhalen). |
| **Icoon overschrijven** | Optioneel. De eigen icoonkiezer van Home Assistant. Laat leeg om het standaardicoon van het type te gebruiken. |
| **VIP Annual** | Optioneel, standaard uit. Markeert dit ene evenement als VIP - los van type of jubileumnummer, bijv. de verjaardag van een naast familielid die altijd moet opvallen. Alleen een markering voor de weergave: de [eigen dashboardkaart](../card/) kan op alleen VIP filteren en een eigen badge tonen. |
| **Overleden** | Optioneel, standaard uit, voor verjaardagen, naamdagen, verjaardagen van huisdieren en trouwdagen: de persoon is overleden. De dag blijft en wordt gemarkeerd - de sensor heeft `deceased: true`, de herinnering luidt *Zou vandaag zijn geweest*, en de kaart zegt wat de dag zou zijn geweest. Zie [Dagen van mensen die zijn overleden](../special-days/#dagen-van-mensen-die-zijn-overleden). |

| Type | Standaardicoon |
|---|---|
| Verjaardag | `mdi:cake-variant` |
| Jaardag | `mdi:calendar-star` |
| Naamdag | `mdi:calendar-account` |
| Trouwdag | `mdi:ring` |
| Sterfdag | `mdi:candle` |
| Verjaardag huisdier | `mdi:paw` |
| Werkjubileum | `mdi:briefcase` |
| Aangepast | `mdi:calendar-heart` |
| Eenmalig evenement | `mdi:timer-sand` |

Een **Eenmalig evenement** verschilt van elk ander type: het komt nooit terug, dus het jaar is verplicht (niet optioneel), en er is geen jubileumnummer en geen mijlpaal uit de Annual-instellingen voor. Zodra de datum voorbij is, wordt het de eerstvolgende middernacht automatisch verwijderd - opruimen met de hand is niet nodig. Het is bedoeld voor één datum waar je naartoe wilt aftellen, bijv. een geboekte gezinsvakantie, en die daarna geen reden heeft om te blijven staan. Waar die reden er wel is - een datum om de dagen sindsdien te tellen - zet je [Na de datum bewaren](../one-time/#een-evenement-na-zijn-datum-bewaren) aan.

Twee andere types, **Feestdag** en **Beurs**, staan niet in dit formulier - een feestdag heeft geen eigen vaste dag/maand/jaar (de datum verschuift per land en jaar), dus die ontstaat alleen via [Feestdagen importeren](../holidays/), en de dag van een beurs via [zijn eigen import](../stock-exchange/).

Om een evenement later te bewerken of te verwijderen, zoek je het item op onder **Instellingen → Apparaten en diensten → Annuals** en gebruik je **Configureer** (bewerken) of het menu "⋮" (verwijderen).

Om veel evenementen tegelijk toe te voegen in plaats van één voor één, zie [Annuals-instellingen](../settings/).

## Datums die een regel zijn, geen dag

Sommige datums zijn geen datum. Moederdag is de tweede zondag van mei, dus het ene jaar 10 mei en het volgende 9 mei; Vaderdag in Australië is de eerste zondag van september. Zulke dagen zijn eerder gedenkwaardige dagen dan officiële feestdagen, dus de database achter [Feestdagen importeren](../holidays/) bevat ze meestal niet - en een vaste dag en maand zou in het ene jaar kloppen en in elk ander jaar niet.

Daarom kan een **Aangepast** evenement een regel krijgen in plaats van een dag. Het formulier heeft daar twee extra velden voor: **Positie in de maand** (*Eerste*, *Tweede*, *Derde*, *Vierde* of *Laatste*) en **Dag van de week**. Samen met de **Maand** erboven is dat de hele regel. Laat beide leeg - zo opent het formulier - en het evenement houdt de gewone dag en maand die je hebt ingevoerd, precies als voorheen.

De twee velden staan op het formulier van het aangepaste evenement en nergens anders; dat is wat het eerst kiezen van de soort oplevert. Elk ander type is de eigen datum van één bepaalde persoon: een verjaardag valt op de dag waarop iemand geboren is, niet op de tweede zondag van wat dan ook.

| Dag | Regel |
|---|---|
| Moederdag (VS en de meeste landen) | Tweede zondag van mei |
| Vaderdag (VS, VK, Canada) | Derde zondag van juni |
| Vaderdag (Australië, Nieuw-Zeeland) | Eerste zondag van september |
| Friendship Day (VS) | Eerste zondag van augustus |
| Sweetest Day (VS) | Derde zaterdag van oktober |

Een paar opmerkingen over de randgevallen:

- **De twee velden horen bij elkaar.** Het ene instellen zonder het andere wordt geweigerd in plaats van half toegepast, zodat een evenement nooit op een datum belandt die niemand heeft gekozen.
- **Het veld Dag wordt niet gelezen zolang er een regel is ingesteld** - het blijft precies staan zoals je het hebt getypt, dus als je de regel wist, staat het evenement weer op die datum.
- **Er is geen *Vijfde*.** Twee van de drie maanden hebben geen vijfde zondag, dus dat zou een keuze zijn die in de meeste jaren stilletjes niets oplevert. ***Laatste*** is wat iedereen bedoelt die ernaar zoekt, en het is een regel op zich: *laatste maandag van mei* is in sommige jaren de vierde maandag en in andere de vijfde.
- **Valentijnsdag hoort hier niet bij**, ook al lijkt het zo - die is elk jaar op 14 februari. Voeg hem toe als Aangepast evenement met een dag en een maand, zoals voorheen.
- **Twee vormen die zo'n regel niet kan uitdrukken**: een datum die vanaf een andere wordt geteld (Black Friday is de dag na Thanksgiving; de Amerikaanse Election Day is de dinsdag na de eerste maandag van november), en alles wat aan Pasen vastzit, dat volgens een eigen berekening verschuift. Beide hebben nog steeds elk jaar een vaste datum nodig, of een eigen kalender.
- **Feestdagen die *wel* in de feestdagendatabase staan, blijven onaangetast.** Thanksgiving, Memorial Day en de rest worden al per jaar berekend - importeer ze zoals gewoonlijk; niets hiervan geldt voor hen.

De sensor meldt in `next_date` waar de regel is uitgekomen, zoals bij elk evenement, en heeft de regel zelf als de attributen `weekday` (maandag = 0) en `nth` (`-1` voor de laatste). Een evenement zonder regel heeft geen van beide en is in elk opzicht onveranderd.

## Datums die zich om de paar maanden of jaren herhalen

Niet alles wat een aftelling waard is, komt één keer per jaar terug. De tandarts wil je elke zes maanden zien, de autokeuring is elke twee jaar, een paspoort elke tien - en een evenement in de vorm van een verjaardag, dat zich elk jaar op zijn dag herhaalt, kan dat niet uitdrukken. Daarom kan een **Aangepast** evenement in plaats daarvan een interval krijgen: **Herhaalt zich elke** met een getal, en **…maanden of jaren** ernaast. Samen met de dag, de maand en het jaar erboven is dat de hele regel - *vanaf 10 maart 2026, elke 6 maanden* - en het evenement valt op 10 september 2026, 10 maart 2027 enzovoort; de dag van de maand blijft behouden en wordt teruggetrokken naar de laatste dag van een maand zonder 31e.

Wat daaruit volgt:

- **Het jaar is nodig.** Een interval wordt geteld vanaf de opgeslagen datum, en een datum zonder jaar heeft niets om vanaf te tellen - het formulier zegt dat in plaats van te gokken.
- **Het jubileumnummer telt stappen**, geen jaren: de opgeslagen datum is 0, één interval later is 1. De badge op de kaart en `occurrence_number` op de sensor werken allebei zo, en de [mijlpalen](../settings/#annual-instellingen-automatische-mijlpalen) voor Aangepast gelden ervoor zoals voor elk ander nummer.
- **Niet samen met een regel.** *Elke 6 maanden* en *de eerste zondag van de maand* zijn twee verschillende vormen van herhaling; het formulier weigert beide tegelijk.
- **De kalender toont elke stap binnen het bereik** - een halfjaarlijks evenement twee keer per jaar, een vijfjaarlijks meestal helemaal niet - en de [kalendernavigatie](../card-navigation/#kalendernavigatie) van de [dashboardkaart](../card/) doet hetzelfde als je door de maanden bladert.
- **De CSV bevat het** als twee kolommen, `interval` en `interval_unit` - zie [Een CSV-bestand importeren](../import-csv/).

De sensor meldt `interval` en `interval_unit` als attributen, die ontbreken bij elk evenement zonder interval. Laat je beide velden leeg, dan blijft het evenement één keer per jaar op zijn dag, precies als voorheen.
