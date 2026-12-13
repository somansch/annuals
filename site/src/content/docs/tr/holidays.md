---
title: "Resmi tatiller"
description: "Bir ülkenin tatillerini, okul tatillerini ve adlarını kendi dilinizde içe aktarma."
---

**Ayarlar → Cihazlar ve hizmetler → Annuals** altında **"Annuals Ayarları" merkez girişini** bulun, **Yapılandır**'a tıklayın ve **"Etkinlikleri içe aktar" → "Tatiller"** seçin. Annuals, tatil adları için **250'den fazla ülke ve bölgeyi ve 150'den fazla dili** kapsayan [`holidays`](https://pypi.org/project/holidays/) Python kütüphanesini kullanır – bu zaten entegrasyonun bir bağımlılığıdır, ayrı bir indirme değildir; böylece çoğu ülkenin tatilleri doğrudan kullanılabilir. Seçici bunlardan, Home Assistant'ın kendi ülke seçicisinin tanıdığı 249 tanesini sunar – Birleşik Krallık, kütüphanenin `UK` takma adı yerine `GB` (ISO kodu) olarak görünür; Kosova ise iki harfli resmi bir kodu hiç olmadığı için kullanılamaz.

Sihirbaz üç adımdan oluşur:

1. **Ülke** – `holidays` kütüphanesinin desteklediği tam listeden seçin.
2. **O ülke için neyin içe aktarılacağı** – beş seçim:
   - **Hangi tarih**: her tatilin **gerçek tarihi**, uygulamada **kaydırılmış tarihi** ya da ayrı etkinlikler olarak ikisi. Varsayılan olarak yalnızca gerçek tarih. Birçok ülke, hafta sonuna denk gelen bir tatili yakın bir iş gününe kaydırır – cumartesiye denk gelen bir ABD federal tatili önceki cuma günü uygulanır.
   - **Çok günlü bir tatilin hangi bölümleri**, bunlara sahip ülkeler için – aşağıdaki [Okul tatilleri](#okul-tatilleri-ve-diğer-çok-günlü-tatiller) bölümüne bakın.
   - **Eyaletler/iller**: yalnızca ulusal tatiller için boş bırakın; bazılarını seçmek o bölgelerin kendi tatillerini ekler.
   - `public`, `bank`, `school` veya `catholic` gibi **Kategoriler**. Hangilerinin sunulduğu tamamen o ülkenin tatil verilerinin ne sağladığına bağlıdır – aşağıdaki tabloya bakın.
   - Tatil adları için **Dil**; bu da ülkeye bağlıdır.

   Bazı kategoriler yalnızca bazı bölgelerde vardır – Hindistan'ın *İsteğe bağlı (kadınlar)* kategorisi yalnızca Himachal Pradesh'e aittir, Almanya'nın okul tatilleri eyaletlere göredir. Bu bölgelerden biri olmadan seçildiğinde adım, hiçbir şey içe aktarmadan devam etmek yerine bunu söyler ve bu kategoriye sahip bölgelerin adlarını verir.
3. **Hangi tatiller** – bu seçimlerin ürettiği her tatil, sonraki tarihiyle (`Thanksgiving Day - 26.11.2026`), geliş sırasına göre ve her biri için bir onay kutusuyla. Yalnızca işaretlenenler içe aktarılır. Birkaç kategori seçildiğinde her tatilin kategorisi parantez içinde ardından gelir. Annuals'ta zaten olan bir tatilin işaretini kaldırmak onu olduğu gibi bırakır; kaldırma için **Etkinlikleri kaldır → Tatiller** vardır.

Bütün ülkenin kutladığı bir tatil, o ülkenin kaç bölgesini içe aktarırsanız aktarın, bölgesiz olarak **bir kez** saklanır; yalnızca bir bölgenin kendine ait tatilleri bölge başına tutulur. Yani California ve Utah'ı içe aktarmak size tek bir Thanksgiving, ayrıca California için Cesar Chavez Day ve Utah için Pioneer Day verir.

| Kategori | Anlamı |
|---|---|
| Resmi tatil | Yasayla belirlenmiş ulusal tatiller |
| Banka tatili | Özellikle banka tatilleri |
| Kamu kurumları | Kamu/idari daireler kapalı |
| Okul tatili | Okul tatilleri (çok günlü, örn. yaz tatili – [Okul tatilleri](#okul-tatilleri-ve-diğer-çok-günlü-tatiller) bölümüne bakın) |
| İsteğe bağlı | İsteğe bağlı/takdire bağlı tatiller |
| İsteğe bağlı (kadınlar) | Yalnızca kadın çalışanlar için isteğe bağlı tatiller (Hindistan: Himachal Pradesh – Raksha Bandhan, Karwa Chouth, Bhai Duj) |
| Gayriresmi | Kutlanan ama yasal zorunluluğu olmayan |
| Fiili | Resmi bir yasal statüsü olmadan ülke genelinde uygulanan (örn. İsviçre, İsveç) |
| Yarım gün | Yarım günlük tatil |
| Silahlı kuvvetler | Orduya özgü özel günler |
| İş günü | Bir tatilin yakınında olmasına rağmen çalışma günü (telafi günü) |
| Katolik / Hristiyan / Protestan / Ortodoks / Yahudi / İslami / Hindu / Sabii / Ezidi | Dini özel günler |
| Arnavut / Ermeni / Boşnak / Roman / Sırp / Türk / Ulah | Etnik/azınlık topluluklarının özel günleri (çoğunlukla Kuzey Makedonya'nın çok etnikli takvimi) |

Belirli bir ülke için hangi kategorilerin sunulduğu tamamen o ülkenin `holidays` kütüphanesindeki verilerinin ne sağladığına bağlıdır – çoğu yalnızca Resmi tatil (ve belki Banka tatili/Okul tatili) sunar; yukarıdaki etnik ve azınlıklara özgü olanlar nadir, ülkeye özgü istisnalardır.

Sihirbazı sonradan aynı ülke (ve alt bölge) için yeniden çalıştırmak, kopya oluşturmak yerine zaten orada olan işaretli etkinlikleri günceller. Ülkenin o zamandan beri eklediği bir tatil listede işaretsiz görünür – eklemek için işaretleyin. Sonuç hangisinin hangisi olduğunu söyler, örn. `16 holiday event(s) queued for US (7 new, 9 updated)`. Bir tatil, büyük/küçük harf yok sayılarak kütüphanenin kendi varsayılan dilindeki adıyla eşleştirilir – bu kütüphane arada bir bir adın yalnızca büyük harflerini değiştirir, başka hiçbir şeyini değil (on Hollanda resmi tatilinden beşi iki sürüm arasında böyle değişti); bu da eskiden yeniden içe aktarmanın her birinin ikinci bir kopyasını eklemesine yol açıyordu. Böyle bir çift zaten varsa, v3.2.0'a güncellemeden sonraki ilk başlangıç büyük harfli yazımı korur, yazdığınız tatil adlarını ona taşır ve diğerini kaldırır; ikisini de günlükte adıyla belirtir.

**Birkaç kategoriyi birden seçmek**, aynı tarihi kapsadıklarında **her zaman tatil başına tek bir giriş üretmiştir** – kütüphane yasal bir tatili hem *public* hem *government* altında, çoğu kez her birinde farklı bir adla tutar. v3.2.0'dan beri bu, kategoriler art arda içe aktarıldığında ve zaten içe aktarılmış kategoriler arasında da geçerlidir: **public kazanır**. Resmi bir tatil, tarihinde başka ne varsa onun yerine geçer; başka bir kategorinin içe aktarımı, o tarihi zaten kapsayan bir şey olduğunda atlanır; public olmayan iki kategori arasında ise önce içe aktarılan kalır. Çok günlü okul tatilleri bunun dışındadır; bir tatilin gerçek tarihli girişinden bilerek ayrı olan *(observed)* girişi de öyle.

## Okul tatilleri ve diğer çok günlü tatiller

![İki Alman eyaletinin okul tatillerinin başlangıcını ve bitişini, ayrıca çok günlü bir tatil gezisinin başlangıcını ve bitişini listeleyen bir kart](../../../assets/docs/annuals-card-holiday-school-and-vacation.png)

Çoğu tatil tek gündür. Okul tatilleri öyle değildir ve içe aktarma onları oldukları gibi, bütün tatiller olarak ele alır. Ne alacağınıza, herhangi bir birleşimde, üç onay kutusu karar verir:

| Seçenek | Oluşturduğu | Varsayılan |
|---|---|---|
| **Tatilin ilk gününü içe aktar** | `Summer Break (start)` | Açık |
| **Tatilin son gününü içe aktar** | `Summer Break (end)` | Kapalı |
| **Tatilin her gününü içe aktar** | `Summer Break (day 1)` … `(day 45)`, her biri bir etkinlik | Kapalı |

Bu son ekler Home Assistant'ın kendi diline çevrilir – Almanca bir sunucu `(Beginn)`, `(Ende)`, `(Tag 3)` yazar. İfade, giriş oluşturulduğunda sabitlenir; bu yüzden sunucu dilini sonradan değiştirmek zaten var olan etkinliklerin adını değiştirmez.

Seçenekler yalnızca tatil verileri gerçekten böyle tatiller içeren ülkelerde görünür – uygulamada **Okul tatili** kategorisi olan bir avuç ülkede. Diğer her şey eskisi gibi içe aktarılır.

**İlk ve son gün verilerden alınmaz, hesaplanır.** Bir okul takvimi yalnızca okul günlerini listeler: Bavyera'nın 2026 sonbahar tatili 2 Kasım Pazartesi – 6 Kasım Cuma olarak listelenir. Ama okul önceki cuma dağılır ve sonraki pazartesi yeniden başlar; yani tatil gerçekte 31 Ekim Cumartesi'den 8 Kasım Pazar'a kadar sürer – içe aktarılan da budur. İlk gün, hafta sonu ve bitişik resmi tatiller geriye doğru sayılarak, son gün aynı şekilde ileriye doğru sayılarak bulunur. Hafta sonunun cumartesi ve pazar olduğu varsayılmaz, ülkenin kendisinden alınır; böylece İsrail'in cuma/cumartesi hafta sonu da doğru tarihleri üretir. Bir tatilin yanındaki resmi tatil de içine alınır: Ascension Day'den sonraki tek cuma olarak listelenen bir Berlin tatili perşembeden pazara kadar içe aktarılır, çünkü perşembe Ascension Day'dir.

**Bir ad birkaç tatili kapsayabilir.** Bavyera hem şubat tatilini hem Paskalya tatilini `Oster-/Frühjahrsferien` olarak tutar; her Alman eyaleti bir Noel tatilinin sonunu ve sonrakinin başını `Weihnachtsferien` olarak tutar. Bu yüzden tatiller adla değil, ardışık gün dizileri olarak bulunur ve yılbaşını aşan bir tatil 1 Ocak'ta bölünmek yerine tek tatil olarak kalır. Tatilin *içindeki* bir resmi tatil de onu bölmez, okul günü olmadığı için listede yer almasa bile – Baden-Württemberg'in Paskalya tatilinin ortasında Good Friday, bir hafta sonu ve Easter Monday vardır. Yalnızca aradaki sıradan bir iş günü onu iki tatil yapar.

**Birleşik adlar ayrılır.** İki tatilin ortak bir bileşik adı paylaştığı yerde her tatil kendi adını alır: `Oster-/Frühjahrsferien`, `Osterferien` ve `Frühjahrsferien` olur; İngilizcede `Easter/Spring Break`, `Easter Break` ve `Spring Break` olur. Hangi yarının hangi tatile ait olduğuna, yarıların yazılış sırası değil, tatilin gerçekten içerdiği resmi tatiller karar verir – Bavyera önce Paskalya'yı yazar ama Paskalya tatili *sonraki* tatilidir, şubat tatili ise ilkbahar tatilidir. Hiç resmi tatil içermeyen bir tatil, hiçbir yerde bir resmi tatile dayanmayan yarıyı alır; Bavyera'nın şubat tatilinin ve Hamburg'un mart tatilinin ikisinin de `Frühjahrsferien` olarak çıkması bundandır. Bir dil bileşik adı tersten kurduğunda – Ukraynaca ve Tayca ortak kelimeyi öne koyup sonunu eğik çizgiyle böler – ad yanlış bölünmek yerine bütün bırakılır. Bu yolla birbirinden ayırt edilemeyen tatiller birleşik adı `(2)`, `(3)` şeklinde numaralanarak korur.

Yukarıdaki ekran görüntüsü bunların hepsini aynı anda gösteren tek bir karttır – Bavyera ve Baden-Württemberg'in **ilk gün** ve **son gün** işaretlenerek içe aktarılan okul tatilleri, ayrıca çok günlü bir tatil gezisi ([Birkaç güne yayılan etkinlikler](../one-time/#birkaç-güne-yayılan-etkinlikler)) ve *Vacation* satırında, ayırt edilecek bir şey olmadığı için son ek taşımayan sıradan, tek günlük bir tek seferlik etkinlik. İki ayrıntı anılmaya değer:

- **İki eyalet, gerçekten ayrıldıkları yerde ayrılır.** Sonbahar tatilleri bir hafta arayla (24 Ekim ve 31 Ekim), Noel tatilleri bir gün arayla (23 Aralık ve 24 Aralık) başlar; bu yüzden bunlar ayrı satırlar olarak kalır. Ama iki Noel tatili de aynı pazar günü *biter* ve *Birden çok ülkenin paylaştığı tatilleri birleştir* açıkken bu tek satır iki yeri de listeler: `DE (Baden-Württemberg) · DE (Bayern)`. Birleştirme tatil başına değil, tatilin bölümü başına yapılır.
- **Her tarih hesaplanmıştır, hiçbiri listeden gelmez.** 24 Ekim Cumartesi, 31 Ekim Cumartesi, 1 Kasım Pazar, 8 Kasım Pazar – hepsi hafta sonu günleridir, hiçbiri okul günü değildir, hiçbiri tatil veritabanında yer almaz. Bunlar okulun gerçekten dağıldığı ve yeniden başladığı günlerdir.

> **Not:** Okul tatillerini daha eski bir sürümle içe aktardıysanız aynı ülkeyi ve bölgeyi yeniden içe aktarın: bu girişler yerinde güncellenir ve listelenen ilk okul gününden okulun gerçekten dağıldığı güne taşınır. Hiçbir şey çoğaltılmaz ve önceden kaldırılması gereken bir şey yoktur.

## Kendi dilinizde tatil adları

İçe aktarılan her tatil, içe aktarıldığı adı korur. `holidays` kütüphanesinde dilinize çeviri olmadığında – ya da yalnızca başka bir ifade istediğinizde – o tatil için **Yapılandır**'a tıklayın ve **Ad ve çeviriler**'i seçin: bir dil seçin, adı yazın, hepsi bu. İçe aktarılan ad da düzenlenebilir; böylece `Assumption Day`, `Assumption of Mary` olabilir.

Bir borsa gününde orada iki alan vardır, her ifade için biri: piyasanın durumu olan **Ad** (`European Central Bank closed`), seçtiğiniz dilde Annuals'ın onu nasıl ifade ettiğiyle önceden doldurulmuş; ve denk geldiği tatil olan **Neden** (`New Year's Day`). Kart, yazdığınız yerde her birini izleyicinin dilinde gösterir.

Bu adlar, etkinlik dışa aktarımından ayrı, kendi CSV'leriyle dışarı ve içeri taşınır: **Yapılandır → Tatil çevirileri**. İçinde yalnızca gerçekten ad verdiğiniz tatiller yer alır. Sütunları `country,subdivision,category,holiday_key,observed,language,name,status` şeklindedir – bir borsa gününde `name` nedeni, `status` kendi adıdır; bir tatilde `status` boş kalır. `status` eklenmeden önceki bir dosya eskisi gibi içe aktarılır.

Birkaç ülkenin aynı tatile ait sürümlerine aynı adı vermek, kartın onları tek bir satırda birleştirmesini de sağlar – [Birkaç yerden tatiller](../card-settings/#birkaç-yerden-tatiller) bölümüne bakın.
