---
title: "CSV failo importavimas"
description: "Failo stulpeliai, pakartotinis importas ir importas pagal tvarkaraštį."
---

Skiltyje **Nustatymai → Prietaisai ir paslaugos → Annuals** raskite **„Annuals nustatymai“ hub įrašą**, spustelėkite **Konfigūruoti** ir pasirinkite **„Importuoti įvykius“ → „CSV“**. Importas praverčia, kai norite įkelti visą kontaktų sąrašą iš karto, o ne pridėti įvykius po vieną.

Faile turi būti antraštės eilutė su šiais stulpeliais:

| Stulpelis | Privalomas | Aprašymas |
|---|---|---|
| `name` | Taip | Kieno tai įvykis. |
| `type` | Taip | Vienas iš vidinių angliškų raktų, didžiosios ir mažosios raidės nesvarbios: `birthday`, `anniversary`, `name_day`, `wedding_anniversary`, `memorial`, `pet_birthday`, `work_anniversary`, `custom`, `one_time`. Visada angliškai, nepriklausomai nuo jūsų kalbos nustatymo – išversti užrašai čia nepriimami. |
| `day`, `month` | Taip | Pasikartojanti data. |
| `year` | Ne, išskyrus `one_time`, kur privalomas | Palikite tuščią, jei nežinoma – `one_time` eilutėms tai neleidžiama, žr. [Įvykio pridėjimas](../events/). |
| `icon` | Ne | MDI piktogramos pavadinimas (pvz., `mdi:cake-variant`), pakeičiantis numatytąją tipo piktogramą. |
| `vip` | Ne | Priima `1`/`true`/`yes`/`y`/`x` (didžiosios ir mažosios raidės nesvarbios), kad įvykis būtų pažymėtas kaip VIP. Kitu atveju palikite tuščią arba praleiskite stulpelį. |
| `deceased` | Ne | Tos pačios reikšmės kaip `vip`, tipams `birthday`, `name_day`, `pet_birthday` ir `wedding_anniversary`: mirusio žmogaus diena – žr. [Mirusių žmonių dienos](../special-days/#mirusių-žmonių-dienos). Visiems kitiems tipams nepaisoma. |
| `last_name` | Ne | Laikoma atskirai nuo `name` – žr. [Įvykio pridėjimas](../events/). |
| `end_date` | Ne | Tik `one_time` eilutėms – ISO data `YYYY-MM-DD`, vėlesnė už pačios eilutės datą, kuri padaro jį kelių dienų įvykiu (žr. [Įvykiai, trunkantys kelias dienas](../one-time/#įvykiai-trunkantys-kelias-dienas)). |
| `nth`, `weekday` | Ne | Tik `custom` eilutėms ir tik abu kartu – kartojimosi taisyklė, aprašyta skyriuje [Datos pagal taisyklę, o ne dieną](../events/#datos-pagal-taisyklę-o-ne-dieną). `nth` yra nuo `1` iki `4` arba `-1` – paskutinis mėnesyje; `weekday` yra nuo `0` (pirmadienis) iki `6` (sekmadienis). Eilutės `month` yra mėnuo, kuriam taisyklė taikoma, o `day` tada neskaitoma. |
| `person` | Ne | Tik septyniems metiniams tipams – `person.*` subjekto ID, kurio nuotrauka žymi įvykį, žr. [Įvykio pridėjimas](../events/). |
| `interval`, `interval_unit` | Ne | Tik `custom` eilutėms, tik abu kartu ir tik su `year` – kartojimo intervalas, aprašytas skyriuje [Datos, kurios kartojasi kas kelis mėnesius ar metus](../events/#datos-kurios-kartojasi-kas-kelis-mėnesius-ar-metus). `interval` yra sveikasis skaičius, `interval_unit` – `months` arba `years`. |
| `time`, `end_time` | Ne | Tik `one_time` eilutėms – `HH:MM`, žr. [Paros laikas](../one-time/#paros-laikas). `end_time` reikia `time`, ir vienos dienos eilutėje jis turi būti vėlesnis. |
| `keep_after`, `keep_days` | Ne | Tik `one_time` eilutėms – `keep_after`, su tomis pačiomis reikšmėmis kaip `vip`, palieka įvykį jam pasibaigus, `keep_days` yra dienų skaičius, kiek jis tada lieka (tuščia: kol jį ištrinsite), žr. [Įvykio palikimas po datos](../one-time/#įvykio-palikimas-po-datos). |

Palikite visus stulpelius, net kai reikšmė tuščia – eilutėje trūkstant kablelio pabaigoje, tolesnės reikšmės pasislenka kairėn. Eilutė, kurioje yra vienu langeliu per daug, perskaitoma be jo. Langelius galima skirti kableliais, kabliataškiais arba tabuliatoriais – tuo, kuo skiriama antraštės eilutė, – todėl skaičiuoklės, rašančios kabliataškius, įrašytas failas importuojamas toks, koks yra.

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

Vėliau importavus tą patį CSV iš naujo – pvz., centralizuotai tvarkomą failą, sinchronizuojamą pagal tvarkaraštį – dublikatai nesukuriami. Kiekviena eilutė lyginama su esamais įrašais pagal tipą + dieną / mėnesį + vardą (ne pagal metus ar pavardę, todėl pataisius klaidingus gimimo metus ar įrašius anksčiau trūkusią pavardę vis tiek atpažįstamas tas pats žmogus); sutapus, to įvykio duomenys atnaujinami vietoje, o ne pridedamas antras. Vienintelė išimtis – eilutė, kurios pavardė skiriasi nuo atitinkančio įrašo jau turimos pavardės: Anna Miller ir Anna Smith, abi gimusios gegužės 3 d., yra du žmonės ir lieka dviem įvykiais. Tai galioja tik iš CSV importuotiems įvykiams – ranka pridėti įvykiai vėlesnio importo niekada neliečiami ir su juo nelyginami.

Suplanuotiems ar automatizuotiems importams (užuot kaskart spaudžius sąsajoje) iškvieskite veiksmą **`annuals.import_csv`** iš automatizavimo, scenarijaus arba per Nustatymai → Įrankiai → Veiksmai. Tie patys stulpeliai ir ta pati apsauga nuo dublikatų kaip importuojant ranka. CSV pateikite kaip tekstą arba kaip kelią Home Assistant kompiuteryje:

**Importuoti iš failo kelio**

```yaml
action: annuals.import_csv
data:
  file_path: /config/annuals/contacts.csv
```

**Importuoti iš įterpto turinio**

```yaml
action: annuals.import_csv
data:
  content: |
    name,type,day,month,year,icon,vip,last_name
    Anna,birthday,12,4,1988,,,Miller
```

`file_path` turi būti kataloge, nurodytame `homeassistant: allowlist_external_dirs` faile `configuration.yaml`. Derinkite tai su **laiko trigeriu**, kad centralizuotai tvarkomas CSV būtų sinchronizuojamas pagal tvarkaraštį, be jokio pakartotinio įkėlimo ranka.
