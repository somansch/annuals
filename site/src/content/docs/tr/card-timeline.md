---
title: "Timeline"
description: "Yatay bir eksen olarak etkinlikler."
---

**Düzen stili** (Düzen → Genel), bütün kartı klasik satır listesinden **Timeline** düzenine geçirir: görünen her etkinlik için bir nokta içeren (bugüne ne kadar yakın olduğuna göre boyutlandırılıp yerleştirilmiş) kompakt bir yatay eksen, en yakın/en son gün için bir başlık cümlesi ve tüm kronolojik listeyi genişleten bir "Ayrıntılar" anahtarı. Tam bir satır listesinin sığmadığı, Bölümler görünümündeki dar bir sütun için kullanışlıdır.

![Timeline düzeni, daraltılmış](../../../assets/docs/annuals-card-timeline-example-1.png)

**Ayrıntılar**'a dokunmak aynı ekseni, en eskiden en uzaktakine tüm kronolojik listeye genişletir:

![Timeline düzeni, genişletilmiş Ayrıntılar listesi](../../../assets/docs/annuals-card-timeline-example-2.png)

- **Başlık** (Düzen → Timeline): varsayılan olarak başlık, hemen sonraki (veya en son) güne denk gelen her etkinlik için bir cümle gösterir; sınır yoktur ve sonraki günlerden hiçbir şey alınmaz. **Gün başına maks. etkinlik**, aynı güne denk gelen etkinliklerin kaç başlık satırı oluşturacağını sınırlar – o gün için sınırı aşan her şey yine de eksende kendi noktasını alır, yalnızca başlık satırı olmaz. **Her zaman N yaklaşan göster**, gerektiğinde hemen sonraki günün ötesindeki günleri de alarak her zaman toplamda en az o kadar başlık satırı gösterir (her biri yine yukarıdaki sınıra tabidir). İkisi de isteğe bağlıdır; özgün, sınırsız tek günlük davranış için boş bırakın.
- **Seçenekler** (Düzen → Timeline): **Tam adı göster**, düzenin ad kullandığı her yerde – başlıkta, bir noktanın ipucunda ve genişletilebilir listede – yalnızca ad yerine her etkinliğin tam adını (ad + soyad) gösterir. **Tatil son ekini göster**, içe aktarılan ülkeyi (+ alt bölgeyi) bir tatilin adının ardına ekler, örn. "Pioneer Day (US-UT)". **Tarihi göster**, kısa takvim tarihini en sona parantez içinde ekler, örn. "...3 gün sonra (6 Ağu)" – etkinliğin kendi gününde eklenmez, çünkü cümle orada zaten "...bugün" ile biter. **Konumu göster** / **Saati göster** / **Açıklamayı göster**, [gömülü bir harici takvim etkinliğinin](../card-settings/#harici-takvimler) kendi konumunu/saat aralığını/açıklamasını aynı sondaki paranteze ekler – ayrıntılar için oraya bakın; **Saati göster**, [tek seferlik bir etkinliğin kendi saatini](../one-time/#günün-bir-saati) de gösterir. **Geri sayıma tıklayınca tarih** (varsayılan olarak kapalı), yalnızca cümlenin sonundaki geri sayımı dokunulabilir yapar ve "...2 gün sonra" ile "...3 Ağu 2026 Pzt" arasında geçiş yapar – başlıkta, bir noktanın ipucunda ve genişletilmiş listede, her biri kendi durumuyla. **Tarihi göster**'in aksine bu, etkinliğin kendi gününde de çalışır; çünkü "'bugün' hangi gün?" tam da öğrenmek için dokunacağınız şeydir.
- **"Daha fazla" düğmesi** (Düzen → Timeline): "Ayrıntılar"ın yanındaki alt bilgi düğmesi, ayarlanabilir kendi eylemini çalıştırır – genellikle tam Liste düzenini kullanan bir kontrol panelini gösteren bir Gezinme eylemi – ve "Hiçbir şey" olarak bırakıldığı sürece tamamen gizlidir.
- **Tasarım** sekmesi (Düzen → Tasarım), bu düzenin kendi öğelerini yalnızca Timeline etkin düzen stiliyken listeler. **Başlık**, **İpucu**, **Liste (Ayrıntılar)** ve **Ayrıntılar / Daha fazla düğmesi** birer renk ve yazı tipi alır. **Zaman çizelgesi çizgisi** ve **Ayırıcı çizgi** birer kalınlık, stil (düz, kesikli veya noktalı) ve renk alır – ikincisi, geçmiş ve gelecek etkinlikler arasındaki sınırı işaretleyen dikey çizgi içindir ve yalnızca geçmiş etkinlikler görünür olduğunda çizilir. Bunların altında [Satırları etkinlik türüne göre tasarla](../card-design/#satır-renkleri), yerleşik varsayılan paletin yerine her türün eksendeki, başlıktaki ve listedeki nokta ve simge rengini yönetir.

VIP, Important ve [yapılacak](../card-settings/#yapılacaklar) rozetlerinin her biri, Liste düzenininkinden bağımsız, Timeline'a özgü kendi rozet rengini alır (Düzen → Vurgulama); çünkü iki düzen onları farklı çizer: burada bir VIP yıldızı noktanın kendisinin yerine geçer, bir Important ünlem işareti hemen soluna, bir yapılacak raptiyesi ise hemen sağına yerleşir – Liste'de ise satır simgesinde bir köşe rozeti vardır. Her biri tam olarak bir düzeni renklendirdiği için yalnızca etkin düzenin renk alanı gösterilir.

Yukarıdaki her şey – etkinlik türü başına nokta renkleri, başlık/ipucu/liste yazı tipleri ve renkleri, simgeler – klasik Liste düzeni kadar özelleştirilebilir:

![Özel yazı tipleri, renkler ve etkinlik türü renkleriyle Timeline düzeni](/annuals/docs/annuals-card-timeline-example-3.gif)
