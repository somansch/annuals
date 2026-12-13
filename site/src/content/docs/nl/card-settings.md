---
title: "Wat de kaart toont"
description: "Datumnotatie, aftellen, feestdagen uit meerdere plaatsen, taken en externe kalenders."
---

## Datumnotatie

**Datumnotatie** (Instellingen → Algemeen) bepaalt hoe de [kolom Datum](../card-list/#rijkolommen) de datum van een evenement schrijft. Acht opties, die in de keuzelijst elk als een echte datum staan in plaats van als een naam, zodat je kiest door naar het resultaat te kijken:

| Optie | en-US | de |
|---|---|---|
| Kort (standaard) | Aug 11 | 11. Aug. |
| Kort, jaar waar nodig | Aug 11 / Aug 11, 2027 | 11. Aug. / 11. Aug. 2027 |
| Kort met weekdag | Wed, Aug 11 | Mi., 11. Aug. |
| Numeriek | 8/11 | 11.8. |
| Numeriek met jaar | 8/11/2027 | 11.8.2027 |
| Lang | August 11, 2027 | 11. August 2027 |
| Alleen weekdag | Wednesday | Mittwoch |
| Volledig | Wed, Aug 11, 2027 | Mi., 11. Aug. 2027 |

De volgorde van dag/maand, de scheidingstekens en de spelling van de maanden komen uit de eigen taalgegevens van de browser, dus elk van de 18 talen krijgt haar eigen gewoonten zonder dat je iets instelt. De tweede optie voegt het jaar alleen toe bij datums buiten het huidige jaar - handig op een kaart met jaarlijks terugkerende evenementen, waar het jaar ruis is tot aan dat ene item waar het dat niet is (een [eenmalig evenement](../one-time/#op-de-eigen-kaarten-van-home-assistant) over twee jaar, of een evenement dat net over de jaarwisseling heen is).

Dezelfde instelling geldt voor de plaatshouder `{date}` in [kolommen met eigen tekst](../card-list/#rijkolommen) en voor **Datum tonen** in de [Timeline-layout](../card-timeline/), zodat één kaart overal hetzelfde leest. De volledige datum die verschijnt als je op een aftelling tikt, valt er bewust buiten: die moet de dag ondubbelzinnig uitschrijven, hoe de kolommen ook zijn ingesteld.

**"Vandaag" schrijven** (er direct onder) bepaalt of de kolom Datum op de dag van het evenement zelf "Vandaag" schrijft in plaats van de datum. Standaard aan; zet het uit voor een kaart die als een gewone datumlijst moet lezen.

## Aftellen in weken en maanden

**Aftellen** (Instellingen → Algemeen) bepaalt hoe een afstand in dagen wordt geschreven. **Weken, maanden en jaren**, de standaard, houdt dagen aan voor alles wat dichterbij is dan twee weken - *vandaag*, *morgen*, *over 9 dagen* - en rondt vanaf daar af op de eenheid die het natuurlijkst leest: *over 2 weken* bij 14 dagen, *over 8 weken* bij 55, *over 2 maanden* bij 60, *over 2 jaar* bij 730. **Dagen** is overal *over 47 dagen* en *120 dagen geleden*, en dat is wat elke kaart zei voordat deze instelling bestond. De formulering komt van de browser zelf, in de taal van de kaart, dus *za 3 tygodnie* telt weken zoals het Pools dat doet zonder dat de kaart hoeft te weten hoe. Het geldt overal waar de kaart telt: de kolom Aftellen, de plaatshouder `{when}` en de zin van de [Timeline](../card-timeline/).

## Feestdagen uit meerdere plaatsen

Zodra een kaart feestdagen uit meer dan één land of regio bevat, bepalen drie instellingen op het tabblad Instellingen → Evenementen hoe dat leest.

**Feestdagen samenvoegen die meerdere landen delen** vouwt één feestdag die op meerdere plaatsen wordt gevierd samen tot één rij, met de plaatsen achter de naam. **Regioweergave** schrijft een regio als `US (California)` in plaats van `US (CA)`; het land blijft hoe dan ook een code.

![Feestdagen uit vijf Amerikaanse staten in één kaart, met gedeelde feestdagen samengevoegd tot één rij](../../../assets/docs/annuals-card-holiday-joined-2.png)

Landelijke feestdagen tonen alleen het land (`US`), omdat ze daar gelden; een samengevoegde rij noemt elke plaats waar ze vandaan komt (`US (Hawaii) · US (Illinois)`).

**Landen en regio's** beperkt de kaart tot een deel van wat je hebt geïmporteerd. Alles geselecteerd betekent geen filter, dus een later geïmporteerd land verschijnt zonder dat je de instelling opnieuw hoeft te openen. Let op: landelijke feestdagen hebben geen regio, dus als je alleen `US (California)` kiest, zie je de eigen feestdagen van Californië zonder de federale - voeg `US` toe om die terug te krijgen.

### Wanneer er niet wordt samengevoegd

Samenvoegen gebeurt op **naam**, dus twee plaatsen die dezelfde dag anders noemen, blijven apart - `Day After Thanksgiving` en `Friday After Thanksgiving` in de schermafbeelding hierboven zijn dezelfde vrijdag. Daarvoor zijn de [feestdagnamen](../holidays/#feestdagnamen-in-jouw-taal) bedoeld: geef de ene dezelfde naam als de andere, en de volgende keer dat de kaart tekent, zijn ze samengevoegd.

Tussen landen is dit eerder het normale geval dan de uitzondering, omdat de bibliotheek `holidays` de namen van elk land in de eigen talen van dat land bevat - en er is geen reden waarom een Spaanse of Franse kalender ook in het Duits vertaald zou zijn. Importeer 15 augustus uit Beieren, Saarland, Spanje, Frankrijk en Italië en je krijgt `Mariä Himmelfahrt`, `Asunción de la Virgen`, `Assomption` en `Ferragosto`: één feestdag, vijf items, vier verschillende namen, dus alleen de twee Duitse worden samengevoegd.

Geef de drie niet-Duitse één keer de Duitse naam, en het hele stel vouwt samen tot één rij:

![Eén feestdag die op vijf plaatsen in vier landen wordt gevierd, samengevoegd tot één rij](../../../assets/docs/annuals-card-holiday-joined.png)

Hetzelfde werkt voor een land waarvan de bibliotheek de taal helemaal niet kent: onder welke naam het ook is geïmporteerd, je kunt er in elk van de 18 talen een naam aan geven, en de kaart gebruikt die van zijn eigen instelling Taal.

## Taken

Instellingen → Evenementen → **Taken** wijst de kaart een of meer van je bestaande `todo.*`-lijsten aan. Elk evenement waarvoor op een daarvan nog een taak openstaat, krijgt een kleine pinbadge op zijn icoon - een geheugensteuntje dat er nog iets voor te doen is, precies waar je al kijkt:

![Pinbadges voor taken in de lijst- en Timeline-layout](../../../assets/docs/annuals-card-todo-tasks.png)

Je hoeft niets met de hand te koppelen. De kaart zoekt zelf uit welke taak bij welk evenement hoort:

- **Eerst de vervaldatum**, altijd. Een taak zonder vervaldatum, of met een andere dag dan het evenement, wordt nooit gekoppeld - wat de tekst ook zegt.
- **Dan de eigen tekst van de taak**, gewogen op de **volledige naam**, de **naam**, het **type** en het **jubileumnummer** van het evenement, in die volgorde. Dus "Cadeau kopen voor Anna Miller" wint van een kaal "Cadeau kopen" dat toevallig dezelfde datum heeft.
- **Bij gelijkspel gebeurt er niets.** Past een taak even goed bij twee evenementen op die dag, dan wordt ze aan geen van beide gekoppeld in plaats van te gokken - de badge verschijnt alleen waar de kaart het echt zeker weet.

Dit past goed bij het optionele bijhouden van taken in de meegeleverde [herinneringsblueprint](../blueprint/), die de datum en naam van het evenement al in elke taak schrijft - maar zelfgeschreven taken werken net zo goed, zolang de vervaldatum klopt.

**Voltooien vanaf de kaart** (standaard aan, hetzelfde gedeelte): een klik op het icoon van een evenement met badge vraagt om bevestiging en markeert dan alle openstaande taken van dat evenement als voltooid. Werkt op het rij-icoon in de lijstlayout, en op het icoon in de kop en in de uitgeklapte Details-lijst in de [Timeline-layout](../card-timeline/). Zet het uit om de badge alleen als aanduiding te houden. De badge op een punt van de Timeline-as is hoe dan ook alleen ter weergave, omdat een klik op een punt al de tooltip opent.

![Op het icoon van een evenement met badge klikken om de taak vanaf de kaart te voltooien](/annuals/docs/annuals-card-todo-tasks.gif)

**Alleen open taken** (Lay-out → Algemeen → **Tonen / Verbergen**) maakt van dezelfde koppeling een filter: alleen evenementen met een nog openstaande taak worden getoond. Het beperkt de schakelaars **Alleen VIP** / **Alleen Important** ernaast in plaats van zich erbij te voegen - die twee combineren met elkaar als "een van beide", en dit filter komt er dan bovenop, dus met alle drie aan krijg je "de VIP- of Important-evenementen waarvoor nog iets te doen is". Net als de andere twee beperkt het alleen de eigen evenementen van Annuals: een ingesloten [extern kalenderevenement](#externe-kalenders) kan nooit een taak hebben die de kaart ziet, dus het blijft in de lijst in plaats van te worden weggefilterd door een test die het nooit kan doorstaan.

Het icoon en de kleuren van de badge staan bij de andere badges onder Lay-out → Markeren: een schakelaar **Taken**, het te gebruiken MDI-icoon (standaard `mdi:pin`), en aparte kleuren voor lijst en Timeline (standaard het rood van het thema) - precies dezelfde instellingen als VIP en Important.

## Externe kalenders

Met Instellingen → Evenementen → **Externe kalenders** neem je een of meer van je bestaande Home Assistant-entiteiten `calendar.*` (Google, CalDAV, een helper Lokale kalender, de kalender van een andere integratie, ...) op naast de eigen evenementen van Annuals, in dezelfde kaart. Anders dan een Annuals-evenement valt een extern kalenderevenement op zijn eigen echte datum - geen jaarlijks terugkerende "volgende keer" - en wordt het, binnen een dag die het met andere evenementen deelt, op zijn eigen tijd gesorteerd (eerst evenementen van een hele dag, dan die met een tijd, de vroegste eerst); een Annuals-evenement wordt gesorteerd alsof het de hele dag duurt, tenzij het een [eenmalig evenement met een tijd](../one-time/#een-tijdstip) is.

Kies zoveel kalenders als je wilt in de entiteitenkiezer; van elk worden de evenementen binnen het ingestelde dagvenster van de kaart (`days_ahead`/`days_past`/`soon_days`, net als al het andere) automatisch opgehaald - geen importstap, geen apart item, en geen invloed op de eigen filters `types`/`categories`/VIP/Important van Annuals, die gewoon niet voor een kalenderevenement gelden.

Een item dat meerdere dagen beslaat - een vakantie in een gedeelde familiekalender, een congres, een schoolvakantie - volgt **Meerdaagse evenementen** (Instellingen → Evenementen), dezelfde instelling als een [eenmalig evenement met een einddatum](../one-time/#evenementen-van-meerdere-dagen): de eerste dag, de laatste dag, beide, of één rij per dag. Elke rij zegt welk deel ze is, *Skireis (begin)* / *(einde)* / *(dag 3)*, in de eigen taal van de kaart. Een item van een hele dag wordt gelezen zoals Home Assistant het meldt, met het einde op de ochtend erna - een item van maandag tot en met vrijdag is dus vijf dagen, geen zes - en een item met een tijd dat over middernacht loopt, telt de dagen die het echt raakt, met de begintijd op de eerste rij en de eindtijd op de laatste. Een gewone afspraak, die op één dag begint en eindigt, blijft onaangetast.

Om de eigen tijd, locatie of beschrijving van een kalenderevenement te tonen:

- **Lijstlayout**: voeg een kolom **Tijd**, **Locatie** en/of **Beschrijving** toe ([Rijkolommen](../card-list/#rijkolommen)), of gebruik dezelfde drie schakelaars binnen het veld Type zelf (de groep **Alleen externe kalenders** onder [Rijkolommen](../card-list/#rijkolommen)) - hoe dan ook blijven ze leeg bij een evenement dat geen ervan heeft.
- **Timeline-layout**: zet **Tijd tonen** / **Locatie tonen** / **Beschrijving tonen** aan (Lay-out → Timeline → Opties) - elk wordt toegevoegd in hetzelfde stuk tussen haakjes aan het einde dat **Datum tonen** al gebruikt, bijv. "...is over 3 dagen (15:00–16:00 · Thuis · Wekelijks overleg)". Alle vier zijn losse schakelaars; elke combinatie (of geen) kan tegelijk aanstaan.

Het icoon van een kalenderevenement is het eigen icoon van de bronkalender. De kleur van de punt/tekst volgt de eigen **kalenderkleur** van die bepaalde kalender - elke ingesloten kalender houdt zijn eigen kleur in plaats van er één te delen. De "type"-tekst - overal waar een rij of Timeline-zin er anders een zou tonen - is standaard de eigen naam van de bronkalender, bijv. "Teamoverleg - Familie", net zoals een Annuals-evenement "Anna - Verjaardag" toont (zet dit uit met de schakelaar **Kalendernaam** zodra Tijd/Locatie/Beschrijving al genoeg zeggen).

Tijd, Locatie en Beschrijving krijgen elk een eigen rij onder **Externe kalendervelden** op het tabblad Ontwerp, of het veld nu in een eigen kolom staat of binnen een kolom Type, zodat een lange beschrijving kleiner kan zonder dat de tijd erboven krimpt. Alle drie hebben standaard de secundaire tekstkleur van het thema. Ze een ander uiterlijk geven dan de Annuals-velden eromheen is meestal genoeg om een ingesloten kalenderitem in één oogopslag van een Annuals-evenement te onderscheiden, zonder een kolom toe te voegen die dat zegt. De groep verschijnt pas als er echt een kalender is ingesloten.

## Wat voorbij is

**Voorbij is voorbij** (Instellingen → Periode) haalt een evenement van vandaag van de kaart zodra de eindtijd voorbij is. Een afspraak van 14 tot 15 uur is om 15 uur weg, en een met een begin maar zonder einde op het moment dat ze begint. De rij verdwijnt vanzelf: de kaart zet een timer voor die minuut in plaats van te wachten tot iets anders hem opnieuw tekent, dus een dashboard dat open blijft staan, houdt het bij.

Alleen evenementen met een tijd vallen hieronder - de afspraken van een [externe kalender](#externe-kalenders), en een Annuals-evenement dat een **Tijd** heeft gekregen. Een evenement van een hele dag blijft tot de dag voorbij is, zoals altijd, en dat geldt ook voor alles op een andere dag. Zolang er via de [Kalendernavigatie](../card-navigation/#kalendernavigatie) een periode op het scherm staat, wordt de hele periode hoe dan ook getoond, voorbije dagen inbegrepen.

Vanaf het begin aan. Staat het uit, dan blijven de evenementen van vandaag tot middernacht.
