---
title: "Priminimų brėžinys"
description: "Išankstiniai priminimai nerašant jokio YAML."
---

Paruoštas naudoti automatizavimo [brėžinys](https://github.com/somansch/annuals/blob/main/blueprints/automation/annuals/annual_reminders.yaml) apima dažniausią atvejį „primink man iš anksto“, ir patiems rašyti YAML nereikia:

[![Atidaryti jūsų Home Assistant ir parodyti brėžinio importo langą su iš anksto įrašytu brėžiniu.](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fraw.githubusercontent.com%2Fsomansch%2Fannuals%2Fmain%2Fblueprints%2Fautomation%2Fannuals%2Fannual_reminders.yaml)

- **Pasirinkite** ranka atrinktą įvykių sąrašą (Specific events) arba visus vieno ar kelių pasirinktų tipų (Event types) įvykius (pvz., visiems gimtadieniams ir vestuvių sukaktims) – nereikia vardyti subjektų po vieną ar atnaujinti automatizavimo pridėjus naują įvykį.
- **Filtruokite** pagal VIP ir (arba) svarbius (Important), kiekvieną atskirai nustatydami „turi būti“ arba „NETURI būti“ – o kai aktyvūs abu, pasirinkite, ar jie turi galioti kartu (AND), ar pakanka bet kurio (OR).
- **Kelių dienų įvykiai (Multi-day events)**: vienkartiniam įvykiui su pabaigos data (atostogų kelionei, konferencijai) skaičiuokite iki dienos, kai jis prasideda, dienos, kai baigiasi, arba iki abiejų – kiekvienai naudojant tas pačias „dienų prieš“ ribas. Pabaigos priminimas turi savo užduotį, todėl pažymėjus „susikrauti lagaminus“ kaip atliktą neprarandamas priminimas apie grįžimą namo.
- **Filtruokite šventes (Holiday filters)** pagal **kategoriją (Holiday categories)** (Valstybinė, Mokyklų, Bankų, …) ir pagal tai, kuri **kelių dienų atostogų dalis (Parts of multi-day breaks)** gali priminti – pradžia, pabaiga ar atskiros dienos. Viskas, kam filtras netaikomas, praleidžiama pro jį, todėl *Valstybinė + Mokyklų* su *Atostogų pradžia (Start of the break)* primena apie kiekvieną valstybinę šventę, o apie mokyklų atostogas – tik jų pradžios dieną, o ne visas keturiasdešimt penkias dienas. Abu yra paprasti siaurinantys filtrai ir VIP / Important AND-OR logikoje nedalyvauja.
- **Keli išankstiniai laikai** iš karto, pvz., `7,1,0` – prieš savaitę, išvakarėse ir pačią dieną; kiekvienas yra vienkartinis pranešimas, o ne besikartojantis įkyrus priminimas.
- **Praneškite bet kur**, kiekvienas būdas turi savo suskleidžiamą skiltį – derinkite laisvai:
  - **Mobiliosios programėlės pranešimas (Mobile App Notify)**: tiesioginis pranešimas į vieną ar kelis prietaisus per Companion App, kiekvienas su bakstelimu mygtuku „Done“ – ir su asmens nuotrauka, jei įvykis ją turi (žr. **Asmuo** puslapyje [Įvykio pridėjimas](../events/)).
  - **Pranešimai (Notifications)**: rodomi pačios Home Assistant pranešimų varpelyje ir (arba) atnaujina prietaisų skydelio būsenos pagalbininką (`input_text`) Markdown ar subjektų kortelei.
  - **Skelbimas balsu (Text-to-Speech Announcement)**: ištaria priminimą per vieną ar kelis medijos grotuvus bet kuriuo TTS varikliu – keli tos pačios dienos priminimai skelbiami vienas po kito ir niekada nepersidengia.
  - **Pasirinktiniai veiksmai (Custom Actions)**: visa kita įprastu veiksmų redaktoriumi – el. paštas / SMTP, WhatsApp / Telegram / Signal / ntfy, kas tik reikia.
- **Keičiamas tekstas**: pranešimo pavadinimas ir tekstas yra šablonai, kuriuos galite redaguoti, su įvykio vardo, tipo, pasikartojimo numerio, likusių dienų ir kitais kintamaisiais – įvykio tipas ir atgalinės atskaitos frazė (`{{ ev_type }}`, `{{ reminder_message }}`) jau išversti į Home Assistant nustatytą kalbą.
- **Neprivalomas užduočių sąrašo sekimas (To-do Tracking)**: kiekvienas priminimas tampa užduotimi jūsų pasirinktame užduočių sąraše, kurios tekstas – suformuotas pranešimo pavadinimas; terminas ir aprašymas nustatomi automatiškai iš įvykio datos ir pranešimo teksto, todėl nieko papildomai pildyti nereikia. Ją užbaigus (sąraše, mobiliojo pranešimo mygtuku „Done“ arba tiesiai iš [prietaisų skydelio kortelės](../card-settings/#užduotys)), priminimas baigiamas galutinai: pažymėtas kaip atliktas įvykis praleidžiamas ir visuose aukščiau išvardytuose kanaluose, o vėlesnis išankstinis laikas ar rankinis paleidimas jo iš naujo nesukuria.

Visas kiekvienos parinkties detales rasite paties brėžinio laukų aprašymuose (matomi kuriant iš jo automatizavimą).
