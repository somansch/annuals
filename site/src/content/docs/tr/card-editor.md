---
title: "Görsel düzenleyici"
description: "Düzenleyicinin nasıl yerleştirildiği ve neden yalnızca bir bölümünü gösterdiği."
---

![Annuals kartının görsel düzenleyicisi](../../../assets/docs/annuals-card-editor.png)

Düzenleyici iki panele ayrılmıştır. **Ayarlar**, kartın ne gösterdiğini içerir – **Genel** (başlık, dil, tarih biçimi), **Etkinlikler** (hangi türlerin dahil edileceği, tatiller, yapılacaklar, harici takvimler) ve **Dönem** (ilerideki günler, geçmiş günler, "yakında" eşiği). **Düzen**, nasıl göründüğünü içerir – **Genel** (liste veya zaman çizelgesi ve etkinlik filtreleri), **Liste görünümü** (satır sütunları, ayırıcılar, dokunma eylemleri), **Timeline**, **Tasarım** (öğe başına bir blok: rengi, yazı tipi, stili), **Vurgulama** (rozetler ve duruma göre renkler) ve **Kart Arka Planı**.

Bu çok sayıda ayar demektir ve hepsini birden listeleyen bir form kullanılamaz olurdu. Bu yüzden düzenleyici yalnızca kartınızın gerçekten kullanabildiklerini gösterir, başka hiçbir şeyi değil. **Tasarım** ve **Vurgulama** sekmelerinde her blok ayrıca tek bir satıra katlanır: sekme nelerin ayarlanabileceğini listeler ve bir satıra tıklamak onu açar – Tasarım'da bir öğenin rengi ve yazı tipi, aynı sekmenin daha aşağısında bir etkinlik türünün veya gömülü bir takvimin renkleri, Vurgulama'da bir rozetin simgesi ve renkleri ya da bir durumun kendi renkleri. Birini açmak öncekini kapatır. Böyle bir satırda duran anahtarlar anahtar olarak çalışmaya devam eder; yani bir rozet yine adını taşıyan satırdan açılır ve yerleştirilir. Bir denetim şu iki şeyden biri doğru olduğunda görünür:

- **Veri vardır.** Saat, Konum ve Açıklama ayarları bir [harici takvim](../card-settings/#harici-takvimler) gömülene kadar bekler; yapılacaklar filtresi ve rozeti bir [yapılacaklar listesini](../card-settings/#yapılacaklar) bekler; tatil ayarları, tatillerin seçili etkinlik türleri arasında olmasını bekler ve her etkinlik türü yalnızca o tür seçiliyken kendi bloğunu alır.
- **İşlev açıktır.** Bir renk alanı kendi anahtarı açıldığında görünür; Vurgu çubuğu'nun bloğu, o sütun satırda olduğunda görünür; Tarih bloğu'nun üç satırı Tarih bloğu sütunuyla görünür; yalnızca listeye ait her ayar Timeline düzeninde kaybolur ve tersi; kart liste düzenindeyken bütün Timeline paneli tek satırlık bir nota daralır.

İki kural, bunun hâlâ ihtiyaç duyduğunuz bir şeyi gizlemesini önler. **Gerçekten yapılandırdığınız her şey görünür kalır**, kaynağı ortadan kalksa bile – bir yapılacaklar listesini kaldırın; ayarladığınız yapılacaklar ayarları hâlâ oradadır, bir sonraki için hazır. Ayrıca bir [Özel metin sütunu](../card-list/#satır-sütunları) içindeki bir `{placeholder}`, o alanı kullanmak sayılır; böylece `{name} turns {occurrence}`, Ad ve Tekrar numarası girişlerini Tasarım'da listede tutar.

Her satırda ne yaptığını anlatan bir cümle içeren bir **"i"** vardır; böylece hiçbir şey yalnızca etiketten tahmin etmeye bağlı kalmaz.

## Ne nerede bulunur

| Düzenleyicideki yeri | Anlatıldığı yer |
| --- | --- |
| Ayarlar → **Genel** | Kart başlığı, [+ ile satırdaki kalem ve çöp kutusu](../card-navigation/#karttan-ekleme-düzenleme-ve-silme) için bir **Düğmeler** bölümü, ardından **Metin ve biçim**: ["etkinlik yok" satırı](../card/), [Tarih biçimi](../card-settings/#tarih-biçimi), Dil ve Geri sayım |
| Ayarlar → **Etkinlikler** | [Birkaç yerden tatiller](../card-settings/#birkaç-yerden-tatiller), [Yapılacaklar](../card-settings/#yapılacaklar), [Harici takvimler](../card-settings/#harici-takvimler) |
| Ayarlar → **Dönem** | [**Biten gizlensin**](../card-settings/#bitenler), ilerideki günler, geçmiş günler ve "yakında" eşiği – bir anahtar ve üç düz sayı alanı; [Takvim gezinmesi](../card-navigation/#takvim-gezinmesi) açıkken kartın açıldığı listeyi biçimlendirirler ve gezinerek ulaşılan bir dönem eşik dışında hepsini yok sayar |
| Düzen → **Genel** | Düzen anahtarı ve VIP / Important / açık yapılacaklar filtreleri |
| Düzen → **Liste görünümü** | [Takvim gezinmesi](../card-navigation/#takvim-gezinmesi), [Satır sütunları](../card-list/#satır-sütunları), [Gün, hafta ve ay ayırıcıları](../card-list/#gün-hafta-ve-ay-ayırıcıları), [Satıra tıklama/dokunma davranışı](../card-list/#satıra-tıklamadokunma-davranışı) ve [Kart boyutu](../card/#kart-boyutu) altındaki katlama ile *Minimal* |
| Düzen → **Timeline** | [Timeline düzeni](../card-timeline/) |
| Düzen → **Tasarım** ve **Vurgulama** | [Satır renkleri](../card-design/#satır-renkleri), [Simge animasyonları](../card-design/#simge-animasyonları) – ve bunlar üzerinden her öğenin kendi rengi ve yazı tipi, ayrıca [üç düğmenin boyutu, simgesi ve rengi](../card-navigation/#karttan-ekleme-düzenleme-ve-silme) için bir **Düğmeler** bloğu |
| Düzen → **Kart Arka Planı** | Bir renk, bir görsel, boyutlandırması ve opaklığı, hepsi tek bir anahtarın arkasında |
