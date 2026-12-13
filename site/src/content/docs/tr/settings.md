---
title: "Annuals Ayarları"
description: "Dönüm noktaları, yapılacaklar listeleri, içe ve dışa aktarma ve kaldırma, tek bir yerde."
---

Etkinlikler genelinde çalışan birkaç araç – dönüm noktası eşikleri, yapılacaklar listesi eşleştirmesi, toplu içe/dışa aktarma, tatil adı çevirileri ve toplu kaldırma – tek bir etkinlikten ayrı olarak tek bir yerdedir: [ilk ayarlar](../setup/) sırasında oluşturulan **"Annuals Ayarları" merkez girişi**. Onu **Ayarlar → Cihazlar ve hizmetler → Annuals** altında bulun ve **Yapılandır**'a tıklayın:

![Annuals Ayarları merkez menüsü](../../../assets/docs/annuals-settings-summary.png)

## Annual Ayarları (otomatik dönüm noktaları)

Elle ayarlanan **VIP Annual** işaretinin ([Etkinlik ekleme](../events/)) ötesinde, Annuals bir etkinliği yaklaşan tekrar numarasına göre otomatik olarak **Important** işaretleyebilir – örn. 18., 30. veya 50. doğum günü ya da 25. evlilik yıl dönümü. Bu, her etkinlik türü için **Annuals Ayarları → Yapılandır → Annual Ayarları** altında düzenlenebilen bir dönüm noktası numaraları listesinden hesaplanır.

Her etkinlik türü, makul kültürel varsayılanlarla önceden doldurulmuş, virgülle ayrılmış kendi tekrar numarası listesini alır (örn. doğum günleri için `18,21,30,40,50,60,65,70,75,80,85,90,95,100`) – yuvarlak sayılar ve geleneksel "özel" doğum günleri, iş yıl dönümleri için 5 yıllık adımlar vb. Dönüm noktalarını değiştirmek için bir alanı düzenleyin ya da o tür için "Important" algılamasını devre dışı bırakmak üzere tamamen temizleyin. İsim günü ve Özel etkinliklerin kültürel bir geleneği yoktur; bu yüzden kendi listenizi ayarlamadığınız sürece varsayılan olarak boştur (asla otomatik olarak "Important" olmazlar).

Hem `vip` hem `important`, sensör öznitelikleri olarak sunulur ([Oluşturulan varlıklar](../entities/) bölümüne bakın) ve ikisi de [özel kontrol paneli kartının](../card/) filtrelerini ve rozetlerini besler – VIP, tek bir etkinlik üzerindeki elle konmuş, kalıcı bir işarettir; Important ise otomatiktir ve yalnızca bir dönüm noktasına ulaşılan yılda doğrudur.

Aynı form bir **Yapılacaklar listeleri** alanıyla biter; hâlâ açık öğeleri bir etkinliği işaretlemesi gereken `todo.*` listelerini seçer. Her etkinlik sensörü o zaman bir `todo` özniteliği taşır ([Oluşturulan varlıklar](../entities/) bölümüne bakın) – en az bir açık öğe onunla eşleştiği sürece `true`, aksi halde `false` – böylece bir şablon, otomasyon veya başka herhangi bir kart, Annuals kartından geçmeden "bu etkinlikte hâlâ yapılacak bir şey var" bilgisine tepki verebilir. Bir öğe, [kontrol paneli kartının](../card-settings/#yapılacaklar) eşleştirdiği gibi eşleştirilir: önce son tarihine, sonra kendi metninin etkinliği anıp anmadığına göre (tam ad, ad, tür, tekrar numarası); iki etkinliğe aynı ölçüde uyan bir öğe eşleştirilmeden bırakılır. Öznitelik, seçilen listelerden biri değiştiğinde ve gece yarısından sonra her etkinliğin sonraki tarihi ilerlediğinde yeniden güncellenir; kapatmak için alanı boş bırakın, `todo` o zaman her yerde yalnızca `false` olur.

Bu alan, kontrol paneli kartının kendi **Yapılacaklar** seçeneğinden bilerek ayrıdır: bu, sunucu tarafındadır ve sensörü okuyan her şey tarafından paylaşılır; kartınki ise kart başınadır ve öğeleri tamamlamayı sunabilmek için ihtiyaç duyduğu öğelerin kendisini de karta verir. Genellikle aynı listelere ayarlanırlar ama hiçbiri diğerini gerektirmez.

## Etkinlikleri içe aktar

![Etkinlikleri içe aktarma kaynağı seçicisi](../../../assets/docs/annuals-settings-import.png)

İçe aktarılacak bir kaynak seçin – etkinlikleri tek tek eklemek yerine bütün bir kişi listesini, takvimi veya bir ülkenin tatillerini bir kerede getirmek için kullanışlıdır:

- **[CSV](../import-csv/)** – düz bir hesap tablosu dosyası, etkinlik başına bir satır.
- **[ICS takvimi](../import-calendar/#ics-takvimi)** – dışa aktarılmış bir "Doğum günleri" takvimi.
- **[vCard](../import-calendar/#vcard-vcf-dosyası)** – dışa aktarılmış bir kişi kartı; ya doğum günleri ya da kişideki diğer her tarih (yıl dönümleri, ...).
- **[Tatiller](../holidays/)** – bütün bir ülkenin (ve isteğe bağlı olarak eyaletin/ilin) resmi tatilleri.
- **[Borsalar](../stock-exchange/)** – bir borsanın kapalı olduğu ve erken kapandığı günler.

## Etkinlikleri CSV olarak dışa aktar

Eklediğiniz ya da bir CSV, ICS veya vCard dosyasından içe aktardığınız her etkinliğin, değişmeden yeniden içe aktarılmaya veya yedek olarak saklanmaya hazır bir CSV'sini oluşturur – [Etkinlikleri dışa aktarma](../export/) bölümüne bakın.

## Etkinlikleri kaldır

Yalnızca belirli bir kaynağın gerçekten oluşturduğu etkinlikleri kaldırır – **ICS ile içe aktarılan**, **vCard ile içe aktarılan**, **Tatiller** veya **Borsalar** – elle eklenen etkinliklere, CSV ile içe aktarılan etkinliklere veya başka bir kaynaktan gelen etkinliklere dokunmadan. Her içe aktarmanın kendi sayfası, kendi kaldırma seçeneğini bağlamında açıklar. Tatiller ülke/bölge bazında gruplar halinde, birkaçı birden veya hepsi tek seferde kaldırılabilir.

## Tüm Annuals verilerini sil

Her etkinlik girişini, paylaşılan takvimleri ve merkezin kendisini – bütün entegrasyonu ve oluşturduğu her şeyi – kalıcı olarak kaldırır. Herhangi bir şey silinmeden önce bir uyarı ekranının onaylanmasını gerektirir; bu işlem geri alınamaz.
