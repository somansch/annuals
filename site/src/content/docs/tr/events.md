---
title: "Etkinlik ekleme"
description: "Etkinlik çeşitleri, alanları ve bir kurala veya aralığa göre düşen tarihler."
---

**Ayarlar → Cihazlar ve hizmetler** bölümünde, mevcut girişlerin listesini açmak için **"Annuals"** entegrasyon kutucuğuna, ardından **Giriş ekle**'ye tıklayın – her etkinlik için bir kez. (**Entegrasyon ekle** adımından yalnızca bir kez, [ilk ayarlar](../setup/) sırasında geçersiniz; ondan sonraki her etkinlik "Annuals" kutucuğunun içinden eklenir.)

İlk ekran **bunun ne tür bir etkinlik olduğunu** sorar, çünkü yanıt, sonraki formun neleri sorması gerektiğini belirler:

| | Çeşit | Kapsadıkları |
|---|---|---|
| 🎂 | **Birine ait yıllık bir tarih** | Doğum günü, Yıl dönümü, İsim günü, Evlilik yıl dönümü, Ölüm yıl dönümü, Evcil hayvan doğum günü, İş yıl dönümü |
| ⏳ | **Tek seferlik bir etkinlik** | Tek seferlik etkinlik – siz saklamadığınız sürece bittikten sonra otomatik olarak silinen tek bir tarih |
| 🗓️ | **Özel bir etkinlik** | Özel – bir güne veya bir [kurala](#gün-değil-kural-olan-tarihler) göre düşen, kendi yıllık tarihiniz |

Ardından her çeşit, hangi türler için geçerli olmadığını açıklayan etiketlerle her alanı taşıyan tek bir form yerine, yalnızca kendi alanlarını içeren bir form alır. Bir etkinliği sonradan düzenlerken bu ekran atlanır: etkinlik çeşidini zaten seçmiştir, bu yüzden **Yapılandır** doğrudan onun formunu açar.

![Etkinlik eklerken gelen ilk ekran: birine ait yıllık bir tarih, tek seferlik bir etkinlik veya özel bir etkinlik sunar](../../../assets/docs/annuals-add-event.png)

| Alan | Açıklama |
|---|---|
| **Ad** | Bunun kimin etkinliği olduğu (örn. "Anna"). Girişin başlığı ve varlık adı olur (ayarlandıysa Soyad ile birlikte). |
| **Soyad** | İsteğe bağlı, tatiller için sunulmaz. Ad ile soyadı ayrı tutmanızı sağlar – örn. kompakt bir kart için yalnızca adı, başka yerde tam adı kullanın. `last_name` ve `full_name` (ad + soyad ya da soyad ayarlanmadıysa yalnızca ad) sensör öznitelikleri olarak, ayrıca [özel kontrol paneli kartında](../card/) `{last_name}`/`{full_name}` yer tutucuları ve kendi sütun türleri olarak sunulur. |
| **Kişi** | İsteğe bağlı, yalnızca yedi yıllık tür. Home Assistant'ta fotoğrafı bu etkinliği temsil eden bir kişi: sensör onu `entity_picture` olarak taşır, [kontrol paneli kartı](../card/) onu simgenin yerine çizer ve [hatırlatma taslağı](../blueprint/) anlık bildirime ekler. Kişideki yeni bir fotoğraf burada da yeni fotoğraf demektir. |
| **Etkinlik türü** | Bu çeşidin kapsadığı türler – her biri uygun bir simge ve kendi toplu takvimini alır. Tek seferlik ve Özel yalnızca birer tür kapsar; bu yüzden açılır listeleri bir seçim sunmak yerine hangisi olduğunu söyler. Bir etkinliği bir çeşitten diğerine çevirmek de aynı nedenle mümkün değildir; onu silip yeniden ekleyin. |
| **Gün** / **Ay** | Yinelenen tarih. Bilerek tarih seçici yerine ayrı alanlar – bir seçici, 1970 gibi bir doğum yılına ulaşmak için sizi ay ay geriye tıklatırdı. **Özel** bir etkinliğe gün yerine bir kural verilebilir – *eylülün ilk pazarı* – aşağıdaki [Gün değil, kural olan tarihler](#gün-değil-kural-olan-tarihler) bölümüne bakın. |
| **Yıl** | Doğrudan yazın (seçici yerine birkaç tuş). Yıllık veya özel bir etkinlikte isteğe bağlıdır – bilinmiyorsa boş bırakın; başlangıç yılı olmadan hesaplanamayacağı için `occurrence_number` özniteliği gizlenir. Kesin tek bir tarih olan ve boş bırakılacak bilinmeyen bir yılı olmayan **tek seferlik etkinlikte** zorunludur. |
| **Bitiş tarihi** | **Yalnızca tek seferlik etkinlikler**, isteğe bağlı – [Birkaç güne yayılan etkinlikler](../one-time/#birkaç-güne-yayılan-etkinlikler) bölümüne bakın. |
| **Saat** / **Bitiş saati** | **Yalnızca tek seferlik etkinlikler**, isteğe bağlı – [Günün bir saati](../one-time/#günün-bir-saati) bölümüne bakın. |
| **Tarihten sonra sakla** / **Saklanacak gün sayısı** | **Yalnızca tek seferlik etkinlikler**, isteğe bağlı – [Bir etkinliği tarihinden sonra saklama](../one-time/#bir-etkinliği-tarihinden-sonra-saklama) bölümüne bakın. |
| **Ay içindeki sıra** / **Haftanın günü** | **Yalnızca özel etkinlikler**, isteğe bağlı, ikisi birlikte – [Gün değil, kural olan tarihler](#gün-değil-kural-olan-tarihler) bölümüne bakın. |
| **Tekrar aralığı** / **…ay veya yıl** | **Yalnızca özel etkinlikler**, isteğe bağlı, ikisi birlikte – [Birkaç ayda veya yılda bir tekrarlanan tarihler](#birkaç-ayda-veya-yılda-bir-tekrarlanan-tarihler) bölümüne bakın. |
| **Simgeyi geçersiz kıl** | İsteğe bağlı. Home Assistant'ın yerleşik simge seçicisi. Türün varsayılan simgesini kullanmak için boş bırakın. |
| **VIP Annual** | İsteğe bağlı, varsayılan olarak kapalı. Yalnızca bu etkinliği VIP olarak işaretler – tür veya tekrar numarasından bağımsız olarak, örn. her zaman öne çıkmasını istediğiniz yakın bir aile üyesinin doğum günü. Yalnızca görünümle ilgili bir işarettir: [özel kontrol paneli kartı](../card/) yalnızca VIP'lere göre filtreleyebilir ve ayrı bir rozet gösterebilir. |
| **Vefat etti** | İsteğe bağlı, varsayılan olarak kapalı; doğum günleri, isim günleri, evcil hayvan doğum günleri ve evlilik yıl dönümleri için: kişi vefat etti. Gün korunur ve işaretlenir – sensör `deceased: true` taşır, hatırlatıcısında *Bugün olacaktı* yazar ve kart o günün ne olacağını söyler. [Vefat etmiş kişilerin günleri](../special-days/#vefat-etmiş-kişilerin-günleri) bölümüne bakın. |

| Tür | Varsayılan simge |
|---|---|
| Doğum günü | `mdi:cake-variant` |
| Yıl dönümü | `mdi:calendar-star` |
| İsim günü | `mdi:calendar-account` |
| Evlilik yıl dönümü | `mdi:ring` |
| Ölüm yıl dönümü | `mdi:candle` |
| Evcil hayvan doğum günü | `mdi:paw` |
| İş yıl dönümü | `mdi:briefcase` |
| Özel | `mdi:calendar-heart` |
| Tek seferlik etkinlik | `mdi:timer-sand` |

**Tek seferlik etkinlik** diğer tüm türlerden farklıdır: hiç tekrarlanmaz, bu yüzden Yıl zorunludur (isteğe bağlı değil) ve onun için tekrar numarası ya da Annual Ayarları dönüm noktası yoktur. Tarihi geçtikten sonra, bir sonraki gece yarısı otomatik olarak silinir – elle temizlik gerekmez. Geri sayım istediğiniz ve bittikten sonra durmasına gerek olmayan tek bir tarih içindir, örn. ayırtılmış bir aile tatili. Durması için bir neden varsa – üzerinden geçen günleri sayacağınız bir tarih – [Tarihten sonra sakla](../one-time/#bir-etkinliği-tarihinden-sonra-saklama) anahtarını açın.

İki tür daha, **Tatil** ve **Borsa**, bu formda sunulmaz – bir tatilin kendine ait tek bir günü/ayı/yılı yoktur (resmi bir tatilin tarihi ülkeye ve yıla göre kayar); bu yüzden yalnızca [Resmi tatilleri içe aktarma](../holidays/) yoluyla, bir borsanın günü ise [kendi içe aktarımıyla](../stock-exchange/) oluşturulur.

Bir etkinliği sonradan düzenlemek veya kaldırmak için girişini **Ayarlar → Cihazlar ve hizmetler → Annuals** altında bulun ve **Yapılandır**'ı (düzenleme) ya da "⋮" menüsünü (silme) kullanın.

Tek tek yerine birçok etkinliği tek seferde eklemek için aşağıdaki [Annuals Ayarları](../settings/) bölümüne bakın.

## Gün değil, kural olan tarihler

Bazı tarihler tarih değildir. Anneler Günü mayısın ikinci pazarıdır; yani bir yıl 10 Mayıs, ertesi yıl 9 Mayıs olur; Avustralya'da Babalar Günü eylülün ilk pazarıdır. Bu tür günler resmi tatil değil özel günlerdir; bu yüzden [Resmi tatilleri içe aktarma](../holidays/) işleminin arkasındaki veritabanı çoğunlukla onları içermez – sabit bir gün ve ay ise bir yıl doğru, diğer tüm yıllarda yanlış olurdu.

Bu yüzden **Özel** bir etkinliğe gün yerine bir kural verilebilir. Formunda bunun için iki alan daha vardır: **Ay içindeki sıra** (*Birinci*, *İkinci*, *Üçüncü*, *Dördüncü* veya *Sonuncu*) ve **Haftanın günü**. Üstlerindeki **Ay** ile birlikte kuralın tamamı budur. İkisini de boş bırakırsanız – form böyle açılır – etkinlik, girdiğiniz düz gün ve ayı eskisi gibi korur.

Bu iki alan özel etkinliğin formundadır, başka hiçbirinde değildir; önce etkinlik çeşidini seçmenin kazandırdığı da budur. Diğer her tür belirli bir kişinin kendi tarihidir: bir doğum günü gerçekleştiği gündedir, herhangi bir şeyin ikinci pazarında değil.

| Özel gün | Kural |
|---|---|
| Anneler Günü (ABD ve çoğu ülke) | Mayısın ikinci pazarı |
| Babalar Günü (ABD, Birleşik Krallık, Kanada) | Haziranın üçüncü pazarı |
| Babalar Günü (Avustralya, Yeni Zelanda) | Eylülün ilk pazarı |
| Friendship Day (ABD) | Ağustosun ilk pazarı |
| Sweetest Day (ABD) | Ekimin üçüncü cumartesisi |

Sınır durumlar hakkında birkaç not:

- **İki alan birlikte çalışır.** Yalnızca birini ayarlamak yarım uygulanmaz, reddedilir; böylece bir etkinlik asla kimsenin seçmediği bir tarihe düşmez.
- **Bir kural ayarlıyken Gün alanı okunmaz** – tam yazdığınız gibi kalır; böylece kuralı temizlemek etkinliği yeniden o tarihe koyar.
- ***Beşinci* yoktur.** Üç aydan ikisinde beşinci pazar bulunmaz; yani çoğu yıl sessizce hiçbir şey üretmeyen bir seçenek olurdu. Onu arayan herkesin kastettiği ***Sonuncu***'dur ve bu başlı başına bir kuraldır: *mayısın son pazartesisi* bazı yıllarda dördüncü, bazılarında beşinci pazartesidir.
- **Sevgililer Günü aday değildir**, öyle görünse de – her yıl 14 Şubat'tır. Onu eskisi gibi gün ve ay içeren Özel bir etkinlik olarak ekleyin.
- **Bu tür bir kuralın ifade edemediği iki biçim** vardır: başka bir tarihten sayılan bir tarih (Black Friday, Thanksgiving'in ertesi günüdür; ABD'de seçim günü kasımın ilk pazartesisinden sonraki salıdır) ve kendi hesabına göre kayan Paskalya'ya bağlı her şey. İkisi de hâlâ her yıl sabit bir tarih ya da kendi takvimini gerektirir.
- **Tatil veritabanında *bulunan* tatiller etkilenmez.** Thanksgiving, Memorial Day ve diğerleri zaten her yıl için kendiliğinden belirlenir – onları her zamanki gibi içe aktarın; buradaki hiçbir şey onlar için geçerli değildir.

Sensör, her etkinlikte olduğu gibi kuralın nereye düştüğünü `next_date` içinde bildirir ve kuralın kendisini `weekday` (pazartesi = 0) ve `nth` (sonuncu için `-1`) öznitelikleri olarak taşır. Kuralı olmayan bir etkinlikte ikisi de yoktur ve her bakımdan değişmeden kalır.

## Birkaç ayda veya yılda bir tekrarlanan tarihler

Geri sayıma değer her şey yılda bir gelmez. Diş hekimi sizi altı ayda bir bekler, araç muayenesi iki yılda birdir, pasaport on yılda bir – ve her yıl kendi gününde tekrarlanan doğum günü biçimindeki bir etkinlik bunu söyleyemez. Bu yüzden **Özel** bir etkinliğe bunun yerine bir aralık verilebilir: bir sayıyla **Tekrar aralığı** ve yanında **…ay veya yıl**. Üstlerindeki gün, ay ve yılla birlikte kuralın tamamı budur – *10 Mart 2026'dan itibaren her 6 ayda bir* – ve etkinlik 10 Eylül 2026'ya, 10 Mart 2027'ye ve devamına düşer; ayın günü korunur ve 31'i olmayan bir ayda son güne çekilir.

Bundan çıkan sonuçlar:

- **Yıl gereklidir.** Aralık, saklanan tarihten itibaren sayılır; yılı olmayan bir tarihin sayılacak bir başlangıcı yoktur – form tahmin etmek yerine bunu söyler.
- **Tekrar numarası yılları değil adımları sayar**: saklanan tarih 0, bir aralık sonrası 1'dir. Hem karttaki rozet hem de sensördeki `occurrence_number` böyle okunur ve Özel türünün [dönüm noktaları](../settings/#annual-ayarları-otomatik-dönüm-noktaları) buna da diğer her sayı gibi uygulanır.
- **Kuralla birlikte olmaz.** *Her 6 ayda bir* ile *ayın ilk pazarı* iki farklı yinelenme biçimidir; form ikisini aynı anda reddeder.
- **Takvim, aralıktaki her adımı listeler** – altı aylık bir etkinlik yılda iki kez, beş yıllık bir etkinlik çoğunlukla hiç – ve [kontrol paneli kartının](../card/) [takvim gezinmesi](../card-navigation/#takvim-gezinmesi) aylar arasında gezinirken aynısını yapar.
- **CSV bunu** iki sütun olarak taşır: `interval` ve `interval_unit` – [CSV dosyasından etkinlik içe aktarma](../import-csv/) bölümüne bakın.

Sensör `interval` ve `interval_unit` değerlerini öznitelik olarak bildirir; aralığı olmayan her etkinlikte bunlar yoktur. İki alanı da boş bırakmak etkinliği eskisi gibi yılda bir kez kendi gününde tutar.
