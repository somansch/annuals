---
title: "Kartın gösterdikleri"
description: "Tarih biçimi, geri sayım, birkaç yerden tatiller, yapılacaklar ve harici takvimler."
---

## Tarih biçimi

**Tarih biçimi** (Ayarlar → Genel), [Tarih sütununun](../card-list/#satır-sütunları) bir etkinliğin tarihini nasıl yazacağını belirler. Sekiz seçenek vardır; her biri açılır listede bir ad yerine gerçek bir tarih olarak listelenir, böylece sonuca bakarak seçersiniz:

| Seçenek | en-US | de |
|---|---|---|
| Kısa (varsayılan) | Aug 11 | 11. Aug. |
| Kısa, gerektiğinde yılla | Aug 11 / Aug 11, 2027 | 11. Aug. / 11. Aug. 2027 |
| Kısa, haftanın günüyle | Wed, Aug 11 | Mi., 11. Aug. |
| Sayısal | 8/11 | 11.8. |
| Sayısal, yılla | 8/11/2027 | 11.8.2027 |
| Uzun | August 11, 2027 | 11. August 2027 |
| Yalnızca haftanın günü | Wednesday | Mittwoch |
| Tam | Wed, Aug 11, 2027 | Mi., 11. Aug. 2027 |

Gün/ay sırası, ayırıcılar ve ay yazımı tarayıcının kendi yerel ayar verilerinden gelir; böylece siz hiçbir şey yapılandırmadan 18 dilin her biri kendi kurallarını alır. İkinci seçenek yılı yalnızca içinde bulunulan yılın dışındaki tarihlere ekler – her yıl tekrarlanan etkinliklerin kartında kullanışlıdır; orada yıl, gerekli olduğu o tek girişe kadar gereksizdir (iki yıl sonraki bir [tek seferlik etkinlik](../one-time/#home-assistantın-kendi-kartlarında) ya da yeni yıla az önce geçmiş bir etkinlik).

Aynı ayar, [Özel metin sütunlarındaki](../card-list/#satır-sütunları) `{date}` yer tutucusunu ve [Timeline düzenindeki](../card-timeline/) **Tarihi göster** seçeneğini de yönetir; böylece tek bir kart tutarlı okunur. Bir geri sayıma dokununca görünen tam tarih bilerek bunun dışındadır: sütunlar neye ayarlı olursa olsun, görevi günü açık ve net yazmaktır.

**"Bugün" yaz** (hemen altında), Tarih sütununun bir etkinliğin kendi gününde tarih yerine "Bugün" yazıp yazmayacağını belirler. Varsayılan olarak açıktır; düz bir tarih listesi gibi okunması istenen bir kart için kapatın.

## Hafta ve ay olarak geri sayım

**Geri sayım** (Ayarlar → Genel), gün cinsinden bir mesafenin nasıl yazılacağını belirler. Varsayılan olan **Hafta, ay ve yıl**, iki haftadan yakın her şey için günleri korur – *bugün*, *yarın*, *9 gün sonra* – ve ondan sonra doğal okunan birime yuvarlar: 14 günde *2 hafta sonra*, 55 günde *8 hafta sonra*, 60 günde *2 ay sonra*, 730 günde *2 yıl sonra*. **Gün** ise baştan sona *47 gün sonra* ve *120 gün önce* der; bu ayar var olmadan önce her kartın yazdığı da buydu. İfade, kartın dili için tarayıcının kendi ifadesidir; böylece *za 3 tygodnie*, kartın bunu bilmesi gerekmeden haftaları Lehçenin saydığı gibi sayar. Kartın saydığı her yerde geçerlidir: Geri sayım sütunu, `{when}` yer tutucusu ve [Timeline](../card-timeline/) cümlesi.

## Birkaç yerden tatiller

Bir kart birden fazla ülkeden veya bölgeden tatil taşıdığında, bunun nasıl okunacağına Ayarlar → Etkinlikler sekmesindeki üç ayar karar verir.

**Birden çok ülkenin paylaştığı tatilleri birleştir**, birkaç yerde kutlanan bir tatili, yerleri adın ardına yazarak tek bir satırda toplar. **Bölge biçimi** bir bölgeyi `US (CA)` yerine `US (California)` olarak yazar; ülke her iki durumda da kod olarak kalır.

![Beş ABD eyaletinin tatilleri tek kartta, paylaşılan tatiller tek satırda birleştirilmiş](../../../assets/docs/annuals-card-holiday-joined-2.png)

Ülke genelindeki tatiller yalnızca ülkeyi gösterir (`US`), çünkü orada geçerlidirler; birleştirilmiş bir satır geldiği her yeri listeler (`US (Hawaii) · US (Illinois)`).

**Ülkeler ve bölgeler**, kartı içe aktardıklarınızın bir bölümüyle sınırlar. Hepsinin seçili olması filtre yok demektir; böylece sonradan içe aktarılan bir ülke, ayara dönmeden görünür. Ülke genelindeki tatillerin bölge taşımadığını unutmayın; yalnızca `US (California)` seçmek federal tatiller olmadan California'nın kendi tatillerini gösterir – onları geri getirmek için `US` ekleyin.

### Birleştirme olmadığında

Birleştirme **ad** üzerinden eşleştirir; bu yüzden aynı güne farklı adlar veren iki yer ayrı kalır – yukarıdaki ekran görüntüsündeki `Day After Thanksgiving` ve `Friday After Thanksgiving` aynı cumadır. [Tatil adları](../holidays/#kendi-dilinizde-tatil-adları) bunun içindir: birini diğeriyle eşleşecek şekilde yeniden adlandırın, sonraki çizimde birleşirler.

Ülkeler arasında bu istisna değil, olağan durumdur; çünkü `holidays` kütüphanesi her ülkenin adlarını o ülkenin kendi dillerinde taşır – bir İspanyol veya Fransız takviminin ayrıca Almancaya çevrilmesi için bir neden yoktur. 15 Ağustos'u Bavyera, Saarland, İspanya, Fransa ve İtalya'dan içe aktarın; `Mariä Himmelfahrt`, `Asunción de la Virgen`, `Assomption` ve `Ferragosto` elde edersiniz: tek tatil, beş giriş, dört farklı ad; bu yüzden yalnızca iki Alman girişi birleşir.

Almanca olmayan üç girişe bir kez Almanca adı verin; bütün küme tek bir satırda toplanır:

![Dört ülkede beş yerde kutlanan bir tatil, tek satırda birleştirilmiş](../../../assets/docs/annuals-card-holiday-joined.png)

Aynı yöntem, dili kütüphanede hiç bulunmayan bir ülkede de işe yarar: hangi adla içe aktarılmış olursa olsun ona 18 dilin her birinde bir ad verebilirsiniz ve kart, kendi Dil ayarıyla eşleşeni kullanır.

## Yapılacaklar

Ayarlar → Etkinlikler → **Yapılacaklar**, karta mevcut `todo.*` listelerinizden birini veya birkaçını gösterir. Bunlardan birinde hâlâ açık bir öğesi olan her etkinlik, simgesinde küçük bir raptiye rozeti alır – onunla ilgili yapılacak bir şey kaldığının, zaten baktığınız yerde duran bir hatırlatıcısı:

![Liste ve Timeline düzenlerinde yapılacak raptiyesi rozetleri](../../../assets/docs/annuals-card-todo-tasks.png)

Elle bağlanması gereken hiçbir şey yoktur. Kart hangi öğenin hangi etkinliğe ait olduğunu kendisi belirler:

- **Önce son tarih**, her zaman. Son tarihi olmayan ya da son tarihi etkinlikten farklı bir güne denk gelen bir öğe, metni ne derse desin asla eşleştirilmez.
- **Sonra öğenin kendi metni**; etkinliğin **tam adı**, **adı**, **türü** ve **tekrar numarası** bu sırayla puanlanır. Böylece "Anna Miller'a hediye al", yalnızca tarihi paylaşan düz bir "Hediye al" öğesini geçer.
- **Eşitliğe dokunulmaz.** Bir öğe o gündeki iki etkinliğe aynı ölçüde uyuyorsa tahmin yürütülmez, ikisiyle de eşleştirilmez – rozet yalnızca kartın gerçekten emin olduğu yerde görünür.

Bu, birlikte gelen [hatırlatma taslağının](../blueprint/) isteğe bağlı yapılacaklar takibiyle doğal olarak uyuşur; taslak etkinliğin tarihini ve adını zaten her öğeye yazar – ama son tarih doğru olduğu sürece elle yazılmış öğeler de aynı şekilde çalışır.

**Karttan tamamla** (varsayılan olarak açık, aynı bölüm): rozetli bir etkinliğin simgesine tıklamak onay ister ve ardından o etkinliğin tüm açık öğelerini tamamlandı olarak işaretler. Liste düzeninde satır simgesinde, [Timeline düzeninde](../card-timeline/) ise başlık simgesinde ve genişletilmiş Ayrıntılar listesinde çalışır. Rozetin yalnızca gösterge olarak kalması için kapatın. Timeline eksenindeki bir noktanın rozeti her iki durumda da yalnızca göstergedir, çünkü bir noktaya tıklamak zaten ipucunu açar.

![Yapılacak öğesini karttan tamamlamak için rozetli bir etkinliğin simgesine tıklama](/annuals/docs/annuals-card-todo-tasks.gif)

**Yalnızca açık yapılacaklar** (Düzen → Genel → **Göster / Gizle**) aynı eşleştirmeyi bir filtreye dönüştürür: yalnızca hâlâ açık bir öğesi olan etkinlikler gösterilir. Yanındaki **Yalnızca VIP** / **Yalnızca Important** anahtarlarıyla birleşmek yerine onları daraltır – bu ikisi birbiriyle "biri yeterli" olarak birleşir, bu da onların üzerine uygulanır; yani üçünün de açık olması "hâlâ yapılacak bir şeyi olan VIP veya Important etkinlikler" demektir. Diğer ikisi gibi yalnızca Annuals'ın kendi etkinliklerini daraltır: gömülü bir [harici takvim](#harici-takvimler) etkinliği, kartın görebileceği bir yapılacak öğesini asla taşıyamaz; bu yüzden asla geçemeyeceği bir sınamayla elenmek yerine listede kalır.

Rozetin simgesi ve renkleri, Düzen → Vurgulama altında diğer rozetlerle birliktedir: bir **Açık yapılacaklar** açma/kapama anahtarı, kullanılacak MDI simgesi (varsayılan olarak `mdi:pin`) ve ayrı Liste/Timeline renkleri (varsayılan olarak temanın kırmızısı) – VIP ve Important'ın sahip olduğu denetimlerin aynısı.

## Harici takvimler

Ayarlar → Etkinlikler → **Harici takvimler**, mevcut Home Assistant `calendar.*` varlıklarınızdan birini veya birkaçını (Google, CalDAV, bir Yerel Takvim yardımcısı, başka bir entegrasyonun takvimi, ...) aynı kartta Annuals'ın kendi etkinliklerinin yanına gömmenizi sağlar. Bir Annuals etkinliğinin aksine, harici takvim etkinliği her yıl tekrarlanan bir "sonraki tekrar"a değil, kendi gerçek tarihine düşer – ve diğer etkinliklerle paylaştığı bir gün içinde kendi saatine göre sıralanır (önce tüm gün sürenler, ardından saatliler en erkenden başlayarak); bir Annuals etkinliği, [saati olan tek seferlik bir etkinlik](../one-time/#günün-bir-saati) olmadıkça tüm gün sürüyormuş gibi sıralanır.

Varlık seçicisinden istediğiniz sayıda takvim seçin; her birinin kartta ayarlı gün penceresindeki etkinlikleri (`days_ahead`/`days_past`/`soon_days`, diğer her şeyle aynı) otomatik olarak alınır – içe aktarma adımı yoktur, ayrı giriş yoktur ve Annuals'ın kendi `types`/`categories`/VIP/Important filtrelerine etkisi yoktur; bunlar bir takvim etkinliği için zaten geçerli değildir.

Birkaç günü kapsayan bir giriş – ortak bir aile takvimindeki bir tatil, bir konferans, bir okul tatili – [bitiş tarihi olan tek seferlik bir etkinlikle](../one-time/#birkaç-güne-yayılan-etkinlikler) aynı ayarı, **Çok günlü etkinlikler**'i (Ayarlar → Etkinlikler) izler: ilk günü, son günü, ikisi birden veya gün başına bir satır. Her satır, kartın kendi dilinde hangi bölüm olduğunu söyler: *Kayak gezisi (başlangıç)* / *(bitiş)* / *(3. gün)*. Tüm gün süren bir giriş, Home Assistant'ın bildirdiği gibi okunur; onun bitişi ertesi sabahtır – yani pazartesiden cumaya bir giriş altı değil beş gündür – gece yarısını aşan saatli bir giriş ise gerçekten dokunduğu günleri sayar, başlangıç saatini ilk satırında, bitiş saatini son satırında tutar. Aynı gün başlayıp biten sıradan bir randevu değişmez.

Bir takvim etkinliğinin kendi saat aralığını, konumunu veya açıklamasını göstermek için:

- **Liste düzeni**: bir **Saat**, **Konum** ve/veya **Açıklama** sütunu ekleyin ([Satır sütunları](../card-list/#satır-sütunları)) ya da aynı üç anahtarı doğrudan Tür alanında kullanın ([Satır sütunları](../card-list/#satır-sütunları) altındaki **Yalnızca harici takvimler** grubu) – her iki durumda da bunların hiçbirine sahip olmayan bir etkinlikte boş kalırlar.
- **Timeline düzeni**: **Saati göster** / **Konumu göster** / **Açıklamayı göster** seçeneklerini açın (Düzen → Timeline → Seçenekler) – her biri, **Tarihi göster**'in zaten kullandığı aynı sondaki paranteze eklenir, örn. "...3 gün sonra (15:00–16:00 · Ev · Haftalık toplantı)". Dördü de bağımsız anahtarlardır; herhangi bir birleşimi (veya hiçbiri) aynı anda açık olabilir.

Bir takvim etkinliğinin simgesi, kaynak takvimin kendi simgesinden gelir. Nokta/metin rengi o takvime özgü **takvim rengini** izler – gömülü her takvim, ortak bir renk paylaşmak yerine kendi rengini korur. "Tür" metni – bir satırın veya Timeline cümlesinin başka durumda tür göstereceği her yerde – varsayılan olarak kaynak takvimin kendi adıdır, örn. "Ekip toplantısı - Aile"; bir Annuals etkinliğinin "Anna - Doğum günü" göstermesi gibi (Saat/Konum/Açıklama zaten yeterince açıklayıcı olduğunda bunu **Takvim adı** anahtarıyla kapatın).

Saat, Konum ve Açıklama'nın her biri, alan kendi sütununda da olsa bir Tür sütununun içinde de olsa, Tasarım sekmesinde **Harici takvim alanları** altında kendi satırını alır; böylece uzun bir açıklama, üstündeki saat küçültülmeden küçültülebilir. Üçü de varsayılan olarak temanın ikincil metin rengini kullanır. Onları çevrelerindeki Annuals alanlarından ayrı ayarlamak, bunu söyleyen bir sütun eklemeden gömülü bir takvim girişini bir Annuals etkinliğinden bir bakışta ayırt etmek için genellikle yeterlidir. Grup yalnızca gerçekten bir takvim gömüldüğünde görünür.

## Bitenler

**Biten gizlensin** (Ayarlar → Dönem), bugüne ait bir etkinliği bitiş saati geçince karttan kaldırır. 14 ile 15 arasındaki bir randevu saat 15'te gider; başlangıcı olup bitişi olmayan bir etkinlik ise başladığı anda. Satır kendiliğinden kaybolur: kart, başka bir şeyin onu yeniden çizmesini beklemek yerine o dakika için bir zamanlayıcı kurar; böylece açık bırakılan bir kontrol paneli güncel kalır.

Yalnızca günün bir saati olan etkinlikler etkilenir – bir [harici takvimin](#harici-takvimler) randevuları ve **Saat** verilmiş bir Annuals etkinliği. Tüm gün süren bir etkinlik her zamanki gibi gün bitene kadar kalır; başka bir gündeki her şey de öyle. [Takvim gezinmesi](../card-navigation/#takvim-gezinmesi) ile ekranda bir dönem varken, geçmiş günleriyle birlikte bütün dönem her iki durumda da gösterilir.

Baştan açıktır. Kapalıyken bugünün etkinlikleri gece yarısına kadar kalır.
