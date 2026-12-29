---
title: "Subjektai"
description: "Kiekvieno įvykio jutiklis, kalendoriai ir visi jų atributai."
---

Kiekvienas jūsų pridėtas įvykis yra atskiras konfigūracijos įrašas, pavadintas `<Type>: <Name>` (pvz., „Birthday: Anna“), todėl integracijos puslapyje įrašai grupuojami ir randami pagal tipą. Vienintelis **„Annuals nustatymai“ hub įrašas**, sukuriamas per pirmąją sąranką, valdo bendrus kalendorius pagal tipus (ir visus būsimus bendrus visų įvykių subjektus). Savo įvykio laukų jis neturi, tik įrankius, aprašytus puslapyje [Annuals nustatymai](../settings/); netrinkite jo ranka, nebent šalinate visą integraciją.

| Subjektas | Aprašymas |
|---|---|
| `sensor.annuals_<type>_<name>` | Po vieną kiekvienam įvykiui. Būsena yra dienų skaičius iki kito pasikartojimo (neigiamas vienkartiniam įvykiui, [paliktam po datos](../one-time/#įvykio-palikimas-po-datos)); rodomas pavadinimas – išverstas įvykio pavadinimas su tipu priekyje (pvz., „Birthday Anna“). `<type>` subjekto ID neleidžia susidurti dviem įvykiams tuo pačiu vardu (pvz., gimtadieniui ir vestuvių sukakčiai) ir taikomas kiekvienam tipui, įskaitant „Custom“. |
| `calendar.annuals_<type>` | Po vieną kiekvienam įvykių *tipui* (iš viso vienuolika, kartu su Švente ir Birža), pavadintas daugiskaita (pvz., „Gimtadieniai“), apima visus to tipo įvykius iš visų jūsų įrašų – atidarykite jį integruotame kalendoriaus skydelyje. |

Kiekvieno įvykio jutiklio atributai:

| Atributas | Aprašymas |
|---|---|
| `state` | Dienos iki kito pasikartojimo. |
| `type` | Vienas iš `birthday`, `anniversary`, `name_day`, `wedding_anniversary`, `memorial`, `pet_birthday`, `work_anniversary`, `custom`, `one_time`, `holiday`, `market` (žr. [Biržų dienos](../stock-exchange/)). |
| `type_label` | Aukščiau nurodytas tipas, išverstas į Home Assistant nustatytą serverio kalbą (pvz., „Birthday“ / „Geburtstag“) – patogu sudarant sakinius, nereikia patiems įrašinėti kiekvieno tipo užrašo. |
| `name` | Vien vardas, koks įvestas (pvz., „Anna“), be tipo, kuris įrašytas rodomo subjekto pavadinimo priekyje – patogu sudarant sakinius prietaisų skydelyje. |
| `last_name` | Laukas **Pavardė**, koks įvestas, arba tuščia eilutė, jei nenurodyta. `holiday` įvykiams visada tuščia eilutė. |
| `full_name` | `name` + `last_name` (pvz., „Anna Miller“) arba tik `name`, jei pavardė nenurodyta. `holiday` įvykiams visada lygus `name`. |
| `next_date` | Kito pasikartojimo data (ISO formatu) – `one_time` įvykiams jų nekintanti, nesikartojanti data, patogi atgalinei atskaitai sudaryti. |
| `previous_date` | Tik `holiday` ir `market` įvykiams – paskutinio pasikartojimo iki šiandien data (ISO formatu), `null` iki pirmojo. Nuo jos skaičiuojamas kortelės langas **Dienų atgal**, nes judanti šventė prieš metus nebuvo šių metų dieną. |
| `occurrence_number` | Kelintas pasikartojimas bus kitą datą (pvz., `30` – 30-asis gimtadienis) – `null`, kai metai neįvesti. `holiday` ir `one_time` įvykiams visada `null`, nes nė vieni nesikartoja taip, kad jiems tiktų pasikartojimo numeris. |
| `reminder_message` | Paruošta, išversta atgalinės atskaitos frazė pagal `state`, pvz., „po 7 dienų“, „Rytoj“ arba „Šiandien“ – ta pačia kalba kaip `type_label`. |
| `day`, `month`, `year` | Įvykio data, kokia įvesta (`year` yra `null`, kai nežinoma – `one_time` įvykiams visada nurodyta, žr. [Įvykio pridėjimas](../events/)). `holiday` įvykiams netaikoma – žr. `next_date`, nes valstybinės šventės data kasmet keičiasi. `custom` įvykyje su kartojimosi taisykle `day` yra data, į kurią jis grįžtų, o ne ta, kurią jis vyksta – kur jis iš tikrųjų tenka, nurodo `next_date`. |
| `weekday`, `nth` | Tik `custom` įvykiams su kartojimosi taisykle (žr. [Datos pagal taisyklę, o ne dieną](../events/#datos-pagal-taisyklę-o-ne-dieną)) – `weekday` yra nuo `0` (pirmadienis) iki `6` (sekmadienis), `nth` – nuo `1` iki `4` arba `-1` – paskutinis mėnesyje. Įvykiai be taisyklės neturi nė vieno, todėl vien jų buvimas reiškia „ši data yra taisyklė“. |
| `interval`, `interval_unit` | Tik `custom` įvykiams su kartojimo intervalu (žr. [Datos, kurios kartojasi kas kelis mėnesius ar metus](../events/#datos-kurios-kartojasi-kas-kelis-mėnesius-ar-metus)) – skaičius ir `months` arba `years`. Tada `occurrence_number` skaičiuoja žingsnius nuo išsaugotos datos. |
| `person`, `entity_picture` | Tik įvykiams, kuriems nurodytas **Asmuo** – `person.*` subjekto ID ir to asmens nuotrauka kaip paties jutiklio nuotrauka. |
| `time`, `end_time` | Tik `one_time` įvykiams, kuriems nurodytas laikas – `HH:MM`, žr. [Paros laikas](../one-time/#paros-laikas). |
| `todo` | `true`, jei su šiuo įvykiu šiuo metu susieta dar neatlikta užduotis iš vieno iš užduočių sąrašų, pasirinktų skiltyje [Metiniai nustatymai](../settings/#metiniai-nustatymai-automatiniai-jubiliejai), `false` kitu atveju (ir visada `false`, kol nepasirinktas joks sąrašas). |
| `vip` | `true`, jei šiam įvykiui nustatyta žyma **VIP**, `false` kitu atveju. |
| `deceased` | `true` gimtadieniui, vardadieniui, gyvūno gimtadieniui ar vestuvių sukakčiai, pažymėtiems **Miręs (-usi)**, `false` visiems kitiems – žr. [Mirusių žmonių dienos](../special-days/#mirusių-žmonių-dienos). Tada jo `reminder_message` skamba *Būtų šiandien*. |
| `important` | `true`, jei artėjančio pasikartojimo numeris sutampa su vienu iš to tipo jubiliejų skiltyje [Metiniai nustatymai](../settings/#metiniai-nustatymai-automatiniai-jubiliejai), `false` kitu atveju (visada `false`, kai metai neįvesti, nes nėra pasikartojimo numerio, kurį būtų galima tikrinti – dėl tos pačios priežasties visada `false` ir `one_time` įvykiams). |
| `category`, `country`, `subdivision`, `holiday_key` | Tik `holiday` ir `market` įvykiams – importuotos šventės kategorija (žr. [Valstybinės šventės](../holidays/)), šalies kodas (`market` įvykiui – rinkos kodas, pavyzdžiui, `XNYS`), regiono kodas (tuščias, jei nepasirinktas) ir pastovus tapatybės raktas (pvz., „New Year's Day“), pagal kurį randamas jos tikrosios arba švenčiamos datos atitikmuo. Visiems kitiems tipams `null` arba nėra. |
| `observed` | Tik `holiday` įvykiams – `true`, jei šis subjektas seka praktiškai švenčiamą (dėl savaitgalio perkeltą) šventės datą, o ne tikrąją, žr. [Valstybinės šventės](../holidays/). Visiems kitiems tipams `false` arba nėra. |
| `end_date`, `days_until_end`, `duration_days`, `in_progress`, `reminder_message_end` | Tik kelių dienų vienkartiniams įvykiams (žr. [Įvykiai, trunkantys kelias dienas](../one-time/#įvykiai-trunkantys-kelias-dienas)) – paskutinė diena kaip ISO data, atgalinė atskaita iki jos, kiek dienų įvykis apima, ar jis vyksta dabar, ir išversta atgalinės atskaitos frazė pabaigai. Vienos dienos įvykiai ir visi kiti tipai jų neturi. |
| `days_since` | Tik vienkartiniams įvykiams, [paliktiems po datos](../one-time/#įvykio-palikimas-po-datos), ir tik jiems pasibaigus – dienos nuo paskutinės įvykio dienos. Visur kitur jo nėra. |
| `break_part` | Tik `holiday` įvykiams – kuri kelių dienų atostogų dalis yra šis subjektas: `start`, `end` arba `day` (žr. [Mokyklų atostogos](../holidays/#mokyklų-atostogos-ir-kitos-kelių-dienų-atostogos)). Vienos dienos šventėms ir visiems kitiems tipams `null`, todėl pagal jį filtruojantis filtras jų neliečia. |

Kiekvieno tipo kalendoriaus atributai (standartiniai Home Assistant kalendoriaus subjekto atributai, atspindintys tą to tipo įvykį, kuris vyksta dabar arba bus kitas):

| Atributas | Aprašymas |
|---|---|
| `state` | `on`, kai šiandien patenka į vieną iš šio tipo įvykių (visą dieną arba, jei tai vienkartinis įvykis su [laiku](../one-time/#paros-laikas), jo paties valandomis), `off` kitu atveju. |
| `message` | Kalendoriuje rodoma įvykio santrauka, pvz., „Anna - Birthday (26)“ (pasirinktiniams ir vienkartiniams įvykiams tik vardas, nes kartoti tipą ar visada `null` pasikartojimo numerį būtų nereikalinga). |
| `all_day` | `true`, išskyrus vienkartinį įvykį su paros laiku. |
| `start_time`, `end_time` | Įvykio data formatu `YYYY-MM-DD HH:MM:SS` (pradžia vidurnaktį, pabaiga kitą vidurnaktį – arba paties įvykio laikai, jei tai vienkartinis įvykis su paros laiku). |
| `location`, `description` | Visada tušti – šiuo metu nepildomi. |
