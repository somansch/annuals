---
title: "Kleuren en animaties"
description: "Kleuren per element, evenementtype en status, en icoonanimaties."
---

## Rijkleuren

Zonder aanpassingen zegt de kleur van een rij hoe dichtbij het evenement is: gewone rijen krijgen de kleur **Accent**, de rijen van vandaag **Vandaag**, en de komende dagen **Binnenkort**. Alles hieronder is een keten waarin elke stap de vorige overschrijft, dus je kunt zo ver gaan als je wilt en dan stoppen:

1. **De eigen standaardwaarden van de kaart** - zo ziet een onaangeroerde kaart eruit.
2. **Ontwerp** - de kleur van elk element in een rij (Lay-out → Ontwerp): het blok Icoon, de accentbalk, de naam, het type, de aftelling, enzovoort. Hier ingesteld geldt ze voor elke rij.
3. **Evenementtypes** - zet **Rijen vormgeven per evenementtype** aan (Lay-out → Ontwerp) en elk type overschrijft Ontwerp voor zijn eigen rijen.
4. **Evenementstatus** - de blokken **Voorbije evenementen**, **Vandaag** en **Binnenkort** (Lay-out → Markeren) overschrijven beide, voor de rijen met die status.

**Rijen vormgeven per evenementtype** geeft elk evenementtype - en elke [ingesloten kalender](../card-settings/#externe-kalenders), waarvan de rijen bij de kalender horen en niet bij een gedeeld type - een eigen blok, ingeklapt tot de regel die het noemt. In de lijstlayout heeft elk blok vier instellingen, elk achter een eigen schakelaar - **Icoon**, **Accentbalk** en **Hele rij**, die het blok openen, elk met een **i** die zegt wat er wordt gekleurd en elk met de eigen kleurrij er direct onder - zodat het blok zo kort blijft als wat je echt gebruikt:

| Instelling | Kleurt |
| --- | --- |
| **Kleur van de hele rij** | de tekst van de rij, haar icoon en haar accentbalk samen |
| **Kleur van de accentbalk** | alleen de kolom [Accentbalk](../card-list/#rijkolommen) - staat er zolang die kolom in gebruik is |
| **Kleur van het icoon** | alleen het icoon vooraan in de rij |
| **Icoonanimatie** | de iconen van dat type - Pulseren, Stuiteren, Schudden, Draaien of Knipperen |

De Timeline-layout heeft geen rij om te tinten en geen balk om te kleuren, dus zijn blokken hebben **Kleur van de itemtekst** (de kopzin en de regel van het evenement in de Details-lijst), **Kleur van het icoon** (de punt, en de tekens in de kop en de Details-lijst) en dezelfde **Icoonanimatie**.

Elk kleurveld is standaard leeg, wat "de eigen kleur van dit type" betekent - die waarin de Timeline zijn punten tekent - en het kleurvakje van elk veld toont die kleur alvast, zodat een onaangeroerde rij al laat zien hoe ze eruit zal zien. Elke ingesloten kalender begint met de kleur die Home Assistant zelf voor die kalenderentiteit bewaart, dus twee kalenders zijn te onderscheiden voordat er iets is ingesteld.

**Evenementstatus** (Lay-out → Markeren) heeft het laatste woord. Drie blokken - **Voorbije evenementen**, **Vandaag**, **Binnenkort** - elk met een **Achtergrondkleur** (een tint over de hele rij), een **Kleur van de hele tekst**, een **Accentbalkkleur**, een **Icoonkleur** en een **Icoonanimatie**. Elk van de laatste vier heeft een gewone aan/uit-schakelaar: uit klapt de instelling weg en krijgt de rij wat daarvoor gold - de kleur van het evenementtype waar *Rijen vormgeven per evenementtype* aanstaat, de standaard uit Ontwerp waar dat niet zo is. Vandaag en Binnenkort beginnen met overschreven kleuren, en daardoor vallen ze op; het verleden overschrijft niets, en geen enkele status begint met een animatie, omdat elke animatie op *Geen* begint en een open veld dat niets verandert alleen maar een rij in de weg is. De Timeline krijgt dezelfde blokken, zonder *Achtergrondkleur* en *Accentbalkkleur* - die heeft hij geen van beide.

## Icoonanimaties

Een icoon kan een herhalende animatie hebben - **Pulseren**, **Stuiteren**, **Schudden**, **Draaien** of **Knipperen** - en die volgt dezelfde keten als de kleuren, dus je kunt er een voor de hele kaart instellen en die overschrijven waar het ertoe doet:

1. **Lay-out → Ontwerp → Icoon → Animatie** stelt één animatie in voor elk icoon op de kaart.
2. Elk **evenementtype** kan die overschrijven, op zijn eigen rij *Icoonanimatie* onder [Rijen vormgeven per evenementtype](#rijkleuren) - net als elke [ingesloten kalender](../card-settings/#externe-kalenders), onder dezelfde rij.
3. Elke **evenementstatus** kan beide overschrijven, op de eigen rij *Icoonanimatie* onder Lay-out → Markeren.

Alle drie gelden zowel in de lijst- als in de Timeline-layout. Elke stap begint op *Geen*, dus niets beweegt totdat je erom vraagt - handig om evenementen van vandaag of binnenkort in één oogopslag te laten opvallen:

![Pulserende icoonanimatie op een aankomende feestdag](/annuals/docs/holiday_small_animated.gif)

## Voorbeeld

Alles wat de kaart tekent, is in zijn editor in te stellen, element voor element: de kleuren van de naam, het type, de badge, de datum en het icoon van een rij, hun lettergroottes en hun stijlen vet/cursief/onderstreept/hoofdletters, de tinten voor verleden, vandaag en binnenkort, de eigen achtergrond van de kaart, uit welke kolommen een rij bestaat en in welke volgorde, en hetzelfde nog eens voor de Timeline, de Agenda en de minimale regel. Geen YAML, geen card-mod, geen CSS - en wat een kaart niet instelt, volgt je Home Assistant-thema, dus een onaangeroerde kaart past er vanzelf bij.

![Vijf weergaven die volledig in de editor opnieuw zijn vormgegeven - een lijst, een agenda, een minimale rij, een Timeline en een compacte regel, elk met eigen kleuren, lettertypen, badges en markeringen - met bewegende evenementiconen](/annuals/docs/annuals-card-presets-custom.gif)

Vijf weergaven, dezelfde evenementen, niets gemeen behalve de gegevens. Om een heel dashboard in één keer aan te kleden in plaats van kaart voor kaart, is elk van die instellingen ook een [CSS-variabele](../card-css/).
