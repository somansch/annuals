---
title: "Påmindelses-blueprint"
description: "Påmindelser i forvejen, uden at skrive YAML."
---

Et brugsklart [blueprint](https://github.com/somansch/annuals/blob/main/blueprints/automation/annuals/annual_reminders.yaml) til automatiseringer dækker det almindelige "påmind mig i forvejen", uden at du selv skal skrive YAML:

[![Åbn din Home Assistant, og vis dialogen til import af blueprints med et bestemt blueprint udfyldt på forhånd.](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fraw.githubusercontent.com%2Fsomansch%2Fannuals%2Fmain%2Fblueprints%2Fautomation%2Fannuals%2Fannual_reminders.yaml)

- **Vælg** enten en håndplukket liste af begivenheder eller hver begivenhed af en eller flere valgte typer (f.eks. alle fødselsdage og bryllupsdage) – ingen grund til at angive entiteter én for én eller opdatere automatiseringen, når du tilføjer en ny begivenhed.
- **Filtrér** efter VIP og/eller Important, hver for sig sat til "skal være" (Must be) eller "må IKKE være" (Must NOT be) – og når begge er aktive, vælger du, om de skal passe sammen (AND), eller om én af dem er nok (OR).
- **Flerdagsbegivenheder** (Multi-day events): for en engangsbegivenhed med en slutdato (en ferierejse, en konference) tælles der ned til den dag, den begynder, den dag, den slutter, eller begge – hver med de samme "dage før"-grænser. Påmindelsen om slutningen får sit eget punkt på huskelisten, så afkrydsningen af "pak taskerne" ikke sluger påmindelsen om hjemkomsten.
- **Filtrér helligdage** (Holiday filters) efter **kategori** (Offentlig (Public), Skoleferie (School), Bankfridag (Bank), …) og efter, hvilken **del af en ferie over flere dage** der må påminde – start, slut eller de enkelte dage. Alt, som filteret ikke gælder for, slipper igennem, så *Offentlig + Skoleferie* (Public + School) med *Feriens start* (Start of the break) påminder om hver offentlig helligdag og om skoleferier kun på den dag, de begynder, og ikke på alle femogfyrre. Begge er rene filtre, der indsnævrer, og holder sig uden for AND/OR-logikken for VIP/Important.
- **Flere varsler** på én gang, f.eks. `7,1,0` for en uge før, dagen før og selve dagen – hvert er et enkelt ping, ikke en gentagen plage.
- **Giv besked hvor som helst**, hver i sit eget sammenklappelige afsnit – bland frit:
  - **Besked i mobilappen** (Mobile App Notify): push til en eller flere enheder via Companion App, hver med en knap "Færdig" (Done), der kan trykkes på – og med personens billede, hvor begivenheden har et (se **Person** under [Tilføj en begivenhed](../events/)).
  - **Notifikationer** (Notifications): vises i Home Assistants egen notifikationsklokke og/eller holder en statushjælper til betjeningspanelet (`input_text`) opdateret til et Markdown-/entitetskort.
  - **Oplæsning med tekst-til-tale** (Text-to-Speech Announcement): læs påmindelsen op på en eller flere medieafspillere via en hvilken som helst TTS-motor – flere påmindelser samme dag læses op efter hinanden og overlapper aldrig.
  - **Egne handlinger** (Custom Actions): alt andet med den almindelige handlingseditor – e-mail/SMTP, WhatsApp/Telegram/Signal/ntfy, hvad som helst.
- **Tekst, der kan tilpasses** (Notification Content): notifikationens titel og besked er skabeloner, du kan redigere, med variabler for begivenhedens navn, type, jubilæumsnummer, dage tilbage og mere – begivenhedstypen og nedtællingsteksten (`{{ ev_type }}`, `{{ reminder_message }}`) er på forhånd oversat til det sprog, der er indstillet i Home Assistant.
- **Valgfri sporing på en huskeliste** (To-do Tracking): hver aktuel påmindelse bliver til et punkt på en huskeliste efter dit valg med notifikationens færdige titel som tekst – forfaldsdato/-tidspunkt og beskrivelse sættes automatisk ud fra begivenhedens egen dato og notifikationens besked, så der ikke er mere at udfylde. Når det fuldføres (fra listen, via knappen "Færdig" i mobilnotifikationen eller direkte fra [kortet](../card-settings/#opgaver)), er påmindelsen afgjort for alvor: når den er krydset af, springes den begivenhed også over af hver kanal ovenfor og oprettes ikke igen af et senere varsel eller en ny manuel kørsel.

Se blueprintets egne feltbeskrivelser (synlige, når du opretter en automatisering ud fra det) for alle detaljer om hver indstilling.
