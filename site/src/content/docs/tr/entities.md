---
title: "Varlıklar"
description: "Her etkinliğin sensörü, takvimler ve tüm öznitelikleri."
---

Eklediğiniz her etkinlik kendi yapılandırma girişidir ve `<Type>: <Name>` biçiminde başlıklandırılır (örn. "Doğum günü: Anna"); böylece entegrasyon sayfası türe göre gruplar ve arar. İlk ayarlar sırasında oluşturulan tek **"Annuals Ayarları" merkez girişi**, türe göre paylaşılan takvimlerin (ve gelecekte etkinlikler genelindeki varlıkların) sahibidir. [Annuals Ayarları](../settings/) altında listelenen araçların ötesinde kendine ait etkinlik alanları yoktur; bütün entegrasyonu kaldırmıyorsanız onu elle silmeyin.

| Varlık | Açıklama |
|---|---|
| `sensor.annuals_<type>_<name>` | Etkinlik başına bir tane. Durum, sonraki tekrara kalan gün sayısıdır ([tarihinden sonra saklanan](../one-time/#bir-etkinliği-tarihinden-sonra-saklama) tek seferlik bir etkinlikte eksi); görünen ad, tür önekli çevrilmiş etkinlik adıdır (örn. "Doğum günü Anna"). entity_id içindeki `<type>`, aynı adı paylaşan iki etkinliğin (örn. bir doğum günü ve bir evlilik yıl dönümü) çakışmasını önler ve "Özel" dahil her tür için geçerlidir. |
| `calendar.annuals_<type>` | Etkinlik *türü* başına bir tane (Tatil ve Borsa ile toplam on bir), çoğul adlandırılır (örn. "Doğum günleri") ve tüm girişlerinizdeki o türden her etkinliği bir araya toplar – onu yerleşik Takvim panelinden açın. |

Her etkinliğin sensöründeki öznitelikler:

| Öznitelik | Açıklama |
|---|---|
| `state` | Sonraki tekrara kalan gün sayısı. |
| `type` | Şunlardan biri: `birthday`, `anniversary`, `name_day`, `wedding_anniversary`, `memorial`, `pet_birthday`, `work_anniversary`, `custom`, `one_time`, `holiday`, `market` ([Borsa günleri](../stock-exchange/) bölümüne bakın). |
| `type_label` | Yukarıdaki türün Home Assistant'ta ayarlı sunucu diline çevrilmiş hali (örn. "Birthday"/"Doğum günü") – tür başına kendi etiketlerinizi sabit yazmadan cümle kurmak için kullanışlıdır. |
| `name` | Girildiği haliyle düz ad (örn. "Anna"), varlığın görünen adına gömülü tür öneki olmadan – kontrol panelinde cümle kurmak için kullanışlıdır. |
| `last_name` | Girildiği haliyle **Soyad** alanı ya da ayarlanmadıysa boş metin. `holiday` etkinliklerinde her zaman boş metin. |
| `full_name` | `name` + `last_name` (örn. "Anna Miller") ya da soyad ayarlanmadıysa yalnızca `name`. `holiday` etkinliklerinde her zaman `name` ile aynıdır. |
| `next_date` | Sonraki tekrarın tarihi (ISO biçimi) – `one_time` etkinliklerinde sabit, yinelenmeyen tarihi; geri sayım göstergesi oluşturmak için kullanışlıdır. |
| `previous_date` | Yalnızca `holiday` ve `market` etkinlikleri – bugünden önceki son tekrarın tarihi (ISO biçimi), ilkinden önce `null`. Kartın **Geçmiş gün sayısı** penceresi bundan geriye sayar; çünkü kayan bir tatil bir yıl önce bu yılki gününde değildi. |
| `occurrence_number` | Sonraki tarihin kaçıncı tekrar olacağı (örn. 30. doğum günü için `30`) – yıl girilmediyse `null`. `holiday` ve `one_time` etkinliklerinde her zaman `null`, çünkü ikisi de "tekrar numarası" kavramının geçerli olduğu biçimde yinelenmez. |
| `reminder_message` | `state` için hazır, çevrilmiş bir geri sayım ifadesi, örn. "7 gün sonra", "Yarın" veya "Bugün" – `type_label` ile aynı dilde. |
| `day`, `month`, `year` | Etkinliğin girildiği haliyle tarihi (`year` bilinmediğinde `null` – `one_time` etkinliklerinde her zaman ayarlıdır, [Etkinlik ekleme](../events/) bölümüne bakın). `holiday` etkinlikleri için geçerli değildir – resmi bir tatilin tarihi yıla göre kaydığından bunun yerine `next_date` değerine bakın. Yinelenme kuralı olan bir `custom` etkinliğinde `day`, içinde bulunduğu değil, geri döneceği tarihtir – gerçekte nereye düştüğü `next_date` içindedir. |
| `weekday`, `nth` | Yalnızca yinelenme kuralı olan `custom` etkinlikleri ([Gün değil, kural olan tarihler](../events/#gün-değil-kural-olan-tarihler) bölümüne bakın) – `weekday`, pazartesi için `0` ile pazar için `6` arasıdır; `nth`, `1` ile `4` arasıdır ya da ayın sonuncusu için `-1`. Kuralı olmayan her etkinlikte ikisi de yoktur; yani yalnızca varlıkları bile "bu tarih bir kuraldır" demektir. |
| `interval`, `interval_unit` | Yalnızca tekrar aralığı olan `custom` etkinlikleri ([Birkaç ayda veya yılda bir tekrarlanan tarihler](../events/#birkaç-ayda-veya-yılda-bir-tekrarlanan-tarihler) bölümüne bakın) – sayı ve `months` veya `years`. `occurrence_number` o zaman saklanan tarihten itibaren adımları sayar. |
| `person`, `entity_picture` | Yalnızca bir **Kişi** verilen etkinlikler – `person.*` varlık kimliği ve sensörün kendi resmi olarak o kişinin fotoğrafı. |
| `time`, `end_time` | Yalnızca saat verilen `one_time` etkinlikleri – `HH:MM`, [Günün bir saati](../one-time/#günün-bir-saati) bölümüne bakın. |
| `todo` | [Annual Ayarları](../settings/#annual-ayarları-otomatik-dönüm-noktaları) altında seçilen yapılacaklar listelerinden birindeki hâlâ açık bir öğe şu anda bu etkinlikle eşleşiyorsa `true`, aksi halde `false` (hiç liste seçilmediği sürece de her zaman `false`). |
| `vip` | Bu etkinlikte **VIP Annual** işareti ayarlıysa `true`, aksi halde `false`. |
| `deceased` | **Vefat etti** olarak işaretlenmiş bir doğum günü, isim günü, evcil hayvan doğum günü veya evlilik yıl dönümünde `true`, diğer her şeyde `false` – [Vefat etmiş kişilerin günleri](../special-days/#vefat-etmiş-kişilerin-günleri) bölümüne bakın. `reminder_message` değeri o zaman *Bugün olacaktı* olur. |
| `important` | Yaklaşan tekrar numarası, o türün [Annual Ayarları](../settings/#annual-ayarları-otomatik-dönüm-noktaları) içindeki dönüm noktalarından biriyle eşleşiyorsa `true`, aksi halde `false` (yıl girilmediyse denetlenecek bir tekrar numarası olmadığından her zaman `false` – aynı nedenle `one_time` etkinliklerinde de her zaman `false`). |
| `category`, `country`, `subdivision`, `holiday_key` | Yalnızca `holiday` ve `market` etkinlikleri – içe aktarılan tatilin kategorisi ([Resmi tatilleri içe aktarma](../holidays/) bölümüne bakın), ülke kodu (bir `market` etkinliğinde `XNYS` gibi bir piyasa kodu), alt bölge kodu (seçilmediyse boş) ve gerçek/kaydırılmış karşılığıyla eşleştirmek için kullanılan değişmez kimlik anahtarı (örn. "New Year's Day"). Diğer her türde `null`/yok. |
| `observed` | Yalnızca `holiday` etkinlikleri – bu varlık tatilin gerçek tarihi yerine uygulamadaki (hafta sonundan kaydırılmış) tarihini izliyorsa `true`, [Resmi tatilleri içe aktarma](../holidays/) bölümüne bakın. Diğer her türde `false`/yok. |
| `end_date`, `days_until_end`, `duration_days`, `in_progress`, `reminder_message_end` | Yalnızca çok günlü tek seferlik etkinlikler ([Birkaç güne yayılan etkinlikler](../one-time/#birkaç-güne-yayılan-etkinlikler) bölümüne bakın) – ISO tarihi olarak son gün, ona geri sayım, etkinliğin kaç gün kapsadığı, şu anda sürüp sürmediği ve bitiş için çevrilmiş geri sayım ifadesi. Tek günlük etkinliklerde ve diğer her türde hiçbiri yoktur. |
| `days_since` | Yalnızca [tarihinden sonra saklanan](../one-time/#bir-etkinliği-tarihinden-sonra-saklama) tek seferlik etkinlikler ve yalnızca bittikten sonra – etkinliğin son gününden beri geçen gün sayısı. Başka her yerde yoktur. |
| `break_part` | Yalnızca `holiday` etkinlikleri – bu varlığın çok günlü bir tatilin hangi bölümü olduğu: `start`, `end` veya `day` ([Okul tatilleri](../holidays/#okul-tatilleri-ve-diğer-çok-günlü-tatiller) bölümüne bakın). Tek günlük tatillerde ve diğer her türde `null`; buna göre bir filtrenin onları rahat bırakmasını sağlayan da budur. |

Tür başına takvimlerin öznitelikleri (o tür için şu anki ya da sıradaki etkinliği yansıtan standart Home Assistant takvim varlığı öznitelikleri):

| Öznitelik | Açıklama |
|---|---|
| `state` | Bugün bu türün etkinliklerinden birine denk geldiğinde `on` (bütün gün boyunca, [saati](../one-time/#günün-bir-saati) olan tek seferlik bir etkinlikte ise kendi saatleri boyunca), aksi halde `off`. |
| `message` | Takvimde gösterilen etkinlik özeti, örn. "Anna - Doğum günü (26)" (Özel ve Tek seferlik etkinliklerde yalnızca ad; türü veya her zaman `null` olan bir tekrar numarasını yinelemek gereksiz olurdu). |
| `all_day` | Günün bir saati olan tek seferlik etkinlikler dışında `true`. |
| `start_time`, `end_time` | Etkinliğin `YYYY-MM-DD HH:MM:SS` biçimindeki tarihi (başlangıç gece yarısı, bitiş sonraki gece yarısı – günün bir saati olan tek seferlik bir etkinlikte ise kendi saatleri). |
| `location`, `description` | Her zaman boş – şu anda doldurulmuyor. |
