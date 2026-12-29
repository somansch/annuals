---
title: "Een CSV-bestand importeren"
description: "De kolommen van het bestand, het opnieuw importeren, en importeren volgens een schema."
---

Zoek het **hub-item "Annuals-instellingen"** onder **Instellingen → Apparaten en diensten → Annuals**, klik op **Configureer** en kies **"Evenementen importeren" → "CSV"**. Importeren is handig om een hele contactlijst in één keer binnen te halen in plaats van evenementen één voor één toe te voegen.

Het bestand heeft een koprij nodig met deze kolommen:

| Kolom | Verplicht | Beschrijving |
|---|---|---|
| `name` | Ja | Van wie dit evenement is. |
| `type` | Ja | Een van de interne Engelse sleutels, niet hoofdlettergevoelig: `birthday`, `anniversary`, `name_day`, `wedding_anniversary`, `memorial`, `pet_birthday`, `work_anniversary`, `custom`, `one_time`. Altijd Engels, ongeacht je taalinstelling - vertaalde labels worden hier niet geaccepteerd. |
| `day`, `month` | Ja | De terugkerende datum. |
| `year` | Nee, behalve verplicht bij `one_time` | Laat leeg als het onbekend is - niet toegestaan bij rijen met `one_time`, zie [Een evenement toevoegen](../events/). |
| `icon` | Nee | De naam van een MDI-icoon (bijv. `mdi:cake-variant`) om het standaardicoon van het type te overschrijven. |
| `vip` | Nee | Accepteert `1`/`true`/`yes`/`y`/`x` (niet hoofdlettergevoelig) om het evenement als VIP te markeren. Laat anders leeg of laat de kolom weg. |
| `deceased` | Nee | Dezelfde waarden als `vip`, bij `birthday`, `name_day`, `pet_birthday` en `wedding_anniversary`: een dag van iemand die is overleden - zie [Dagen van mensen die zijn overleden](../special-days/#dagen-van-mensen-die-zijn-overleden). Zonder effect bij elk ander type. |
| `last_name` | Nee | Wordt apart gehouden van `name` - zie [Een evenement toevoegen](../events/). |
| `end_date` | Nee | Alleen bij rijen met `one_time` - een ISO-datum `YYYY-MM-DD` na de eigen datum van de rij, wat er een meerdaags evenement van maakt (zie [Evenementen van meerdere dagen](../one-time/#evenementen-van-meerdere-dagen)). |
| `nth`, `weekday` | Nee | Alleen bij rijen met `custom`, en alleen beide samen - de herhalingsregel die onder [Datums die een regel zijn, geen dag](../events/#datums-die-een-regel-zijn-geen-dag) staat beschreven. `nth` is `1` tot `4`, of `-1` voor de laatste van de maand; `weekday` is `0` voor maandag tot `6` voor zondag. De eigen `month` van de rij is de maand waarvoor de regel geldt, en haar `day` wordt dan niet gelezen. |
| `person` | Nee | Alleen bij de zeven jaarlijkse types - de entiteits-ID van een `person.*` wiens foto voor het evenement staat, zie [Een evenement toevoegen](../events/). |
| `interval`, `interval_unit` | Nee | Alleen bij rijen met `custom`, alleen beide samen en alleen met een `year` - het herhaalinterval dat onder [Datums die zich om de paar maanden of jaren herhalen](../events/#datums-die-zich-om-de-paar-maanden-of-jaren-herhalen) staat beschreven. `interval` is een geheel getal, `interval_unit` is `months` of `years`. |
| `time`, `end_time` | Nee | Alleen bij rijen met `one_time` - `HH:MM`, zie [Een tijdstip](../one-time/#een-tijdstip). `end_time` heeft een `time` nodig, en moet bij een eendaagse rij daarna liggen. |
| `keep_after`, `keep_days` | Nee | Alleen bij rijen met `one_time` - `keep_after`, met dezelfde waarden als `vip`, bewaart het evenement nadat het voorbij is, `keep_days` is het aantal dagen dat het dan blijft (leeg: tot je het verwijdert), zie [Een evenement na zijn datum bewaren](../one-time/#een-evenement-na-zijn-datum-bewaren). |

Behoud elke kolom, ook als een waarde leeg is - een rij waarin een komma aan het einde ontbreekt, schuift de volgende waarden naar links. Een rij met een cel te veel wordt zonder die cel gelezen. De cellen mogen met komma's, puntkomma's of tabs worden gescheiden - wat de koprij gebruikt - dus een bestand uit een spreadsheet die puntkomma's schrijft, wordt geïmporteerd zoals het is.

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

Dezelfde CSV later opnieuw importeren - bijv. een centraal beheerd bestand dat volgens een schema wordt gesynchroniseerd - maakt geen dubbele evenementen aan. Elke rij wordt met bestaande items vergeleken op type + dag/maand + naam (niet op jaar of last_name, dus als je een verkeerd geboortejaar corrigeert of een eerder ontbrekende achternaam invult, gaat het nog steeds om dezelfde persoon); bij een overeenkomst worden de gegevens van dat evenement ter plekke bijgewerkt in plaats van een tweede toe te voegen. De enige uitzondering is een rij waarvan de achternaam afwijkt van die van het overeenkomende item: Anna Miller en Anna Smith, allebei op 3 mei geboren, zijn twee mensen en blijven twee evenementen. Dit geldt alleen voor evenementen die via CSV zijn geïmporteerd - met de hand toegevoegde evenementen worden nooit aangeraakt of vergeleken door een latere import.

Voor geplande of geautomatiseerde imports (in plaats van elke keer door de interface te klikken) roep je de actie **`annuals.import_csv`** aan vanuit een automatisering, een script of Instellingen → Hulpmiddelen → Acties. Dezelfde kolommen en dezelfde herkenning van duplicaten als bij de import met de hand. Geef de CSV mee als tekst of als pad op de HA-host:

**Importeren vanaf een bestandspad**

```yaml
action: annuals.import_csv
data:
  file_path: /config/annuals/contacts.csv
```

**Importeren vanuit meegegeven tekst**

```yaml
action: annuals.import_csv
data:
  content: |
    name,type,day,month,year,icon,vip,last_name
    Anna,birthday,12,4,1988,,,Miller
```

`file_path` moet in een map liggen die onder `homeassistant: allowlist_external_dirs` in `configuration.yaml` staat. Combineer dit met een **tijdtrigger** om een centraal beheerde CSV volgens een schema synchroon te houden, zonder hem steeds met de hand te uploaden.
