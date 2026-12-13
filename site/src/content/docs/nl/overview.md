---
title: "Overzicht"
description: "Wat Annuals doet en waar het goed voor is."
---

![Zes weergaven van dezelfde evenementen naast elkaar: de lijst met haar zoekveld, de Timeline, een compacte kaart van één regel, de minimale rij, de taken die hij bijhoudt, en een agenda waarvan de balk met kalendernavigatie boven één datumblok per dag staat](../../../assets/docs/annuals-card-summary.png)

Verjaardagen, feestdagen, jaardagen en andere jaarlijkse datums bijhouden betekent meestal een aparte app waar je aan moet denken, of een kalenderitem dat alleen "Anna's verjaardag" zegt zonder te vermelden dat het dit jaar haar 30e is. Annuals brengt dat naar Home Assistant, zodat het op je dashboard kan staan, je bestaande meldingsautomatiseringen kan voeden en antwoord geeft op "hoeveel dagen tot X, en de hoeveelste is het" zonder dat je elk jaar iets met de hand hoeft bij te houden.

## Waar het goed voor is

- **Mis nooit meer een verjaardag of jaardag** - krijg op de ochtend zelf een melding, of een week voor een mijlpaal een seintje, met je bestaande meldingen (mobiele app, Alexa, TTS, wat je al hebt) of met de meegeleverde [herinneringsblueprint](blueprint/), die dat zonder YAML voor je instelt.
- **Zie in één oogopslag de hoeveelste het is** - "Anna wordt 30" in plaats van alleen "Anna's verjaardag", automatisch berekend uit het jaar dat je één keer hebt ingevoerd.
- **Houd meer bij dan verjaardagen** - feestdagen, naamdagen, trouwdagen, sterfdagen, verjaardagen van huisdieren, werkjubilea of iets eigens, elk met een eigen icoon en een verzamelkalender.
- **Importeer alle feestdagen van een land** in een paar klikken, ingedeeld in categorieën (officieel, bank, schoolvakanties, religieus, ...) - en kies precies welke je wilt.
- **Weet wanneer de beurs gesloten is** - importeer de dagen waarop New York, Londen, Frankfurt, Tokio of een andere beurs gesloten is of eerder sluit, als [beursdagen](stock-exchange/) met een eigen kalender: *New York Stock Exchange gesloten vanaf 13:00*, voor de dag na Thanksgiving.
- **Laat opvallen wat het belangrijkst is** - markeer naaste familie als **VIP** zodat die er altijd uitspringt, en laat ronde mijlpalen (18e, 30e, 50e, ...) zichzelf automatisch als **Important** markeren, zowel op de meegeleverde dashboardkaart als in je eigen automatiseringen.
- **Haal een hele contactlijst in één keer binnen** via import uit CSV, ICS-kalender of vCard, in plaats van items één voor één toe te voegen.
- **Tel af naar één datum die niet terugkomt** - een geboekte vakantie, een afspraak, een leverdatum - met een **eenmalig evenement**, dat zichzelf automatisch opruimt op de dag nadat het voorbij is.
- **Zie wat er nog te doen is** - wijs de kaart je takenlijsten aan en elk evenement met een openstaande taak krijgt een pinbadge op zijn icoon, waarop je kunt klikken om de taak af te vinken ([Taken](card-settings/#taken)).
- **Zie alles op één plek** - neem je bestaande Home Assistant-kalenders (Google, CalDAV, Lokale kalender, ...) op naast de evenementen van Annuals zelf, in dezelfde dashboardkaart, als lijst met rijen, als compacte zin van één regel of als horizontale tijdlijn.

## Hoe het werkt

Annuals houdt jaarlijks terugkerende evenementen bij - verjaardagen, feestdagen, jaardagen, naamdagen, trouwdagen, sterfdagen of iets eigens - en meldt voor elk ervan hoeveel dagen het nog duurt tot de volgende keer en de hoeveelste keer dat is (bijv. iemands 30e verjaardag).

Elk evenement is een eigen configuratie-item, hetzelfde patroon dat Home Assistant gebruikt voor integraties in de stijl van een "helper" (Generieke thermostaat, Drempelwaarde, Afgeleide, ...). Om later een bepaald evenement te vinden en te bewerken is daarom geen eigen kiezer in deze integratie nodig - **Instellingen → Apparaten en diensten** heeft al een zoekveld, en een klik op **Configureer** bij een item opent het formulier van dat ene evenement, ingevuld en klaar om te bewerken.

**Vragen, feedback of gewoon benieuwd wat anderen ermee doen?** Doe mee aan de discussie in het [topic op de Home Assistant Community](https://community.home-assistant.io/t/annuals-more-than-just-a-birthday-tracker/1017120).
