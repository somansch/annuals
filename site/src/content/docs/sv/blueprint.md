---
title: "Påminnelse-blueprint"
description: "Påminnelser i förväg, utan att skriva någon YAML."
---

En färdig [blueprint](https://github.com/somansch/annuals/blob/main/blueprints/automation/annuals/annual_reminders.yaml) för automationer täcker det vanliga fallet ”påminn mig i förväg” utan att du skriver någon YAML själv:

[![Öppna din Home Assistant-instans och visa dialogrutan för import av blueprints med en viss blueprint ifylld.](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fraw.githubusercontent.com%2Fsomansch%2Fannuals%2Fmain%2Fblueprints%2Fautomation%2Fannuals%2Fannual_reminders.yaml)

- **Välj** antingen en handplockad lista med händelser eller varje händelse av en eller flera valda typer (t.ex. alla födelsedagar och bröllopsdagar) – du behöver inte lista entiteter en och en eller uppdatera automationen när du lägger till en ny händelse.
- **Filtrera** på VIP och/eller Important, var och en inställd för sig på ”måste vara” (must be) eller ”får INTE vara” (must NOT be) – och när båda är aktiva väljer du om de måste stämma tillsammans (OCH, AND) eller om det räcker med en av dem (ELLER, OR).
- **Flerdagshändelser** (Multi-day events): för en engångshändelse med ett slutdatum (en semesterresa, en konferens) räknar du ned till dagen den börjar, dagen den slutar eller båda – med samma trösklar för ”dagar före” för var och en. Påminnelsen om slutet får en egen uppgift, så att avbockningen av ”packa väskorna” inte sväljer påminnelsen om hemresan.
- **Filtrera helgdagar** efter **kategori** (Allmän (Public), Skollov (School), Bankfridag (Bank), …) och efter vilken **del av ett lov på flera dagar** som får påminna – starten, slutet eller de enskilda dagarna. Allt som filtret inte gäller för släpps igenom, så *Allmän + Skollov* med *Lovets start* (*Start of the break*) påminner om varje allmän helgdag, och om skollov bara den dag de börjar i stället för alla fyrtiofem. Båda är rena avgränsande filter och hålls utanför OCH/ELLER-logiken för VIP/Important.
- **Flera förvarningar** i ett svep, t.ex. `7,1,0` för en vecka före, dagen före och själva dagen – var och en är en enda avisering, inget återkommande tjat.
- **Avisera var som helst**, var och en i ett eget hopfällbart avsnitt – kombinera fritt:
  - **Avisering i mobilappen** (Mobile App Notify): push till en eller flera enheter via Companion App, var och en med en ”Klar”-knapp (”Done”) att trycka på – och med personens bild, där händelsen har en (se **Person** under [Lägga till en händelse](../events/)).
  - **Aviseringar** (Notifications): visas i Home Assistants egen aviseringsklocka, och/eller håller en statushjälpare för dashboarden (`input_text`) uppdaterad för ett Markdown- eller entitetskort.
  - **Uppläst meddelande** (Text-to-Speech Announcement): läs upp påminnelsen på en eller flera mediaspelare via valfri TTS-motor – flera påminnelser samma dag läses upp en efter en, aldrig samtidigt.
  - **Egna åtgärder** (Custom Actions): allt annat med den vanliga åtgärdsredigeraren – e-post/SMTP, WhatsApp/Telegram/Signal/ntfy, vad som helst.
- **Anpassningsbar text**: aviseringens titel och meddelande är mallar som du kan redigera, med variabler för händelsens namn, typ, ordningsnummer, dagar kvar med mera – händelsetypen och nedräkningsfrasen (`{{ ev_type }}`, `{{ reminder_message }}`) är redan översatta till det språk som är inställt i Home Assistant.
- **Valfri uppföljning i en att-göra-lista** (To-do Tracking): varje påminnelse blir en uppgift på en att-göra-lista som du väljer, med aviseringens färdiga titel som text – förfallodatum/-tid och beskrivning sätts automatiskt från händelsens eget datum och aviseringens meddelande, så det finns inget mer att fylla i. När den slutförs (från listan, via ”Klar”-knappen i mobilaviseringen eller direkt från [dashboardkortet](../card-settings/#uppgifter)) är påminnelsen avklarad för gott: när den väl är avbockad hoppar också alla kanaler ovan över den händelsen, och den skapas inte på nytt av en senare förvarning eller en ny körning för hand.

Se blueprintens egna fältbeskrivningar (de visas när du skapar en automation från den) för alla detaljer om varje alternativ.
