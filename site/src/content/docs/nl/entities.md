---
title: "Entiteiten"
description: "De sensor van elk evenement, de kalenders, en al hun attributen."
---

Elk evenement dat je toevoegt, is een eigen configuratie-item met de titel `<Type>: <Name>` (bijv. "Verjaardag: Anna"), zodat de integratiepagina op type groepeert en doorzoekbaar is. Het ene **hub-item "Annuals-instellingen"**, aangemaakt bij het eerste instellen, beheert de gedeelde kalenders per type (en eventuele toekomstige entiteiten over evenementen heen). Het heeft geen eigen evenementvelden buiten de hulpmiddelen onder [Annuals-instellingen](../settings/); verwijder het niet met de hand, tenzij je de hele integratie verwijdert.

| Entiteit | Beschrijving |
|---|---|
| `sensor.annuals_<type>_<name>` | Eén per evenement. De status is het aantal dagen tot de volgende keer (negatief bij een eenmalig evenement dat [na zijn datum wordt bewaard](../one-time/#een-evenement-na-zijn-datum-bewaren)); de weergavenaam is de vertaalde naam van het evenement met het type ervoor (bijv. "Verjaardag van Anna"). Het `<type>` in de entity_id voorkomt dat twee evenementen met dezelfde naam (bijv. een verjaardag en een trouwdag) botsen, en geldt voor elk type, ook "Aangepast". |
| `calendar.annuals_<type>` | Eén per evenement*type* (elf in totaal, met Feestdag en Beurs), met een naam in het meervoud (bijv. "Verjaardagen"), die elk evenement van dat type over al je items verzamelt - open hem vanuit het ingebouwde dashboard Agenda. |

Attributen op de sensor van elk evenement:

| Attribuut | Beschrijving |
|---|---|
| `state` | Dagen tot de volgende keer. |
| `type` | Een van `birthday`, `anniversary`, `name_day`, `wedding_anniversary`, `memorial`, `pet_birthday`, `work_anniversary`, `custom`, `one_time`, `holiday`, `market` (zie [Beursdagen](../stock-exchange/)). |
| `type_label` | Het type hierboven, vertaald naar de ingestelde servertaal van Home Assistant (bijv. "Birthday"/"Geburtstag") - handig om zinnen op te bouwen zonder eigen labels per type vast te leggen. |
| `name` | De kale naam zoals ingevoerd (bijv. "Anna"), zonder het type dat in de weergavenaam van de entiteit zit - handig om zinnen op een dashboard op te bouwen. |
| `last_name` | Het veld **Achternaam** zoals ingevoerd, of een lege tekst als het niet is ingevuld. Altijd een lege tekst bij evenementen van type `holiday`. |
| `full_name` | `name` + `last_name` (bijv. "Anna Miller"), of alleen `name` als er geen achternaam is ingevuld. Altijd gelijk aan `name` bij evenementen van type `holiday`. |
| `next_date` | Datum (ISO-notatie) van de volgende keer - bij evenementen van type `one_time` de vaste, niet terugkerende datum, handig om een aftelling te maken. |
| `previous_date` | Alleen bij evenementen van type `holiday` en `market` - datum (ISO-notatie) van de laatste keer vóór vandaag, `null` vóór de eerste. Hiervandaan telt het venster **Dagen in het verleden** van de kaart terug, omdat een verschuivende feestdag een jaar geleden niet op de dag van dit jaar viel. |
| `occurrence_number` | De hoeveelste keer de volgende datum is (bijv. `30` voor een 30e verjaardag) - `null` als er geen jaar is ingevoerd. Altijd `null` bij evenementen van type `holiday` en `one_time`, omdat geen van beide terugkeert op een manier waarvoor een "jubileumnummer" iets betekent. |
| `reminder_message` | Een kant-en-klare, vertaalde aftelzin voor `state`, bijv. "over 7 dagen", "Morgen" of "Vandaag" - in dezelfde taal als `type_label`. |
| `day`, `month`, `year` | De datum van het evenement zoals ingevoerd (`year` is `null` als het onbekend is - altijd ingevuld bij evenementen van type `one_time`, zie [Een evenement toevoegen](../events/)). Niet van toepassing op evenementen van type `holiday` - zie in plaats daarvan `next_date`, omdat de datum van een feestdag per jaar verschuift. Bij een evenement van type `custom` met een herhalingsregel is `day` de datum waarop het zou terugvallen, niet die waarop het valt - `next_date` is waar het echt uitkomt. |
| `weekday`, `nth` | Alleen bij evenementen van type `custom` met een herhalingsregel (zie [Datums die een regel zijn, geen dag](../events/#datums-die-een-regel-zijn-geen-dag)) - `weekday` is `0` voor maandag tot `6` voor zondag, `nth` is `1` tot `4` of `-1` voor de laatste van de maand. Beide ontbreken bij elk evenement zonder regel, dus alleen al hun aanwezigheid betekent "deze datum is een regel". |
| `interval`, `interval_unit` | Alleen bij evenementen van type `custom` met een herhaalinterval (zie [Datums die zich om de paar maanden of jaren herhalen](../events/#datums-die-zich-om-de-paar-maanden-of-jaren-herhalen)) - het getal en `months` of `years`. `occurrence_number` telt dan stappen vanaf de opgeslagen datum. |
| `person`, `entity_picture` | Alleen bij evenementen met een **Persoon** - de entiteits-ID van de `person.*`, en de foto van die persoon als eigen afbeelding van de sensor. |
| `time`, `end_time` | Alleen bij evenementen van type `one_time` met een tijd - `HH:MM`, zie [Een tijdstip](../one-time/#een-tijdstip). |
| `todo` | `true` als er op dit moment een nog openstaande taak van een van de onder [Annual-instellingen](../settings/#annual-instellingen-automatische-mijlpalen) gekozen takenlijsten aan dit evenement is gekoppeld, anders `false` (en altijd `false` zolang er geen lijst is gekozen). |
| `vip` | `true` als de markering **VIP Annual** op dit evenement is ingesteld, anders `false`. |
| `deceased` | `true` bij een verjaardag, naamdag, verjaardag van een huisdier of trouwdag die als **Overleden** is gemarkeerd, `false` bij al het andere - zie [Dagen van mensen die zijn overleden](../special-days/#dagen-van-mensen-die-zijn-overleden). Het `reminder_message` luidt dan *Zou vandaag zijn geweest*. |
| `important` | `true` als het komende jubileumnummer overeenkomt met een van de mijlpalen van dat type in [Annual-instellingen](../settings/#annual-instellingen-automatische-mijlpalen), anders `false` (altijd `false` als er geen jaar is ingevoerd, omdat er dan geen jubileumnummer is om te controleren - om dezelfde reden altijd `false` bij evenementen van type `one_time`). |
| `category`, `country`, `subdivision`, `holiday_key` | Alleen bij evenementen van type `holiday` en `market` - de categorie van de geïmporteerde feestdag (zie [Feestdagen importeren](../holidays/)), de landcode (een beurscode zoals `XNYS` bij een evenement van type `market`), de regiocode (leeg als er geen is gekozen), en de vaste sleutel (bijv. "New Year's Day") waarmee de werkelijke en de vervangende datum aan elkaar worden gekoppeld. `null`/afwezig bij elk ander type. |
| `observed` | Alleen bij evenementen van type `holiday` - `true` als deze entiteit de vervangende (vanwege het weekend verschoven) datum van de feestdag volgt in plaats van de werkelijke, zie [Feestdagen importeren](../holidays/). `false`/afwezig bij elk ander type. |
| `end_date`, `days_until_end`, `duration_days`, `in_progress`, `reminder_message_end` | Alleen bij meerdaagse eenmalige evenementen (zie [Evenementen van meerdere dagen](../one-time/#evenementen-van-meerdere-dagen)) - de laatste dag als ISO-datum, de aftelling ernaartoe, hoeveel dagen het evenement beslaat, of het op dit moment loopt, en de vertaalde aftelzin voor het einde. Ontbreken allemaal bij eendaagse evenementen en bij elk ander type. |
| `days_since` | Alleen bij eenmalige evenementen die [na hun datum worden bewaard](../one-time/#een-evenement-na-zijn-datum-bewaren), en alleen zodra ze voorbij zijn - de dagen sinds de laatste dag van het evenement. Ontbreekt overal elders. |
| `break_part` | Alleen bij evenementen van type `holiday` - welk deel van een meerdaagse vakantie deze entiteit is: `start`, `end` of `day` (zie [Schoolvakanties](../holidays/#schoolvakanties-en-andere-meerdaagse-vakanties)). `null` bij eendaagse feestdagen en bij elk ander type, waardoor een filter hierop die met rust laat. |

Attributen op elke kalender per type (de standaardattributen van een kalenderentiteit in Home Assistant, van het evenement dat voor dat type nu loopt of als eerste volgt):

| Attribuut | Beschrijving |
|---|---|
| `state` | `on` als vandaag binnen een van de evenementen van dit type valt (de hele dag, of tijdens zijn eigen uren bij een eenmalig evenement met een [tijd](../one-time/#een-tijdstip)), anders `off`. |
| `message` | De samenvatting van het evenement in de kalender, bijv. "Anna - Verjaardag (26)" (alleen de naam bij aangepaste en eenmalige evenementen, omdat het type of een jubileumnummer dat altijd `null` is daar niets toevoegt). |
| `all_day` | `true`, behalve bij een eenmalig evenement met een tijdstip. |
| `start_time`, `end_time` | De datum van het evenement, in de vorm `YYYY-MM-DD HH:MM:SS` (begin om middernacht, einde de volgende middernacht - of zijn eigen tijden bij een eenmalig evenement met een tijdstip). |
| `location`, `description` | Altijd leeg - wordt op dit moment niet gevuld. |
