---
title: "Bijzondere dagen"
description: "Schrikkeljaren, en de dagen van mensen die zijn overleden."
---

## Schrikkeljaren

De integratie houdt rekening met schrikkeljaren (29 februari) bij het berekenen van het aantal dagen tot de volgende jaardag.

Een verjaardag op 29 februari wordt correct berekend, en hij schuift niet door naar 1 maart — in niet-schrikkeljaren valt hij in plaats daarvan terug op 28 februari.

Concreet:
- Schrikkeljaar (bijv. 2028): het evenement valt precies op 29 februari.
- Geen schrikkeljaar (2025, 2026, 2027, 2029, …): het evenement valt op 28 februari.

Dit is een bewuste keuze: ze garandeert dat het evenement elk jaar plaatsvindt (niet maar eens in de vier jaar), en `occurrence_number` (bijv. "wordt 30") telt nog steeds goed, omdat het simpelweg wordt berekend als doeljaar - geboortejaar, los van de exacte dag.

## Dagen van mensen die zijn overleden

Een verjaardag wordt vaak aangehouden nadat iemand er niet meer is - om de dag te herdenken, niet om te horen dat iemand "vandaag 90 wordt". Het formulier voor jaarlijkse evenementen heeft daarvoor de schakelaar **Overleden**, bij verjaardagen, naamdagen, verjaardagen van huisdieren en trouwdagen. Bij het toevoegen van een evenement wordt de schakelaar getoond ongeacht het type, omdat het type op datzelfde formulier wordt gekozen en een formulier een veld niet kan verbergen op basis van de waarde van een ander veld; bij de andere types heeft hij geen effect, en het formulier zegt dat ook. Bij het bewerken is het type bekend, en staat de schakelaar er alleen bij die vier. Het evenement blijft bestaan, met zijn jaar en jubileumnummer, en drie dingen veranderen:

- De sensor heeft `deceased: true`, zodat een template of een automatisering zo'n dag kan onderscheiden zonder iemand bij naam te noemen - `selectattr('attributes.deceased', 'equalto', false)` houdt de levenden over.
- Zijn `reminder_message` luidt *Zou vandaag zijn geweest* / *Zou over 7 dagen zijn geweest* in plaats van *Vandaag* / *over 7 dagen*, in de taal van de server - en dat is wat de melding van de meegeleverde herinneringsblueprint zegt.
- De kaart formuleert de Timeline-zin als *Anna's 90e verjaardag zou vandaag zijn geweest*, en de rij is standaard gedempt; **Evenementen van overledenen** onder Lay-out → Algemeen zet haar op gedempt, verborgen of getekend als elk ander evenement. **Alleen overledenen**, naast de filters VIP en Important, beperkt de kaart tot die dagen - een eigen kaart voor gedenkdagen.

De markering wordt nooit afgeleid uit een sterfdag-item: de dag van overlijden is vaak onbekend, en een naam is geen identiteit. Import en export via CSV nemen haar mee als kolom `deceased`.

![De kaart in de Timeline-layout: Matthews 95e verjaardag zou morgen zijn geweest als zin boven de as, en in de lijst eronder die en Coopers 5e huisdierverjaardag gedempt tussen de andere evenementen, elk geformuleerd als zou zijn geweest](../../../assets/docs/annuals-card-deceased.png)
