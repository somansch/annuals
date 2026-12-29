---
title: "Import souboru CSV"
description: "Sloupce souboru, jeho opakovaný import a import podle plánu."
---

Najděte **položku hubu „Nastavení Annuals“** v **Nastavení → Zařízení a služby → Annuals**, klikněte na **Nastavit** a vyberte **„Import událostí“ → „CSV“**. Import se hodí k přenesení celého seznamu kontaktů najednou místo přidávání událostí jedné po druhé.

Soubor potřebuje řádek záhlaví s těmito sloupci:

| Sloupec | Povinný | Popis |
|---|---|---|
| `name` | Ano | Čí událost to je. |
| `type` | Ano | Jeden z interních anglických klíčů, bez rozlišení velikosti písmen: `birthday`, `anniversary`, `name_day`, `wedding_anniversary`, `memorial`, `pet_birthday`, `work_anniversary`, `custom`, `one_time`. Vždy anglicky, bez ohledu na nastavení jazyka – přeložená označení se zde nepřijímají. |
| `day`, `month` | Ano | Opakující se datum. |
| `year` | Ne, kromě `one_time`, kde je povinný | Není-li znám, nechte ho prázdný – u řádků `one_time` to není dovoleno, viz [Přidání události](../events/). |
| `icon` | Ne | Název ikony MDI (např. `mdi:cake-variant`), která nahradí výchozí ikonu typu. |
| `vip` | Ne | Hodnota `1`/`true`/`yes`/`y`/`x` (bez rozlišení velikosti písmen) označí událost jako VIP. Jinak nechte prázdné nebo sloupec vynechte. |
| `deceased` | Ne | Stejné hodnoty jako `vip`, u `birthday`, `name_day`, `pet_birthday` a `wedding_anniversary`: den někoho, kdo zemřel – viz [Dny lidí, kteří zemřeli](../special-days/#dny-lidí-kteří-zemřeli). U každého jiného typu se ignoruje. |
| `last_name` | Ne | Vede se odděleně od `name` – viz [Přidání události](../events/). |
| `end_date` | Ne | Jen řádky `one_time` – datum ISO `YYYY-MM-DD` po vlastním datu řádku, které z něj udělá vícedenní událost (viz [Události, které trvají několik dní](../one-time/#události-které-trvají-několik-dní)). |
| `nth`, `weekday` | Ne | Jen řádky `custom` a jen oba sloupce společně – opakovací pravidlo popsané v části [Data, která jsou pravidlem, ne dnem](../events/#data-která-jsou-pravidlem-ne-dnem). `nth` je `1` až `4`, nebo `-1` pro poslední v měsíci; `weekday` je `0` pro pondělí až `6` pro neděli. Vlastní `month` řádku je měsíc, pro který pravidlo platí, a jeho `day` se pak nečte. |
| `person` | Ne | Jen sedm ročních typů – ID entity `person.*`, jejíž fotka událost zastupuje, viz [Přidání události](../events/). |
| `interval`, `interval_unit` | Ne | Jen řádky `custom`, jen oba sloupce společně a jen s `year` – interval opakování popsaný v části [Data, která se opakují po několika měsících nebo letech](../events/#data-která-se-opakují-po-několika-měsících-nebo-letech). `interval` je celé číslo, `interval_unit` je `months` nebo `years`. |
| `time`, `end_time` | Ne | Jen řádky `one_time` – `HH:MM`, viz [Čas v rámci dne](../one-time/#čas-v-rámci-dne). `end_time` potřebuje `time` a u jednodenního řádku musí být po něm. |
| `keep_after`, `keep_days` | Ne | Jen řádky `one_time` – `keep_after`, se stejnými hodnotami jako `vip`, ponechá událost po jejím skončení, `keep_days` je počet dní, po které pak zůstane (prázdné: dokud ji nesmažete), viz [Ponechání události po jejím datu](../one-time/#ponechání-události-po-jejím-datu). |

Zachovejte každý sloupec, i když je hodnota prázdná – řádek, kterému chybí čárka na konci, posune následující hodnoty doleva. Řádek s přebytečnou buňkou se načte bez ní. Buňky mohou být odděleny čárkami, středníky nebo tabulátory – podle toho, co používá řádek záhlaví – takže soubor uložený tabulkovým procesorem, který píše středníky, se importuje tak, jak je.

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

Pozdější opakovaný import téhož CSV – např. centrálně spravovaného souboru synchronizovaného podle plánu – nevytváří duplicitní události. Každý řádek se páruje se stávajícími položkami podle typu + dne/měsíce + jména (ne podle roku ani last_name, takže oprava chybného roku narození nebo doplnění dosud chybějícího příjmení stále odpovídá téže osobě); shoda aktualizuje data dané události na místě, místo aby přidala druhou. Jedinou výjimkou je řádek, jehož příjmení se liší od toho, které odpovídající položka už má: Anna Miller a Anna Smith, obě narozené 3. května, jsou dva lidé a zůstanou dvěma událostmi. Platí to jen pro události importované z CSV – událostí přidaných ručně se pozdější import nikdy nedotkne ani je nepáruje.

Pro plánované nebo automatizované importy (místo klikání v rozhraní pokaždé) zavolejte akci **`annuals.import_csv`** z automatizace, skriptu nebo z Nastavení → Nástroje → Akce. Stejné sloupce, stejná ochrana proti duplicitám jako při ručním importu. CSV zadejte buď přímo jako text, nebo jako cestu na hostiteli HA:

**Import z cesty k souboru**

```yaml
action: annuals.import_csv
data:
  file_path: /config/annuals/contacts.csv
```

**Import z přímo vloženého obsahu**

```yaml
action: annuals.import_csv
data:
  content: |
    name,type,day,month,year,icon,vip,last_name
    Anna,birthday,12,4,1988,,,Miller
```

`file_path` musí ležet v adresáři uvedeném pod `homeassistant: allowlist_external_dirs` v `configuration.yaml`. Spojte to s **časovým spouštěčem** a centrálně spravované CSV zůstane podle plánu synchronizované, bez ručního nahrávání.
