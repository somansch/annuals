---
title: "Įvykių eksportavimas"
description: "Jūsų įvykių CSV failas – iš nustatymų arba veiksmu."
---

Skiltyje **Nustatymai → Prietaisai ir paslaugos → Annuals** raskite **„Annuals nustatymai“ hub įrašą**, spustelėkite **Konfigūruoti** ir pasirinkite **„Eksportuoti įvykius į CSV“** – failas sukuriamas iš karto, pateikiama **atsisiuntimo nuoroda** (tikras failas su lygiai tais pačiais stulpeliais kaip CSV importo – žr. [CSV failo importavimas](../import-csv/), – todėl ką tik eksportuotą failą galima importuoti atgal nepakeistą), o atsargai jis parodomas ir vietoje kaip nukopijuojamas kodo blokas. Atsisiųstas failas prasideda UTF-8 baitų eilės žyme, todėl skaičiuoklė jį atidaro su nesugadintomis diakritinėmis raidėmis; importas jį perskaito bet kuriuo atveju. Įtraukiami tik ranka pridėti ir per CSV / ICS / vCard importuoti įvykiai; importuotos šventės neįtraukiamos – importuokite jas iš naujo per [Valstybinės šventės](../holidays/).

**Atsisiuntimo nuorodą spustelėkite laikydami Ctrl/Cmd (arba dešiniuoju mygtuku → „Įrašyti nuorodą kaip“), o ne paprastai** – Home Assistant sąsaja perima paprastą bet kurios nuorodos spustelėjimą tokiame dialogo lange savo vidinei naršymo funkcijai, todėl atsisiuntimas niekada neprasideda. Pačiame dialogo lange tai taip pat primenama.

Suplanuotiems ar automatizuotiems eksportams (pvz., kasnaktinei atsarginei kopijai) naudokite veiksmą **`annuals.export_csv`**. Jis visada grąžina CSV kaip atsakymo duomenis ir, jei norite, kartu įrašo jį į failą Home Assistant kompiuteryje:

**Eksportuoti ir perskaityti atsakymą**

```yaml
action: annuals.export_csv
response_variable: export
```

**Eksportuoti tiesiai į failą**

```yaml
action: annuals.export_csv
data:
  file_path: /config/annuals/backup.csv
```

`file_path` turi būti kataloge, nurodytame `homeassistant: allowlist_external_dirs` faile `configuration.yaml`, kaip ir CSV importo atveju.
