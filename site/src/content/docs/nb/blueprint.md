---
title: "Påminnelsesblåkopi"
description: "Påminnelser i god tid, uten å skrive YAML."
---

En [blåkopi](https://github.com/somansch/annuals/blob/main/blueprints/automation/annuals/annual_reminders.yaml) til en automasjon som er klar til bruk, dekker det vanlige tilfellet «minn meg på det i god tid» uten at du selv skriver YAML:

[![Åpne Home Assistant-installasjonen din og vis importdialogen for blåkopier med en bestemt blåkopi forhåndsutfylt.](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fraw.githubusercontent.com%2Fsomansch%2Fannuals%2Fmain%2Fblueprints%2Fautomation%2Fannuals%2Fannual_reminders.yaml)

- **Velg** enten en håndplukket liste over hendelser eller alle hendelser av én eller flere valgte typer (f.eks. alle bursdager og bryllupsdager) – du trenger ikke å føre opp entiteter én for én eller oppdatere automasjonen når du legger til en ny hendelse.
- **Filtrer** på VIP og/eller Important, hver for seg satt til «må være» eller «må IKKE være» – og når begge er aktive, velger du om de må passe samtidig (AND) eller om det holder med én av dem (OR).
- **Flerdagshendelser (Multi-day events)**: For en engangshendelse med sluttdato (en ferietur, en konferanse) teller du ned til dagen den begynner, dagen den slutter, eller begge – hver med de samme «dager før»-grensene. Påminnelsen om slutten får sitt eget gjøremål, så når du krysser av «pakk koffertene», forsvinner ikke påminnelsen om hjemreisen.
- **Filtrer helligdager (Holiday filters)** på **kategori** (Offentlig, Skoleferie, Bankfridag, …) og på hvilken **del av en flerdagers ferie** som skal gi påminnelse – starten, slutten eller de enkelte dagene. Alt filteret ikke gjelder for, slipper gjennom, så *Offentlig + Skoleferie* med *Starten av ferien* minner om alle offentlige helligdager, og om skoleferier bare på dagen de begynner, og ikke på alle førtifem. Begge er rene innsnevrende filtre og holder seg utenfor AND/OR-logikken for VIP/Important.
- **Flere påminnelser på forhånd** på én gang, f.eks. `7,1,0` for en uke før, dagen før og selve dagen – hver er ett enkelt varsel, ikke mas som gjentas.
- **Varsle hvor som helst**, hver i sin egen sammenleggbare seksjon – kombiner fritt:
  - **Varsel i mobilappen (Mobile App Notify)**: push til én eller flere enheter via Companion App, hver med en «Done»-knapp å trykke på – og med personens bilde, der hendelsen har et (se **Person** under [Legge til en hendelse](../events/)).
  - **Varsler (Notifications)**: vis dem i Home Assistants egen varslingsbjelle, og/eller hold en statushjelper for dashbordet (`input_text`) oppdatert for et Markdown-/entitetskort.
  - **Opplesning med tekst til tale (Text-to-Speech Announcement)**: les opp påminnelsen på én eller flere mediespillere med en hvilken som helst TTS-motor – flere påminnelser samme dag leses opp etter hverandre, aldri oppå hverandre.
  - **Egne handlinger (Custom Actions)**: alt annet med den vanlige handlingseditoren – e-post/SMTP, WhatsApp/Telegram/Signal/ntfy, hva som helst.
- **Tekst du kan tilpasse**: Tittelen og meldingen i varselet er maler du kan redigere, med variabler for hendelsens navn, type, jubileumsnummer, dager igjen og mer – hendelsestypen og nedtellingsfrasen (`{{ ev_type }}`, `{{ reminder_message }}`) kommer ferdig oversatt til språket som er satt i Home Assistant.
- **Valgfri sporing med en gjøremålsliste**: Hver påminnelse som forfaller, blir et gjøremål på en gjøremålsliste du velger, med den ferdige varseltittelen som tekst – forfallsdato/-klokkeslett og beskrivelse settes automatisk fra hendelsens egen dato og varselmeldingen, så det er ikke noe mer å fylle ut. Når du fullfører det (fra listen, med «Done»-knappen i mobilvarselet eller rett fra [dashbordkortet](../card-settings/#gjøremål)), er påminnelsen avsluttet for godt: Når det er krysset av, hopper alle kanalene over også over den hendelsen, og den opprettes ikke igjen av en senere påminnelse eller en ny kjøring for hånd.

Se blåkopiens egne feltbeskrivelser (som vises når du oppretter en automasjon fra den) for alle detaljer om hvert alternativ.
