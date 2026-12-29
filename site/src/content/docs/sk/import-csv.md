---
title: "Import súboru CSV"
description: "Stĺpce súboru, jeho opätovný import a import podľa plánu."
---

Nájdite **centrálnu položku „Nastavenia Annuals“** v časti **Nastavenia → Zariadenia a služby → Annuals**, kliknite na **Konfigurovať** a vyberte **„Importovať udalosti“ → „CSV“**. Import je užitočný na prenesenie celého zoznamu kontaktov naraz namiesto pridávania udalostí po jednej.

Súbor potrebuje riadok hlavičky s týmito stĺpcami:

| Stĺpec | Povinný | Popis |
|---|---|---|
| `name` | Áno | Koho sa udalosť týka. |
| `type` | Áno | Jeden z interných anglických kľúčov, na veľkosti písmen nezáleží: `birthday`, `anniversary`, `name_day`, `wedding_anniversary`, `memorial`, `pet_birthday`, `work_anniversary`, `custom`, `one_time`. Vždy po anglicky, bez ohľadu na vaše nastavenie jazyka - preložené označenia sa tu neprijímajú. |
| `day`, `month` | Áno | Opakujúci sa dátum. |
| `year` | Nie, povinný iba pri `one_time` | Ak je neznámy, nechajte prázdne - pri riadkoch `one_time` to nie je dovolené, pozri [Pridanie udalosti](../events/). |
| `icon` | Nie | Názov ikony MDI (napr. `mdi:cake-variant`), ktorá nahradí predvolenú ikonu typu. |
| `vip` | Nie | Prijíma `1`/`true`/`yes`/`y`/`x` (na veľkosti písmen nezáleží) a označí udalosť ako VIP. Inak nechajte prázdne alebo stĺpec vynechajte. |
| `deceased` | Nie | Rovnaké hodnoty ako `vip`, pri `birthday`, `name_day`, `pet_birthday` a `wedding_anniversary`: deň niekoho, kto zomrel - pozri [Dni ľudí, ktorí zomreli](../special-days/#dni-ľudí-ktorí-zomreli). Pri každom inom type sa ignoruje. |
| `last_name` | Nie | Vedie sa oddelene od `name` - pozri [Pridanie udalosti](../events/). |
| `end_date` | Nie | Iba riadky `one_time` - dátum ISO `YYYY-MM-DD` po vlastnom dátume riadku, ktorý z neho urobí viacdňovú udalosť (pozri [Udalosti na viac dní](../one-time/#udalosti-na-viac-dní)). |
| `nth`, `weekday` | Nie | Iba riadky `custom` a iba obe spolu - pravidlo opakovania opísané v časti [Dátumy, ktoré sú pravidlom, nie dňom](../events/#dátumy-ktoré-sú-pravidlom-nie-dňom). `nth` je `1` až `4` alebo `-1` pre posledný v mesiaci; `weekday` je `0` pre pondelok až `6` pre nedeľu. Vlastný `month` riadku je mesiac, na ktorý sa pravidlo vzťahuje, a jeho `day` sa potom nečíta. |
| `person` | Nie | Iba sedem ročných typov - ID entity `person.*`, ktorej fotka zastupuje udalosť, pozri [Pridanie udalosti](../events/). |
| `interval`, `interval_unit` | Nie | Iba riadky `custom`, iba obe spolu a iba s `year` - interval opakovania opísaný v časti [Dátumy, ktoré sa opakujú každých niekoľko mesiacov alebo rokov](../events/#dátumy-ktoré-sa-opakujú-každých-niekoľko-mesiacov-alebo-rokov). `interval` je celé číslo, `interval_unit` je `months` alebo `years`. |
| `time`, `end_time` | Nie | Iba riadky `one_time` - `HH:MM`, pozri [Čas dňa](../one-time/#čas-dňa). `end_time` potrebuje `time` a v jednodňovom riadku musí byť po ňom. |
| `keep_after`, `keep_days` | Nie | Iba riadky `one_time` - `keep_after` s rovnakými hodnotami ako `vip` ponechá udalosť po jej skončení, `keep_days` je počet dní, ktoré potom zostane (prázdne: kým ju neodstránite), pozri [Ponechanie udalosti po dátume](../one-time/#ponechanie-udalosti-po-dátume). |

Ponechajte každý stĺpec, aj keď je hodnota prázdna - riadok s chýbajúcou čiarkou na konci posunie nasledujúce hodnoty doľava. Riadok s jednou bunkou navyše sa načíta bez nej. Bunky môžu byť oddelené čiarkami, bodkočiarkami alebo tabulátormi - podľa toho, čo používa riadok hlavičky - takže súbor uložený tabuľkovým procesorom, ktorý píše bodkočiarky, sa importuje tak, ako je.

```csv
name,type,day,month,year,icon,vip,last_name,end_date,nth,weekday,person,interval,interval_unit,time,end_time,deceased,keep_after,keep_days
Anna,birthday,12,4,1988,,,Miller,,,,person.anna,,,,,,,
Max,pet_birthday,3,9,2020,mdi:dog,,,,,,,,,,,,,
Acme Corp,work_anniversary,1,7,2015,,,,,,,,,,,,,,
Test Custom,custom,1,1,,mdi:test-tube,1,,,,,,,,,,,,
Family Vacation,one_time,15,7,2026,mdi:airplane,,,2026-07-29,,,,,,,,,,
Mothers Day,custom,1,5,,mdi:flower,,,,2,6,,,,,,,,
Dentist,custom,10,3,2026,mdi:tooth,,,,,,,6,months,,,,,
Concert,one_time,20,9,2026,mdi:music,,,,,,,,,20:00,22:30,,,
Moved In,one_time,1,3,2026,mdi:home,,,,,,,,,,,,1,
```

Neskorší opätovný import toho istého CSV - napr. centrálne spravovaného súboru synchronizovaného podľa plánu - nevytvára duplicitné udalosti. Každý riadok sa porovná s existujúcimi položkami podľa typu + dňa/mesiaca + mena (nie podľa roka ani priezviska, takže oprava nesprávneho roka narodenia alebo doplnenie predtým chýbajúceho priezviska stále zodpovedá tej istej osobe); pri zhode sa údaje udalosti aktualizujú na mieste namiesto pridania druhej. Jedinou výnimkou je riadok, ktorého priezvisko sa líši od toho, ktoré zodpovedajúca položka už má: Anna Miller a Anna Smith, obe narodené 3. mája, sú dvaja ľudia a zostávajú dvoma udalosťami. Platí to iba pre udalosti importované z CSV - ručne pridaných udalostí sa neskorší import nikdy nedotkne ani ich nepriradí.

Na plánované alebo automatické importy (namiesto preklikávania rozhrania zakaždým) zavolajte akciu **`annuals.import_csv`** z automatizácie, skriptu alebo cez Nastavenia → Nástroje → Akcie. Rovnaké stĺpce a rovnaké rozpoznávanie duplikátov ako pri ručnom importe. CSV zadajte buď priamo ako text, alebo ako cestu na hostiteľovi HA:

**Import zo súboru podľa cesty**

```yaml
action: annuals.import_csv
data:
  file_path: /config/annuals/contacts.csv
```

**Import z priamo vloženého obsahu**

```yaml
action: annuals.import_csv
data:
  content: |
    name,type,day,month,year,icon,vip,last_name
    Anna,birthday,12,4,1988,,,Miller
```

`file_path` musí ležať v priečinku uvedenom pod `homeassistant: allowlist_external_dirs` v `configuration.yaml`. Skombinujte to s **časovým spúšťačom** a centrálne spravované CSV zostane podľa plánu synchronizované bez ručného nahrávania.
