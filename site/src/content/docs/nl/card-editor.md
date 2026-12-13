---
title: "De visuele editor"
description: "Hoe de editor is ingedeeld, en waarom hij maar een deel van zichzelf toont."
---

![De visuele editor van de Annuals-kaart](../../../assets/docs/annuals-card-editor.png)

De editor bestaat uit twee panelen. **Instellingen** bevat wat de kaart toont - **Algemeen** (titel, taal, datumnotatie), **Evenementen** (welke types erbij horen, feestdagen, taken, externe kalenders) en **Periode** (dagen vooruit, dagen in het verleden, de drempel voor "binnenkort"). **Lay-out** bevat hoe hij eruitziet - **Algemeen** (lijst of Timeline, en de evenementfilters), **Lijstweergave** (de rijkolommen, scheidingen, acties bij tikken), **Timeline**, **Ontwerp** (één blok per element: kleur, lettertype, stijl), **Markeren** (badges en de kleuren per status) en **Kaartachtergrond**.

Dat zijn veel instellingen, en een formulier dat ze allemaal tegelijk toont, zou onbruikbaar zijn. Daarom toont de editor alleen wat jouw kaart echt kan gebruiken, en niets anders. Op de tabbladen **Ontwerp** en **Markeren** klapt elk blok bovendien in tot één regel: het tabblad somt op wat er in te stellen is, en een klik op een regel opent hem - de kleur en het lettertype van een element bij Ontwerp, de kleuren van een evenementtype of een ingesloten kalender verderop op datzelfde tabblad, het icoon en de kleuren van een badge of de eigen kleuren van een status bij Markeren. Open je er een, dan sluit de vorige. De schakelaars op zo'n regel blijven gewoon werken, dus een badge zet je nog steeds aan en op zijn plek vanaf de regel die hem noemt. Een instelling verschijnt als een van deze twee dingen geldt:

- **De gegevens bestaan.** De instellingen voor Tijd, Locatie en Beschrijving wachten tot er een [externe kalender](../card-settings/#externe-kalenders) is ingesloten; het taakfilter en de taakbadge wachten op een [takenlijst](../card-settings/#taken); de feestdaginstellingen wachten tot feestdagen bij de gekozen evenementtypes horen, en elk evenementtype krijgt alleen een eigen blok zolang dat type is gekozen.
- **De functie staat aan.** Een kleurveld verschijnt zodra de eigen schakelaar aanstaat; het blok van de Accentbalk verschijnt zodra die kolom in de rij staat; de drie regels van het Datumblok verschijnen met de kolom Datumblok; elke instelling die alleen voor de lijst geldt, verdwijnt in de Timeline-layout en omgekeerd; en het hele paneel Timeline klapt in tot een opmerking van één regel zolang de kaart in de lijstlayout staat.

Twee regels voorkomen dat dit iets verbergt wat je nog nodig hebt. **Alles wat je echt hebt ingesteld, blijft zichtbaar**, ook als de bron ervan verdwijnt - verwijder een takenlijst en de taakinstellingen die je had gemaakt, staan er nog, klaar voor de volgende. En een `{placeholder}` in een kolom [Eigen tekst](../card-list/#rijkolommen) telt als gebruik van dat veld, dus `{name} turns {occurrence}` houdt Naam en Jubileum in de lijst van Ontwerp.

Elke rij heeft een **"i"** met een zin over wat ze doet, zodat je nergens alleen op het label hoeft te gokken.

## Waar vind je wat

| Plek in de editor | Beschreven in |
| --- | --- |
| Instellingen → **Algemeen** | Kaarttitel, een gedeelte **Knoppen** voor de [+ en het potlood en de prullenbak van de rij](../card-navigation/#toevoegen-bewerken-en-verwijderen-vanaf-de-kaart), dan **Tekst en opmaak**: de [regel "geen evenementen"](../card/), [Datumnotatie](../card-settings/#datumnotatie), Taal en Aftellen |
| Instellingen → **Evenementen** | [Feestdagen uit meerdere plaatsen](../card-settings/#feestdagen-uit-meerdere-plaatsen), [Taken](../card-settings/#taken), [Externe kalenders](../card-settings/#externe-kalenders) |
| Instellingen → **Periode** | [**Voorbij is voorbij**](../card-settings/#wat-voorbij-is), dagen vooruit, dagen in het verleden en de drempel voor "binnenkort" - één schakelaar en drie gewone getalvelden; met [Kalendernavigatie](../card-navigation/#kalendernavigatie) aan bepalen ze de lijst waarmee de kaart opent, en een periode waarnaar je bladert, negeert alles behalve de drempel |
| Lay-out → **Algemeen** | De keuze van de layout, en de filters VIP / Important / open taken |
| Lay-out → **Lijstweergave** | [Kalendernavigatie](../card-navigation/#kalendernavigatie), [Rijkolommen](../card-list/#rijkolommen), [Dag-, week- en maandscheidingen](../card-list/#dag--week--en-maandscheidingen), [Gedrag bij klikken/tikken op een rij](../card-list/#gedrag-bij-klikkentikken-op-een-rij), en het inklappen en *Minimaal* onder [Kaartgrootte](../card/#kaartgrootte) |
| Lay-out → **Timeline** | [Timeline-layout](../card-timeline/) |
| Lay-out → **Ontwerp** en **Markeren** | [Rijkleuren](../card-design/#rijkleuren), [Icoonanimaties](../card-design/#icoonanimaties) - en daarmee de eigen kleur en het eigen lettertype van elk element, plus een blok **Knoppen** voor de [grootte, het icoon en de kleur van de drie knoppen](../card-navigation/#toevoegen-bewerken-en-verwijderen-vanaf-de-kaart) |
| Lay-out → **Kaartachtergrond** | Een kleur, een afbeelding, het formaat en de dekking ervan, allemaal achter één schakelaar |
