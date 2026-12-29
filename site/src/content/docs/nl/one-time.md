---
title: "Eenmalige evenementen"
description: "Aftellen naar één datum: over meerdere dagen, met een tijdstip, en op de eigen kaarten van Home Assistant."
---

Een eenmalig evenement is één datum die niet terugkomt: een geboekte reis, een afspraak, een levering. Het heeft een jaar nodig, heeft geen jubileumnummer en wordt verwijderd op de middernacht nadat het voorbij is - tenzij je het [bewaart](#een-evenement-na-zijn-datum-bewaren).

## Evenementen van meerdere dagen

Een eenmalig evenement kan een **Einddatum** hebben - dat maakt van één datum een vakantiereis, een congres of een ziekenhuisopname. Laat je die leeg, dan verandert er niets; vul je hem in, dan loopt het evenement van de startdatum tot en met die dag. De schermafbeelding onder [Schoolvakanties en andere meerdaagse vakanties](../holidays/#schoolvakanties-en-andere-meerdaagse-vakanties) toont er een: een reis met haar begin en haar einde, naast een gewoon eendaags eenmalig evenement zonder achtervoegsel.

Wat er verandert zodra er een einddatum is:

- Er wordt nog steeds afgeteld naar het **begin**, en daarna **blijft de teller op 0** zolang het evenement loopt, in plaats van negatief te worden. `in_progress` maakt het onderscheid tussen die twee.
- Er komen extra attributen bij: `end_date`, `days_until_end`, `duration_days`, `in_progress` en `reminder_message_end` (de vertaalde aftelzin voor het *einde*, bijv. "over 3 dagen"). Ze ontbreken bij eendaagse evenementen, dus alles wat ze leest kan hun aanwezigheid opvatten als "dit duurt meerdere dagen".
- Het evenement wordt **na zijn laatste dag verwijderd**, niet na zijn eerste - een vakantie van twee weken blijft de volle twee weken op het dashboard staan.
- Op de **kalenderentiteit** is het één hele-dag-evenement over de hele periode, in plaats van één dag aan het begin.
- De **[dashboardkaart](../card/)** kan het tonen als zijn eerste dag, zijn laatste dag, beide, of één rij per dag - Evenementen → *Meerdaagse evenementen*. Dezelfde instelling geldt voor een meerdaags item uit een [ingesloten kalender](../card-settings/#externe-kalenders), dus de instelling wordt getoond zodra een van beide bronnen er een kan opleveren. Elke rij zegt welk deel ze is - `Vacation (start)`, `(end)`, `(day 3)`, in de taal waarin de kaart wordt gelezen - zodat ze niet met een gewone eendaagse rij te verwarren is. Elke rij telt vanaf de dag waar ze over gaat, dus voor elke rij gelden de eigen instellingen van de kaart voor voorbije evenementen: op dag vijf van twee weken begint de lijst per dag bij dag vijf, en de rij *eerste dag* is weg, tenzij de kaart voorbije evenementen toont. Een kaart op *Alleen de eerste dag* toont een reis dus niet meer zodra die is begonnen - *Eerste en laatste dag* houdt haar via de eindrij, *Elke dag* via de dag van vandaag.
- De **[herinneringsblueprint](../blueprint/)** kan aftellen naar het begin, naar het einde of naar beide, elk met dezelfde drempels voor "dagen van tevoren" - Meerdaagse evenementen (Multi-day events) → *Herinneren aan (Remind about)*. Met taken bijhouden aan worden vertrek en terugkeer twee aparte taken, in plaats van één die door allebei kan worden afgevinkt.

De kolom **end_date** gaat ook mee in de [evenementen-CSV](../export/), als ISO-datum `YYYY-MM-DD`. Een CSV van voordat dit bestond, wordt ongewijzigd geïmporteerd.

## Een tijdstip

Een eenmalig evenement kan een **Tijd** krijgen - het concert om 20:00, de vlucht om 06:15 - en desgewenst een **Eindtijd**. Het aftellen verandert niet: de sensor telt nog steeds dagen, en `in 5 days` blijft `in 5 days`. Wat verandert, zijn de plekken waar het evenement een tijd te tonen heeft:

- De **kalenderentiteit** toont het als item met een tijd in plaats van een hele dag, van de tijd tot de eindtijd - of een uur lang als er geen einde is opgegeven, wat elke kalenderapp voor een afspraak aanneemt. Bij een [meerdaags evenement](#evenementen-van-meerdere-dagen) geldt de tijd op de eerste dag en de eindtijd op de laatste; zonder eindtijd loopt het tot het einde van die laatste dag.
- De **[dashboardkaart](../card/)** toont het zoals hij de tijd van een [ingesloten kalender](../card-settings/#externe-kalenders) toont: *20:00–22:30* in de Type-cel zodra **Tijd** aanstaat onder [Rijkolommen](../card-list/#rijkolommen), en in de plaatshouder `{time}`. Evenementen met een tijd worden binnen een dag op hun tijd gesorteerd, na de evenementen van een hele dag.
- De sensor heeft `time` en `end_time` als attributen, en de [CSV](../import-csv/) heeft ze als twee kolommen met dezelfde naam.

Een eindtijd heeft een begintijd nodig en moet bij een eendaags evenement daarna liggen; bij een meerdaags evenement hoort ze bij de laatste dag, dus elke tijd van die dag is goed.

## Een evenement na zijn datum bewaren

Zet **Na de datum bewaren** aan en het evenement wordt niet verwijderd wanneer het voorbij is. Het telt dan de andere kant op: de dagen sindsdien. Dat is wat een kaart met "dagen sinds" nodig heeft - de dag waarop je bent verhuisd, de dag waarop je bent gestopt met roken.

![De twee velden op het formulier van een eenmalig evenement: de schakelaar Na de datum bewaren en Dagen bewaren](../../../assets/docs/one-time-keep-event.png)

- **Dagen bewaren** zegt hoe lang het blijft: het evenement wordt zoveel dagen nadat het voorbij is verwijderd. Laat je het leeg, dan blijft het tot je het zelf verwijdert. Het getal wordt alleen gebruikt zolang de schakelaar aanstaat.
- De sensor telt door voorbij nul: `-1` de dag erna, `-2` de dag daarna. Hetzelfde getal zonder het minteken is het attribuut `days_since`, dat er alleen is zodra het evenement voorbij is. `reminder_message` luidt "Gisteren" en "12 dagen geleden".
- Een [meerdaags evenement](#evenementen-van-meerdere-dagen) telt vanaf zijn **laatste** dag, en de dagen om te bewaren tellen ook vanaf daar.
- De **[dashboardkaart](../card/)** toont het als voorbij evenement - *12 dagen geleden* - zolang het wordt bewaard, wat de eigen instelling *Dagen in het verleden* van de kaart ook zegt. Een meerdaags evenement is dan één rij, op zijn laatste dag.
- De **kalenderentiteit** houdt het op zijn datum, zoals elk voorbij item.
- De **[herinneringsblueprint](../blueprint/)** herinnert er niet aan: zijn "dagen van tevoren" komen nooit overeen met een negatieve teller.
- De [CSV](../import-csv/) heeft beide als de kolommen `keep_after` en `keep_days`.

![De kaart toont vier bewaarde eenmalige evenementen als voorbije rijen, van gisteren tot 3 jaar geleden, boven de evenementen die nog komen](../../../assets/docs/one-time-keep-event-card.png)

Het evenement mag in het verleden liggen wanneer je het aanmaakt. Een Markdown-kaart die vanaf die datum optelt:

```yaml
type: markdown
content: >
  {% set event = 'sensor.annuals_one_time_moved_in' %}

  ## {{ state_attr(event, 'full_name') }}

  {% set days = state_attr(event, 'days_since') %}
  {% if days is none %}
  Not yet - {{ states(event) }} days to go
  {% else %}
  **{{ days }} days** since {{ state_attr(event, 'next_date') }}
  {% endif %}
```

## Op de eigen kaarten van Home Assistant

![Een badge, een Tegel-kaart en een Markdown-kaart die allemaal dezelfde aftelling naar een eenmalig evenement tonen](../../../assets/docs/one-time-examples.png)

De sensor van een eenmalig evenement (`state` = resterende dagen, plus de attributen `full_name` en `next_date`) werkt met de ingebouwde kaarten van Home Assistant zelf - geen eigen kaart nodig. Drie manieren om het te tonen, van de kleinste tot de flexibelste:

- **Badge/chip** (bovenaan een weergave of een Kop-kaart) - **Instellingen** (potloodicoon) → **Badge toevoegen** → kies de sensor van het evenement. Toont icoon, naam en "X dagen" als een kleine pil.
- **Tegel-kaart** - voeg een kaart toe, kies de sensor; de voorgestelde Tegel-kaart toont hetzelfde als een kleine zelfstandige kaart.
- **Markdown-kaart** - voor een hele zin die meeverandert naarmate de teller nul nadert (bijv. "Nog 3 dagen te gaan" → "Begint morgen!" → "Vandaag is het zover! 🎉"):

```yaml
type: markdown
content: >
  ## 🌴 {{ state_attr('sensor.annuals_one_time_vacation', 'full_name') }}

  {% set days = states('sensor.annuals_one_time_vacation') | int(0) %}
  {% if days == 0 %}
  **Today's the day!** 🎉
  {% elif days == 1 %}
  Starts **tomorrow**!
  {% else %}
  Still **{{ days }} days** to go
  {% endif %}

  📅 {{ state_attr('sensor.annuals_one_time_vacation', 'next_date') }}
```

Vervang `sensor.annuals_one_time_vacation` door de entiteits-ID van je eigen eenmalige evenement om elk hiervan direct te gebruiken.
