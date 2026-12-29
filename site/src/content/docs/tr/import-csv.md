---
title: "CSV dosyası içe aktarma"
description: "Dosyanın sütunları, yeniden içe aktarma ve zamanlanmış içe aktarma."
---

**Ayarlar → Cihazlar ve hizmetler → Annuals** altında **"Annuals Ayarları" merkez girişini** bulun, **Yapılandır**'a tıklayın ve **"Etkinlikleri içe aktar" → "CSV"** seçin. İçe aktarma, etkinlikleri tek tek eklemek yerine bütün bir kişi listesini bir kerede getirmek için kullanışlıdır.

Dosyada şu sütunları içeren bir başlık satırı olmalıdır:

| Sütun | Zorunlu | Açıklama |
|---|---|---|
| `name` | Evet | Bunun kimin etkinliği olduğu. |
| `type` | Evet | Dahili İngilizce anahtarlardan biri, büyük/küçük harfe duyarlı değildir: `birthday`, `anniversary`, `name_day`, `wedding_anniversary`, `memorial`, `pet_birthday`, `work_anniversary`, `custom`, `one_time`. Dil ayarınızdan bağımsız olarak her zaman İngilizce – çevrilmiş etiketler burada kabul edilmez. |
| `day`, `month` | Evet | Yinelenen tarih. |
| `year` | Hayır, `one_time` dışında (orada zorunlu) | Bilinmiyorsa boş bırakın – `one_time` satırlarında buna izin verilmez, yukarıdaki [Etkinlik ekleme](../events/) bölümüne bakın. |
| `icon` | Hayır | Türün varsayılanını geçersiz kılan bir MDI simge adı (örn. `mdi:cake-variant`). |
| `vip` | Hayır | Etkinliği VIP olarak işaretlemek için `1`/`true`/`yes`/`y`/`x` kabul eder (büyük/küçük harf duyarsız). Aksi halde boş bırakın veya sütunu atlayın. |
| `deceased` | Hayır | `vip` ile aynı değerler; `birthday`, `name_day`, `pet_birthday` ve `wedding_anniversary` için: vefat etmiş birinin günü – [Vefat etmiş kişilerin günleri](../special-days/#vefat-etmiş-kişilerin-günleri) bölümüne bakın. Diğer tüm türlerde yok sayılır. |
| `last_name` | Hayır | `name` alanından ayrı tutulur – yukarıdaki [Etkinlik ekleme](../events/) bölümüne bakın. |
| `end_date` | Hayır | Yalnızca `one_time` satırları – satırın kendi tarihinden sonra gelen ve onu çok günlü bir etkinliğe dönüştüren bir ISO `YYYY-MM-DD` tarihi ([Birkaç güne yayılan etkinlikler](../one-time/#birkaç-güne-yayılan-etkinlikler) bölümüne bakın). |
| `nth`, `weekday` | Hayır | Yalnızca `custom` satırları ve yalnızca ikisi birlikte – [Gün değil, kural olan tarihler](../events/#gün-değil-kural-olan-tarihler) altında anlatılan yinelenme kuralı. `nth`, `1` ile `4` arasıdır ya da ayın sonuncusu için `-1`; `weekday`, pazartesi için `0` ile pazar için `6` arasıdır. Satırın kendi `month` değeri kuralın uygulandığı aydır ve `day` değeri o zaman okunmaz. |
| `person` | Hayır | Yalnızca yedi yıllık tür – fotoğrafı etkinliği temsil eden bir `person.*` varlık kimliği, [Etkinlik ekleme](../events/) bölümüne bakın. |
| `interval`, `interval_unit` | Hayır | Yalnızca `custom` satırları, yalnızca ikisi birlikte ve yalnızca bir `year` ile – [Birkaç ayda veya yılda bir tekrarlanan tarihler](../events/#birkaç-ayda-veya-yılda-bir-tekrarlanan-tarihler) altında anlatılan tekrar aralığı. `interval` bir tam sayıdır, `interval_unit` `months` veya `years` olur. |
| `time`, `end_time` | Hayır | Yalnızca `one_time` satırları – `HH:MM`, [Günün bir saati](../one-time/#günün-bir-saati) bölümüne bakın. `end_time` bir `time` gerektirir ve tek günlük bir satırda ondan sonra olmalıdır. |
| `keep_after`, `keep_days` | Hayır | Yalnızca `one_time` satırları – `keep_after`, `vip` ile aynı değerlerle, etkinliği bittikten sonra saklar; `keep_days` o zaman kaç gün kalacağıdır (boş: siz silene kadar), [Bir etkinliği tarihinden sonra saklama](../one-time/#bir-etkinliği-tarihinden-sonra-saklama) bölümüne bakın. |

Bir değer boş olsa bile her sütunu koruyun – sondaki virgülü eksik bir satır, sonraki değerleri sola kaydırır. Fazladan bir hücresi olan satır, o hücre olmadan okunur. Hücreler virgül, noktalı virgül veya sekmeyle ayrılabilir – başlık satırı hangisini kullanıyorsa – böylece noktalı virgül yazan bir hesap tablosunun kaydettiği dosya olduğu gibi içe aktarılır.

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

Aynı CSV'yi sonradan yeniden içe aktarmak – örn. zamanlamayla eşitlenen, merkezi olarak tutulan bir dosya – yinelenen etkinlikler oluşturmaz. Her satır mevcut girişlerle tür + gün/ay + ad üzerinden eşleştirilir (yıl veya last_name değil; böylece yanlış bir doğum yılını düzeltmek ya da önceden eksik olan bir soyadı doldurmak yine aynı kişiyle eşleşir); eşleşme, ikinci bir etkinlik eklemek yerine o etkinliğin verilerini yerinde günceller. Tek istisna, soyadı eşleşen girişte zaten bulunan soyaddan farklı olan satırdır: ikisi de 3 Mayıs doğumlu olan Anna Miller ve Anna Smith iki kişidir ve iki etkinlik olarak kalır. Bu yalnızca CSV ile içe aktarılan etkinlikler için geçerlidir – elle eklenen etkinliklere sonraki bir içe aktarma asla dokunmaz ve onlarla eşleştirilmez.

Zamanlanmış veya otomatik içe aktarmalar için (her seferinde arayüzde tıklamak yerine) **`annuals.import_csv`** eylemini bir otomasyondan, betikten ya da Ayarlar → Araçlar → Eylemler bölümünden çağırın. Elle içe aktarmayla aynı sütunlar, dosyaya dayalı aynı yineleme önleme davranışı. CSV'yi satır içi metin olarak veya HA ana makinesindeki bir yol olarak verin:

**Dosya yolundan içe aktarma**

```yaml
action: annuals.import_csv
data:
  file_path: /config/annuals/contacts.csv
```

**Satır içi içerikten içe aktarma**

```yaml
action: annuals.import_csv
data:
  content: |
    name,type,day,month,year,icon,vip,last_name
    Anna,birthday,12,4,1988,,,Miller
```

`file_path`, `configuration.yaml` içinde `homeassistant: allowlist_external_dirs` altında listelenen bir dizinin içinde olmalıdır. Merkezi olarak tutulan bir CSV'yi elle yeniden yüklemeden zamanlamayla eşitlemek için bunu bir **zaman tetikleyicisiyle** birleştirin.
