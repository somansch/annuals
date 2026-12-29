---
title: "Tek seferlik etkinlikler"
description: "Tek bir tarihe geri sayım: birkaç gün boyunca, günün bir saatiyle ve Home Assistant'ın kendi kartlarında."
---

Tek seferlik etkinlik, geri gelmeyen tek bir tarihtir: ayırtılmış bir gezi, bir randevu, bir teslimat. Yıl gerektirir, tekrar numarası yoktur ve bittikten sonraki gece yarısı silinir – onu [saklamadığınız](#bir-etkinliği-tarihinden-sonra-saklama) sürece.

## Birkaç güne yayılan etkinlikler

Tek seferlik bir etkinliğin **Bitiş tarihi** olabilir – tek bir tarihi bir tatil gezisine, bir konferansa veya bir hastane yatışına dönüştüren budur. Boş bırakırsanız hiçbir şey değişmez; doldurursanız etkinlik başlangıç tarihinden o gün dahil olmak üzere o güne kadar sürer. [Okul tatilleri ve diğer çok günlü tatiller](../holidays/#okul-tatilleri-ve-diğer-çok-günlü-tatiller) altındaki ekran görüntüsü böyle birini gösterir: başlangıcı ve bitişi olarak listelenen bir gezi, hiç son ek almayan düz, tek günlük bir tek seferlik etkinliğin yanında.

Bitiş tarihi olduğunda değişenler:

- Geri sayım yine **başlangıca** doğru sayar ve ardından etkinlik sürdüğü sürece eksiye inmek yerine **0'da kalır**. İkisini `in_progress` ayırt eder.
- Ek öznitelikler gelir: `end_date`, `days_until_end`, `duration_days`, `in_progress` ve `reminder_message_end` (*bitiş* için çevrilmiş geri sayım ifadesi, örn. "3 gün sonra"). Tek günlük etkinliklerde bunlar yoktur; böylece onları okuyan her şey varlıklarını "bu, birkaç güne yayılıyor" anlamında kullanabilir.
- Etkinlik ilk gününden değil, **son gününden sonra kaldırılır** – iki haftalık bir tatil, iki haftanın tamamında kontrol panelinde kalır.
- **Takvim varlığında**, başlangıçta tek bir gün yerine bütün aralığı kapsayan tek bir tüm gün etkinliğidir.
- **[Kontrol paneli kartı](../card/)** onu ilk günü, son günü, ikisi birden veya gün başına bir satır olarak listeleyebilir – Etkinlikler → *Çok günlü etkinlikler*. Aynı ayar, [gömülü bir takvimden](../card-settings/#harici-takvimler) gelen çok günlü bir girişi de yönetir; bu yüzden iki kaynaktan herhangi biri böyle bir etkinlik üretebildiğinde ayar gösterilir. Her satır hangi bölüm olduğunu söyler – `Vacation (start)`, `(end)`, `(day 3)`, kartın okunduğu dilde – böylece sıradan tek günlük bir satırla karıştırılamaz. Her satır ilgili olduğu günden sayılır; bu yüzden her biri kartın kendi geçmiş etkinlik ayarlarına tabidir: iki haftalık bir etkinliğin beşinci gününde gün gün liste beşinci günden başlar ve kart geçmiş etkinlikleri göstermiyorsa *ilk gün* satırı gitmiştir. Bu nedenle *Yalnızca ilk gün* olarak ayarlanmış bir kart, gezi başladıktan sonra onu listelemeyi bırakır – *İlk ve son gün* onu bitiş satırına, *Her gün* ise içinde bulunulan güne kadar tutar.
- **[Hatırlatma taslağı](../blueprint/)** başlangıca, bitişe veya ikisine birden geri sayabilir; her biri aynı "kaç gün önce" eşiklerini kullanır – Çok günlü etkinlikler (Multi-day events) → *Ne için hatırlatılsın (Remind about)*. Yapılacaklar takibi açıkken gidiş ve dönüş, ikisinden birinin tamamlayabileceği tek öğe yerine iki ayrı öğe olur.

**end_date** sütunu, ISO `YYYY-MM-DD` tarihi olarak [etkinlik CSV'sinde](../export/) de taşınır. Bu özellikten önce yazılmış bir CSV değişmeden içe aktarılır.

## Günün bir saati

Tek seferlik bir etkinliğe bir **Saat** verilebilir – 20:00'deki konser, 06:15'teki uçuş – ve isteğe bağlı olarak bir **Bitiş saati**. Geri sayım değişmez: sensör yine günleri sayar ve `in 5 days` yine `in 5 days` olarak kalır. Değişen, etkinliğin saatini gösterebileceği yerlerdir:

- **Takvim varlığı** onu tüm gün yerine saatli bir giriş olarak listeler, saatinden bitiş saatine kadar – ya da bitiş verilmediyse bir saat uzunluğunda; her takvim uygulaması bir randevu için bunu varsayar. [Çok günlü bir etkinlikte](#birkaç-güne-yayılan-etkinlikler) saat ilk gününde, bitiş saati son günündedir; bitiş saati yoksa o son günün sonuna kadar sürer.
- **[Kontrol paneli kartı](../card/)** onu [gömülü bir takvimin](../card-settings/#harici-takvimler) saatini gösterdiği gibi gösterir: [Satır sütunları](../card-list/#satır-sütunları) altında **Saat** açıkken Tür hücresinde *20:00–22:30* olarak ve `{time}` yer tutucusunda. Saatli etkinlikler bir gün içinde, tüm gün sürenlerin ardından saatlerine göre sıralanır.
- Sensör `time` ve `end_time` değerlerini öznitelik olarak, [CSV](../import-csv/) ise aynı adlı iki sütun olarak taşır.

Bitiş saati bir başlangıç saati gerektirir ve tek günlük bir etkinlikte ondan sonra olmalıdır; çok günlü bir etkinlikte son güne aittir, bu yüzden o günün herhangi bir saati uygundur.

## Bir etkinliği tarihinden sonra saklama

**Tarihten sonra sakla** anahtarını açarsanız etkinlik bittiğinde silinmez. O zaman ters yöne sayar: üzerinden geçen günleri. "Şu kadar gün oldu" diyen bir kartın ihtiyacı budur – taşındığınız gün, sigarayı bıraktığınız gün.

![Tek seferlik bir etkinliğin formundaki iki alan: Tarihten sonra sakla anahtarı ve Saklanacak gün sayısı](../../../assets/docs/one-time-keep-event.png)

- **Saklanacak gün sayısı** ne kadar kalacağını söyler: etkinlik, bittikten o kadar gün sonra silinir. Boş bırakılırsa siz silene kadar kalır. Sayı yalnızca anahtar açıkken kullanılır.
- Sensör sıfırın ötesine saymayı sürdürür: ertesi gün `-1`, ondan sonraki gün `-2`. Eksi işareti olmadan aynı sayı `days_since` özniteliğidir; bu öznitelik yalnızca etkinlik bittikten sonra vardır. `reminder_message` "Dün" ve "12 gün önce" olur.
- [Çok günlü bir etkinlik](#birkaç-güne-yayılan-etkinlikler) **son** gününden sayar; saklanacak günler de oradan sayılır.
- **[Kontrol paneli kartı](../card/)** onu, saklandığı sürece geçmiş bir etkinlik olarak listeler – *12 gün önce* – kartın kendi *Geçmiş gün sayısı* ayarı ne derse desin. Çok günlü bir etkinlik o zaman son gününde tek bir satırdır.
- **Takvim varlığı** onu, her geçmiş giriş gibi kendi tarihinde tutar.
- **[Hatırlatma taslağı](../blueprint/)** onu hatırlatmaz: "kaç gün önce" eşikleri eksi bir sayıyla hiçbir zaman eşleşmez.
- [CSV](../import-csv/) ikisini `keep_after` ve `keep_days` sütunları olarak taşır.

![Saklanan dört tek seferlik etkinliği, dünden 3 yıl öncesine kadar, henüz gelecek etkinliklerin üstünde geçmiş satırlar olarak listeleyen kart](../../../assets/docs/one-time-keep-event-card.png)

Etkinlik, oluşturduğunuzda geçmişte olabilir. Ondan itibaren ileri sayan bir Markdown kartı:

```yaml
type: markdown
content: >
  {% set event = 'sensor.annuals_one_time_moved_in' %}

  ## {{ state_attr(event, 'full_name') }}

  {% set days = state_attr(event, 'days_since') %}
  {% if days is none %}
  Not yet - {{ states(event) }} days to go
  {% else %}
  **{{ days }} days** since {{ state_attr(event, 'next_date') }}
  {% endif %}
```

## Home Assistant'ın kendi kartlarında

![Hepsi aynı tek seferlik etkinliğin geri sayımını gösteren bir rozet, bir Kutucuk kartı ve bir Markdown kartı](../../../assets/docs/one-time-examples.png)

Tek seferlik bir etkinliğin sensörü (`state` = kalan gün, ayrıca `full_name` ve `next_date` öznitelikleri) Home Assistant'ın yerleşik kartlarıyla çalışır – özel kart gerekmez. Onu göstermenin en küçükten en esneğe üç yolu:

- **Rozet** (bir görünümün veya Başlık kartının üstünde) – **Ayarlar** (kalem simgesi) → **Rozet ekle** → etkinliğin sensörünü seçin. Simgesini, adını ve "X gün" bilgisini küçük bir hap içinde gösterir.
- **Kutucuk kartı** – bir kart ekleyin, sensörü seçin; önerilen Kutucuk kartı aynı şeyi küçük, bağımsız bir kart olarak gösterir.
- **Markdown kartı** – geri sayım sıfıra yaklaştıkça uyum sağlayan tam bir cümle için (örn. "Daha 3 gün var" → "Yarın başlıyor!" → "İşte o gün geldi! 🎉"):

```yaml
type: markdown
content: >
  ## 🌴 {{ state_attr('sensor.annuals_one_time_vacation', 'full_name') }}

  {% set days = states('sensor.annuals_one_time_vacation') | int(0) %}
  {% if days == 0 %}
  **Today's the day!** 🎉
  {% elif days == 1 %}
  Starts **tomorrow**!
  {% else %}
  Still **{{ days }} days** to go
  {% endif %}

  📅 {{ state_attr('sensor.annuals_one_time_vacation', 'next_date') }}
```

Bunlardan herhangi birini olduğu gibi kullanmak için `sensor.annuals_one_time_vacation` yerine kendi tek seferlik etkinliğinizin varlık kimliğini yazın.
