---
title: "Annuals-instellingen"
description: "Mijlpalen, takenlijsten, importeren, exporteren en verwijderen, op één plek."
---

Een handvol hulpmiddelen die over alle evenementen gaan - drempels voor mijlpalen, koppeling met takenlijsten, import/export in bulk, vertalingen van feestdagnamen en verwijderen in bulk - staan op één plek, los van elk afzonderlijk evenement: het **hub-item "Annuals-instellingen"**, aangemaakt bij het [eerste instellen](../setup/). Je vindt het onder **Instellingen → Apparaten en diensten → Annuals**; klik op **Configureer**:

![Het menu van de hub Annuals-instellingen](../../../assets/docs/annuals-settings-summary.png)

## Annual-instellingen (automatische mijlpalen)

Naast de handmatige markering **VIP Annual** ([Een evenement toevoegen](../events/)) kan Annuals een evenement automatisch als **Important** markeren op basis van het komende jubileumnummer - bijv. een 18e, 30e of 50e verjaardag, of een 25e trouwdag. Dit wordt per evenementtype berekend uit een lijst met jubileumnummers die als mijlpaal gelden, te bewerken onder **Annuals-instellingen → Configureer → Annual-instellingen**.

Elk evenementtype krijgt een eigen, door komma's gescheiden lijst met jubileumnummers (bijv. `18,21,30,40,50,60,65,70,75,80,85,90,95,100` voor verjaardagen), vooraf ingevuld met zinnige culturele standaardwaarden - ronde getallen plus de traditionele "bijzondere" verjaardagen, stappen van 5 jaar bij werkjubilea, enzovoort. Bewerk een veld om de mijlpalen te wijzigen, of maak het helemaal leeg om de herkenning als "Important" voor dat type uit te schakelen. Voor naamdagen en aangepaste evenementen bestaat geen culturele gewoonte, dus die zijn standaard leeg (nooit automatisch "Important"), tenzij je een eigen lijst instelt.

`vip` en `important` zijn allebei beschikbaar als sensorattributen (zie [Aangemaakte entiteiten](../entities/)) en voeden allebei de filters en badges van de [eigen dashboardkaart](../card/) - VIP is een handmatige, blijvende markering op één evenement; Important is automatisch en geldt alleen in het jaar waarin een mijlpaal wordt bereikt.

Hetzelfde formulier eindigt met een veld **Takenlijsten**, waarin je de `todo.*`-lijsten kiest waarvan de nog openstaande taken een evenement moeten markeren. Elke evenementsensor heeft dan een attribuut `todo` (zie [Aangemaakte entiteiten](../entities/)) - `true` zolang er minstens één openstaande taak aan is gekoppeld, anders `false` - zodat een template, een automatisering of een andere kaart kan reageren op "voor dit evenement is nog iets te doen" zonder via de Annuals-kaart te gaan. Een taak wordt op dezelfde manier gekoppeld als de [dashboardkaart](../card-settings/#taken) het doet: eerst op vervaldatum, dan op de vraag of de eigen tekst het evenement noemt (volledige naam, naam, type, jubileumnummer), waarbij een taak die even goed bij twee evenementen past ongekoppeld blijft. Het attribuut wordt bijgewerkt zodra een van de gekozen lijsten verandert, en nog eens na middernacht als de volgende datum van elk evenement doorschuift; laat het veld leeg om dit uit te schakelen, en `todo` is dan gewoon overal `false`.

Dit veld staat bewust los van de eigen optie **Taken** van de dashboardkaart: dit werkt op de server en wordt gedeeld door alles wat de sensor leest, terwijl die van de kaart per kaart geldt en hem ook de taken zelf geeft, die hij nodig heeft om ze te kunnen laten afvinken. Meestal stel je ze op dezelfde lijsten in, maar geen van beide heeft de andere nodig.

## Evenementen importeren

![De keuze van de bron bij Evenementen importeren](../../../assets/docs/annuals-settings-import.png)

Kies een bron om vanuit te importeren - handig om een hele contactlijst, een kalender of de feestdagen van een land in één keer binnen te halen in plaats van evenementen één voor één toe te voegen:

- **[CSV](../import-csv/)** - een gewoon spreadsheetbestand, één rij per evenement.
- **[ICS-kalender](../import-calendar/#ics-kalender)** - een geëxporteerde "Verjaardagen"-kalender.
- **[vCard](../import-calendar/#vcard-bestand-vcf)** - een geëxporteerde contactkaart, ofwel de verjaardagen, ofwel elke andere datum van het contact (jaardagen, ...).
- **[Feestdagen](../holidays/)** - de feestdagen van een heel land (en desgewenst van een deelstaat/provincie).
- **[Beurzen](../stock-exchange/)** - de dagen waarop een beurs gesloten is, en de dagen waarop ze eerder sluit.

## Evenementen exporteren naar CSV

Maakt een CSV van elk evenement dat je hebt toegevoegd of uit een CSV-, ICS- of vCard-bestand hebt geïmporteerd, klaar om ongewijzigd weer te importeren of als back-up te bewaren - zie [Evenementen exporteren](../export/).

## Evenementen verwijderen

Verwijdert alleen de evenementen die een bepaalde bron echt heeft aangemaakt - **Uit ICS geïmporteerd**, **Uit vCard geïmporteerd**, **Feestdagen** of **Beurzen** - zonder met de hand toegevoegde evenementen, uit CSV geïmporteerde evenementen of evenementen uit een andere bron aan te raken. De eigen pagina van elke import legt de bijbehorende verwijderoptie in de juiste context uit. Feestdagen kunnen per land/regio in batches worden verwijderd, meerdere tegelijk of allemaal in één keer.

## Alle Annuals-gegevens verwijderen

Verwijdert elk evenement-item, de gedeelde kalenders en de hub zelf definitief - de hele integratie en alles wat ze heeft aangemaakt. Voordat er iets wordt verwijderd, moet je een waarschuwingsscherm bevestigen; dit kan niet ongedaan worden gemaakt.
