---
title: "Herinneringsblueprint"
description: "Op tijd herinnerd, zonder YAML te schrijven."
---

Een kant-en-klare [automatiseringsblueprint](https://github.com/somansch/annuals/blob/main/blueprints/automation/annuals/annual_reminders.yaml) dekt het gebruikelijke geval "herinner me van tevoren" zonder dat je zelf YAML schrijft:

[![Open je Home Assistant en toon het importvenster voor blueprints met een vooraf ingevulde blueprint.](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fraw.githubusercontent.com%2Fsomansch%2Fannuals%2Fmain%2Fblueprints%2Fautomation%2Fannuals%2Fannual_reminders.yaml)

- **Kies** ofwel een met de hand samengestelde lijst evenementen, ofwel elk evenement van een of meer gekozen types (bijv. alle verjaardagen en trouwdagen) - je hoeft entiteiten niet één voor één op te sommen of de automatisering bij te werken als je een nieuw evenement toevoegt.
- **Filter** op VIP en/of Important, elk afzonderlijk in te stellen op "moet" of "mag NIET" - en als beide actief zijn, kies je of ze samen moeten gelden (EN) of dat een van beide genoeg is (OF).
- **Meerdaagse evenementen (Multi-day events)**: bij een eenmalig evenement met een einddatum (een vakantiereis, een congres) tel je af naar de dag waarop het begint, de dag waarop het eindigt, of beide - elk met dezelfde drempels voor "dagen van tevoren". De herinnering aan het einde krijgt een eigen taak, dus "koffers pakken" afvinken slikt de herinnering aan de thuiskomst niet in.
- **Filter feestdagen (Holiday filters)** op **categorie** (Officieel, Schoolvakantie, Bankfeestdag, …) en op welk **deel van een meerdaagse vakantie** mag herinneren - begin, einde of de afzonderlijke dagen. Alles waarop het filter niet van toepassing is, komt erdoor, dus *Officieel + Schoolvakantie* met *Begin van de vakantie (Start of the break)* herinnert aan elke officiële feestdag, en aan schoolvakanties alleen op de dag waarop ze beginnen in plaats van op alle vijfenveertig. Beide zijn gewone beperkende filters en staan buiten de EN/OF-logica van VIP/Important.
- **Meerdere momenten vooraf** in één keer, bijv. `7,1,0` voor een week van tevoren, de dag ervoor en de dag zelf - elk is één seintje, geen herhaald gezeur.
- **Melden waar je wilt**, elk een eigen inklapbaar gedeelte - vrij te combineren:
  - **Melding in de mobiele app (Mobile App Notify)**: push naar een of meer apparaten via de Companion App, elk met een knop "Klaar" ("Done") om op te tikken - en met de foto van de persoon, als het evenement er een heeft (zie **Persoon** onder [Een evenement toevoegen](../events/)).
  - **Meldingen (Notifications)**: verschijnen in de eigen meldingenbel van Home Assistant, en/of houden een statushelper voor het dashboard (`input_text`) actueel voor een Markdown-/entiteitenkaart.
  - **Aankondiging via tekst-naar-spraak (Text-to-Speech Announcement)**: spreek de herinnering uit op een of meer mediaspelers via een TTS-engine naar keuze - meerdere herinneringen op dezelfde dag worden na elkaar aangekondigd, nooit door elkaar.
  - **Eigen acties (Custom Actions)**: al het andere met de normale actie-editor - e-mail/SMTP, WhatsApp/Telegram/Signal/ntfy, wat dan ook.
- **Aanpasbare tekst**: de titel en het bericht van de melding zijn templates die je kunt bewerken, met variabelen voor de naam, het type, het jubileumnummer, het aantal dagen en meer - het evenementtype en de aftelzin (`{{ ev_type }}`, `{{ reminder_message }}`) zijn al vertaald naar de ingestelde taal van Home Assistant.
- **Optioneel bijhouden in een takenlijst (To-do Tracking)**: elke herinnering wordt een taak op een takenlijst naar keuze, met de samengestelde titel van de melding als tekst - vervaldatum/-tijd en beschrijving worden automatisch ingevuld uit de eigen datum van het evenement en het bericht van de melding, dus je hoeft niets extra in te vullen. Voltooi je hem (vanuit de lijst, via de knop "Klaar" ("Done") in de mobiele melding, of direct vanaf de [dashboardkaart](../card-settings/#taken)), dan is de herinnering voorgoed afgehandeld: eenmaal afgevinkt wordt dat evenement ook door elk kanaal hierboven overgeslagen, en de taak wordt niet opnieuw aangemaakt door een later moment vooraf of een handmatige uitvoering.

Zie de eigen veldbeschrijvingen van de blueprint (zichtbaar als je er een automatisering van maakt) voor alle details over elke optie.
