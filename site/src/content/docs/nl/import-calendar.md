---
title: "Een kalender of contacten importeren"
description: "Evenementen binnenhalen uit een ICS-kalender of een vCard-bestand."
---

## ICS-kalender

1. **Upload** het `.ics`-bestand. Alleen items van een hele dag worden gelezen; items met een tijd (die niet op een verjaardag lijken) worden automatisch overgeslagen.
2. **Instellingen** - drie, allemaal optioneel:
   - **Voornaam/achternaam omwisselen voor alle items** tegelijk, voor een bronkalender die de achternaam eerst noemt.
   - **Gebruik het jaar uit de omschrijving van elk item in plaats van de startdatum.** Veel geëxporteerde "Verjaardagen"-kalenders zetten elk evenement op een vast plaatshouderjaar en verstoppen het echte geboortejaar als tekst in de omschrijving, bijv. "geb. 1985". Dit zoekt daar naar een aannemelijk jaar en gebruikt het als er een wordt gevonden; anders valt het terug op het jaar van de startdatum.
   - **Type evenement** om als te importeren - standaard Verjaardag.
3. **Controle** - elk item, bij grote contactlijsten één pagina tegelijk, met de voorgestelde splitsing in voornaam/achternaam (gesplitst op de laatste spatie, bijv. "Anna Maria Miller" → voornaam "Anna Maria", achternaam "Miller") en de verjaardag zelf, allemaal vooraf ingevuld en te bewerken, plus een selectievakje om een item weg te laten dat je niet wilt. Een veld **Terug naar de vorige pagina** bovenaan brengt je terug naar de vorige pagina, of vanaf de eerste pagina naar de stap Instellingen, zonder dat iets wat al is ingevoerd verloren gaat. De veldlabels op deze pagina worden alleen in het Engels getoond, ongeacht je taalinstelling.

Als de dag/maand en de naam van een item overeenkomen met een evenement dat je al hebt (van hetzelfde type), wordt het direct in de controlestap als mogelijk duplicaat gemarkeerd, met de naam van het bestaande item - laat het vakje "als nieuw aanmaken" uitgevinkt om dat bestaande item bij te werken in plaats van een tweede toe te voegen, of vink het aan om beide naast elkaar te houden.

Net als bij CSV-import werkt een latere herhaling voor dezelfde kalender exact overeenkomende items ter plekke bij (op type + dag/maand + naam) in plaats van duplicaten aan te maken - en alles wat in de controlestap is gemist, kun je achteraf altijd corrigeren via de eigen knop **Configureer** van dat item, net als bij elk met de hand toegevoegd evenement.

## vCard-bestand (.vcf)

Zoek het **hub-item "Annuals-instellingen"**, klik op **Configureer** en kies **"Evenementen importeren" → "vCard"** - dit opent eerst een keuze uit twee mogelijkheden:

- **Verjaardagen importeren** - de wizard is gelijk aan die van de ICS-import - uploaden, dan de instellingen (voornaam/achternaam omwisselen, het type evenement kiezen), dan de controle in pagina's met bewerkbare naam/datum, herkenning van duplicaten, de keuze tussen nieuw aanmaken en het bestaande bijwerken, en het veld **Terug naar de vorige pagina**. Alleen contacten met een ingevulde verjaardag worden gelezen - al het andere wordt overgeslagen.
- **Overige datums importeren (jaardagen, ...)** - leest elke datum van een contact *behalve* de verjaardag: het standaardveld "Anniversary", plus elke datum met een eigen label die je contacten-app per contact laat toevoegen (bijv. "Anniversary", "Other" of een zelf getypt label). Omdat dit niet allemaal hetzelfde soort evenement is, hoef je vooraf geen type te kiezen - de stap met instellingen biedt alleen de schakelaar om de namen om te wisselen, en elk item krijgt in de controle een eigen keuzelijst voor het type evenement, standaard Trouwdag voor alles met het label "Anniversary" en anders Aangepast (het gevonden label staat bij elk item, zodat een verkeerde gok makkelijk te zien en te corrigeren is).

Een van beide later opnieuw uitvoeren voor dezelfde contacten/datums werkt exact overeenkomende items ter plekke bij, net als bij ICS/CSV-import.
