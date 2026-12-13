---
title: "De kaart"
description: "De kaart toevoegen, zijn taal, zijn grootte, en de eigen Agenda-kaart van Home Assistant."
---

Annuals levert een eigen Lovelace-kaart mee (`custom:annuals-card`). Er is geen apart frontendpakket om te installeren: hij zit bij de integratie en registreert zichzelf automatisch.

Voeg hem op de gewone manier aan een dashboard toe - zoek naar "Annuals Card" in de kaartkiezer - of voeg hem **per entiteit** toe. Kies je daar een Annuals-evenementsensor, een van de eigen kalenders van Annuals of een andere kalender, dan staat de kaart tussen de suggesties, al ingesteld voor wat je hebt gekozen.

Alles daarna stel je in de visuele editor in, zonder YAML: welke evenementtypes worden getoond, het tijdvenster, de filters VIP en Important, het uiterlijk van elk element in een rij, hoe rijen van het verleden, vandaag en binnenkort eruitzien, en een optionele achtergrondafbeelding of -kleur. Heb je van een feestdag de werkelijke *en* de vervangende datum geïmporteerd, dan vouwt **Voorkeur voor vervangende datum** (Instellingen → Evenementen) het paar samen tot één item - het achtervoegsel "(observed)" vervalt en het duplicaat wordt verborgen.

De eigen tekst van de kaart (niet de entiteiten/configuratie van de integratie, die de taalinstelling van je server volgen) volgt **de taal van je persoonlijke profiel** - de **Taal** op je profielpagina (klik op je naam onderaan de zijbalk) - en is beschikbaar in dezelfde 18 talen als de rest van de integratie.

Wil je dat per kaart anders, zet **Taal** (Instellingen → Algemeen) dan op een van die 18 taalcodes: de kaart leest dan voor iedereen hetzelfde, van wie het profiel ook is - handig voor een tablet aan de muur, een gedeeld dashboard voor het huishouden, of gewoon een kaart die je in een bepaalde taal wilt. Het geldt voor de eigen tekst van de kaart en voor zijn datum-/tijdnotatie samen, dus die twee komen nooit in verschillende talen terecht. Op **Automatisch** ziet elke kijker zijn eigen taal, precies als voorheen. De *editor* van de kaart blijft altijd in de taal van je eigen profiel, dus als je een kaart vastzet op een taal die je niet leest, zit je nooit vast in een formulier waar je niet meer uitkomt. Ontbreekt er een taal? De link **"Ontbreekt jouw taal?"** er direct onder opent een vooraf ingevuld functieverzoek ervoor.

**Tekst zonder evenementen** (Instellingen → Algemeen) is wat de kaart in plaats van de lijst schrijft als er niets te tonen is. Leeg gelaten blijft het de ingebouwde zin, vertaald naar de taal waarin de kaart wordt gelezen - net zoals een lege **Kaarttitel** de standaardtitel houdt. Het uiterlijk ervan staat in Lay-out → **Ontwerp**, in een blok direct onder Kaarttitel: een kleur, een grootte en de vier stijlschakelaars, zoals bij elk ander element. Beide layouts vallen op dezelfde regel terug, dus het blok staat er altijd, los van de rijkolommen.

Eén integratie, zes manieren om dezelfde evenementen te lezen - de lijstweergave, de Timeline, een compacte kaart van één regel, de minimale rij, de taken die hij bijhoudt, en een lijst in agendastijl:

![Zes weergaven van dezelfde evenementen naast elkaar: de lijst met haar zoekveld, de Timeline, een compacte kaart van één regel, de minimale rij, de taken die hij bijhoudt, en een agenda waarvan de balk met kalendernavigatie boven één datumblok per dag staat](../../../assets/docs/annuals-card-summary.png)

## Kaartgrootte

Een kaart in een weergave met **secties** kan van grootte veranderen: open de editor, kies het tabblad **Indeling**, en één schuifregelaar bepaalt de breedte in twaalfden van de sectie, de andere de hoogte in rijen van 56px. De kaart neemt precies wat hij krijgt. De hoogte volgt de inhoud totdat je een aantal rijen vastzet - **automatische hoogte** - want dat is wat deze kaart is: een lijst zo lang als de evenementen erin. Zet je hem korter vast dan zijn evenementen, dan schuift de lijst binnen de hoogte die hij heeft.

Het minimum is **één rij**, en **zes van de twaalf kolommen** in de lijstlayout: onder ongeveer 240px lopen de rijen buiten hun eigen breedte en breken namen af tot de kaart twee keer zo hoog is. De **Timeline** vraagt er vier, omdat het één horizontale as is die ook veel smaller nog klopt.

![Een hoge lijstkaart, na vijf evenementen ingeklapt met een pijltje eronder, een Timeline-kaart, en een kaart van één rij hoog met één evenement](../../../assets/docs/annuals-card-flexible-sizing.png)

**De rest inklappen** (Lay-out → **Lijstweergave**) toont alleen de eerste paar evenementen en zet de rest achter een pijltje, waarbij **Zichtbare evenementen** zegt hoeveel ervoor staan - drie, tenzij je iets anders instelt. De rest wordt pas opgebouwd als je op het pijltje tikt, dus een lange ingeklapte lijst kost niets. Het pijltje staat onder de lijst en niet erin, en blijft staan terwijl de lijst erboven schuift. Erop tikken is een kijkje, geen instelling: het wordt nooit in het dashboard opgeslagen, dus een kaart op je telefoon uitklappen klapt hem niet voor alle anderen uit. Alleen in de lijstlayout - de [Timeline](../card-timeline/) heeft al zijn eigen **Details** onder de as.

**Minimaal (één rij, smalle rand)** staat direct onder *Compact* op datzelfde tabblad en wordt aangeboden zolang Compact aanstaat. Het maakt de eigen randen van de kaart kleiner, van 16px naar 6px, en de eigen ruimte van de rij van 6px naar 2px, en daardoor past één rij in een kaart van één rasterrij hoog - alleen al de gewone randen nemen er meer dan de helft van in, en een rij met een icoon heeft 42px van de 56 nodig. De rij staat gecentreerd in de hoogte die overblijft, in plaats van aan de bovenrand te hangen. Beide zijn bedoeld voor een kaart met **één evenement**: bij meer wordt de rest afgesneden of moet je schuiven, precies als voorheen.

## Agenda-kaart van Home Assistant

Voeg een **Agenda-kaart** toe met een of meer van de `calendar.annuals_<type>`-entiteiten voor een kalenderweergave van Home Assistant zelf:

![De kalenders per type](../../../assets/docs/calendars.png)

**De eigen `calendar.annuals_*`-entiteiten van Annuals werken precies zoals elke andere Home Assistant-kalender** - zet ze in de Agenda-kaart van Home Assistant, of in een andere aangepaste kaart die kalenderentiteiten ondersteunt. **Of draai het om:** gebruik de eigen dashboardkaart van Annuals en haal je *bestaande* kalenders (Google, CalDAV, Lokale kalender, ...) naast de evenementen van Annuals in dezelfde kaart - zie [Externe kalenders](../card-settings/#externe-kalenders).
