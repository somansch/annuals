---
title: "Takvim veya kişi içe aktarma"
description: "Bir ICS takviminden veya vCard dosyasından etkinlik getirme."
---

## ICS takvimi

1. `.ics` dosyasını **yükleyin**. Yalnızca tüm gün süren girişler okunur; saatli (doğum günü tarzında olmayan) girişler otomatik olarak atlanır.
2. **Ayarlar** – üç tane, hepsi isteğe bağlı:
   - Soyadı önce yazan bir kaynak takvim için **tüm girişlerde ad ile soyadın yerini tek seferde değiştirme**.
   - **Her girişin başlangıç tarihi yerine açıklamasında bulunan yılı kullanma.** Dışa aktarılan birçok "Doğum günleri" takvimi her etkinliği sabit bir yer tutucu yıla ayarlar ve gerçek doğum yılını açıklamaya metin olarak gömer, örn. "born 1985". Bu seçenek orada makul bir yıl arar ve bulduğunda onu kullanır; aksi halde başlangıç tarihinin yılına döner.
   - İçe aktarılacak **Etkinlik türü** – varsayılan olarak Doğum günü.
3. **Gözden geçirme** – her giriş, büyük kişi listelerinde sayfa sayfa; önerilen ad/soyad bölünmesi (son boşluktan bölünür, örn. "Anna Maria Miller" → ad "Anna Maria", soyad "Miller") ve doğum gününün kendisi, hepsi önceden doldurulmuş ve düzenlenebilir; ayrıca istemediğiniz bir girişi dışarıda bırakmak için bir onay kutusu. En üstteki **Önceki sayfaya dön** alanı, zaten girilmiş hiçbir şeyi kaybetmeden önceki sayfaya ya da ilk sayfadan Ayarlar adımına döner. Bu sayfadaki alan etiketleri, dil ayarınızdan bağımsız olarak yalnızca İngilizce gösterilir.

Bir girişin gün/ayı ve adı zaten sahip olduğunuz (aynı türde) bir etkinlikle örtüşüyorsa, hemen gözden geçirme adımında olası kopya olarak işaretlenir ve mevcut girişin adı verilir – ikinci bir giriş eklemek yerine o mevcut girişi güncellemek için "yeni olarak oluştur" kutusunu işaretsiz bırakın ya da ikisini yan yana getirmek için işaretleyin.

CSV içe aktarımında olduğu gibi, bunu aynı takvim için sonradan yeniden çalıştırmak kopya oluşturmak yerine tam eşleşen girişleri yerinde günceller (tür + gün/ay + ad üzerinden) – ve gözden geçirme adımında gözden kaçan her şey, elle eklenen herhangi bir etkinlikte olduğu gibi, sonradan o girişin kendi **Yapılandır** düğmesiyle düzeltilebilir.

## vCard (.vcf) dosyası

**"Annuals Ayarları" merkez girişini** bulun, **Yapılandır**'a tıklayın ve **"Etkinlikleri içe aktar" → "vCard"** seçin – bu önce iki dal arasında bir seçim açar:

- **Doğum günlerini içe aktar** – sihirbaz ICS içe aktarımıyla aynıdır – yükleme, ardından ayarlar (ad ile soyadın yerini değiştirme, etkinlik türünü seçme), ardından düzenlenebilir ad/tarih, kopya algılama, "yeni olarak oluştur veya mevcut olanı güncelle" seçimi ve **Önceki sayfaya dön** alanıyla sayfalı gözden geçirme. Yalnızca doğum günü ayarlanmış kişiler okunur – diğer her şey atlanır.
- **Diğer tarihleri içe aktar (yıl dönümleri, ...)** – bir kişideki doğum günü *dışındaki* her tarihi okur: standart "Anniversary" alanı ile kişiler uygulamanızın kişi başına eklemenize izin verdiği özel etiketli tarihler (örn. "Anniversary", "Other" veya elle yazılmış bir etiket). Bunların hepsi aynı tür etkinlik olmadığından baştan seçilecek tek bir etkinlik türü yoktur – ayarlar adımı yalnızca ad değiştirme anahtarını sunar ve gözden geçirmede her giriş kendi etkinlik türü seçicisini alır; varsayılan, "Anniversary" etiketli her şey için Evlilik yıl dönümü, aksi halde Özel'dir (algılanan etiket her girişin yanında gösterilir, böylece yanlış bir tahmin kolayca fark edilip düzeltilir).

İki daldan herhangi birini aynı kişiler/tarihler için sonradan yeniden çalıştırmak, ICS/CSV içe aktarımında olduğu gibi tam eşleşen girişleri yerinde günceller.
