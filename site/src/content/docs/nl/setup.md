---
title: "Instellen"
description: "Van de installatie tot het eerste evenement op een dashboard."
---

De eerste keer dat je naar **Instellingen → Apparaten en diensten → Integratie toevoegen → "Annuals"** gaat, worden alleen het **hub-item "Annuals-instellingen"** en de gedeelde kalenders aangemaakt - geen evenementformulier, nog niets om in te vullen. Je evenementen voeg je daarna toe, één voor één of allemaal tegelijk ([Annuals-instellingen](../settings/)).

## Snel aan de slag

1. **Installeer** via de [Marketplace (HACS)](../installation/#marketplace-hacs) (of [handmatig](../installation/#handmatig)).
2. **Instellingen → Apparaten en diensten → Integratie toevoegen → "Annuals"** - dit maakt alleen de gedeelde hub "Annuals-instellingen" aan, nog geen evenementformulier.
3. Open de nieuwe tegel **"Annuals"** en klik op **Item toevoegen** om je eerste evenement aan te maken - een naam, een type (bijv. Verjaardag) en een dag/maand (jaar optioneel) ([Een evenement toevoegen](../events/)). Herhaal dat voor elk evenement, haal een hele lijst in één keer binnen via import uit [CSV](../import-csv/), [ICS](../import-calendar/#ics-kalender) of [vCard](../import-calendar/#vcard-bestand-vcf), of voeg de [feestdagen](../holidays/) van een land toe.
4. Zet de evenementen op een dashboard, op een van deze manieren:
   - Zet de aangemaakte `calendar.annuals_*`-entiteiten in de [Agenda-kaart van Home Assistant](../card/#agenda-kaart-van-home-assistant) of in een andere bestaande kaart die kalenderentiteiten ondersteunt.
   - Of gebruik de [eigen dashboardkaart](../card/) voor een speciaal gemaakte lijst-, compacte of tijdlijnweergave, en voeg daar desgewenst ook je al bestaande kalenders aan toe ([Externe kalenders](../card-settings/#externe-kalenders)).
5. Wil je van tevoren worden herinnerd in plaats van het alleen op te zoeken? Importeer de meegeleverde [herinneringsblueprint](../blueprint/) en maak er een automatisering van - geen YAML nodig.
