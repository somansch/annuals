---
title: "Renkler ve animasyonlar"
description: "Öğe, etkinlik türü ve durum başına renkler ve simge animasyonları."
---

## Satır renkleri

Başlangıçta bir satırın rengi etkinliğinin ne kadar yakın olduğunu söyler: sıradan satırlar **Vurgu** rengini, bugünün satırları **Bugün**, önümüzdeki birkaç gün ise **Yakında** rengini alır. Aşağıdaki her şey, her adımın öncekini geçersiz kıldığı bir zincirdir; böylece istediğiniz kadar ilerleyip durabilirsiniz:

1. **Kartın kendi varsayılanları** – dokunulmamış bir kartın çizildiği hal.
2. **Tasarım** – satırdaki her öğenin rengi (Düzen → Tasarım): Simge bloğu, Vurgu çubuğu, ad, tür, geri sayım vb. Burada ayarlandığında her satır için geçerlidir.
3. **Etkinlik türleri** – **Satırları etkinlik türüne göre tasarla** (Düzen → Tasarım) seçeneğini açın; her tür kendi satırları için Tasarım'ı geçersiz kılar.
4. **Etkinlik durumu** – **Geçmiş etkinlikler**, **Bugün** ve **Yakında** blokları (Düzen → Vurgulama), o durumdaki satırlar için ikisini de geçersiz kılar.

**Satırları etkinlik türüne göre tasarla**, her etkinlik türüne – ve ortak bir türe değil kendi takvimine ait olan her [gömülü takvime](../card-settings/#harici-takvimler) – adını taşıyan satıra katlanmış kendi bloğunu verir. Liste düzeninde her blok, her biri kendi anahtarının arkasında dört ayar taşır – bloğun başında yer alan **Simge**, **Vurgu çubuğu** ve **Tüm satır**; her biri neyi boyadığını söyleyen bir **i** ile ve her biri kendi renk satırını hemen altında getirerek – böylece blok gerçekten kullandıklarınız kadar kısa kalır:

| Ayar | Boyadığı |
| --- | --- |
| **Tüm satır rengi** | satırın metnini, simgesini ve vurgu çubuğunu birlikte |
| **Vurgu çubuğu rengi** | yalnızca [Vurgu çubuğu](../card-list/#satır-sütunları) sütununu – o sütun kullanılırken listelenir |
| **Simge rengi** | yalnızca satırın baştaki simgesini |
| **Simge animasyonu** | o türün simgeleri – Nabız, Zıplama, Sallanma, Dönme veya Yanıp sönme |

Timeline düzeninde renklendirilecek satır ve boyanacak çubuk yoktur; bu yüzden blokları **Girdi metni rengi** (başlık cümlesi ve etkinliğin Ayrıntılar listesindeki satırı), **Simge rengi** (nokta ve başlık ile Ayrıntılar listesindeki işaretler) ve aynı **Simge animasyonu** ayarını taşır.

Her renk alanı varsayılan olarak boştur ve "bu türün kendi rengi" – Timeline'ın noktalarını çizdiği renk – anlamına gelir; her alanın renk örneği o rengi önizler; böylece dokunulmamış bir satır nasıl çizileceğini zaten gösterir. Gömülü her takvim, Home Assistant'ın o takvim varlığı için kendi sakladığı renkle başlar; böylece iki takvim, hiçbir şey yapılandırılmadan birbirinden ayırt edilir.

**Etkinlik durumu** (Düzen → Vurgulama) son sözdür. Üç blok – **Geçmiş etkinlikler**, **Bugün**, **Yakında** – her biri bir **Arka plan rengi** (tüm satır boyunca bir ton), bir **Tüm metin rengi**, bir **Vurgu çubuğu rengi**, bir **Simge rengi** ve bir **Simge animasyonu** ile. Son dördünün her biri düz bir açma/kapama anahtarı taşır: kapalıyken ayar katlanır ve satır, ondan önce ne geçerliyse onu alır – *Satırları etkinlik türüne göre tasarla* açıksa etkinlik türünün rengi, değilse Tasarım varsayılanı. Bugün ve Yakında, renkleri geçersiz kılınmış olarak başlar; onları öne çıkaran budur; Geçmiş hiçbir şeyi geçersiz kılmaz ve hiçbir durum animasyonla başlamaz, çünkü her animasyon *Yok* ile başlar ve hiçbir şeyi değiştirmeyen açık bir alan yalnızca yolda duran bir satırdır. Timeline, *Arka plan rengi* ve *Vurgu çubuğu rengi* dışında aynı blokları alır – onda ikisi de yoktur.

## Simge animasyonları

Bir simge döngüsel bir animasyon taşıyabilir – **Nabız**, **Zıplama**, **Sallanma**, **Dönme** veya **Yanıp sönme** – ve renklerin izlediği zincirin aynısını izler; böylece bütün kart için bir tane ayarlayıp önemli olduğu yerde geçersiz kılabilirsiniz:

1. **Düzen → Tasarım → Simge → Animasyon**, karttaki her simge için tek bir animasyon ayarlar.
2. Her **etkinlik türü**, [Satırları etkinlik türüne göre tasarla](#satır-renkleri) altındaki kendi *Simge animasyonu* satırında bunu geçersiz kılabilir – her [gömülü takvim](../card-settings/#harici-takvimler) de aynı satırda.
3. Her **etkinlik durumu**, Düzen → Vurgulama altındaki kendi *Simge animasyonu* satırında ikisini de geçersiz kılabilir.

Üçü de hem Liste hem Timeline düzeninde geçerlidir. Her adım *Yok* ile başlar; yani siz isteyene kadar hiçbir şey hareket etmez – bugünün veya yaklaşan etkinliklerin bir bakışta öne çıkması için kullanışlıdır:

![Yaklaşan bir tatilde nabız gibi atan simge animasyonu](/annuals/docs/holiday_small_animated.gif)

## Örnek

Kartın çizdiği her şey düzenleyicisinde öğe öğe ayarlanabilir: bir satırın adının, türünün, rozetinin, tarihinin ve simgesinin renkleri, yazı tipi boyutları ve kalın/italik/altı çizili/büyük harf stilleri, geçmiş, bugün ve yakında için tonlar, kartın kendi arka planı, bir satırın hangi sütunlardan ve hangi sırayla oluştuğu ve aynısı Timeline, Ajanda ve minimal satır için de. YAML yok, card-mod yok, CSS yok – ve bir kartın ayarlamadığı şey Home Assistant temanızı izler; böylece dokunulmamış bir kart kendiliğinden uyum sağlar.

![Tamamen düzenleyicide yeniden biçimlendirilmiş beş görünüm – bir liste, bir ajanda, minimal bir satır, bir Timeline ve Kompakt bir satır, her biri kendi renkleri, yazı tipleri, rozetleri ve vurgularıyla – etkinlik simgeleri hareketli](/annuals/docs/annuals-card-presets-custom.gif)

Beş görünüm, aynı etkinlikler, veriler dışında ortak hiçbir şey yok. Kart kart yerine bütün bir kontrol panelini tek seferde giydirmek için bu ayarların her biri aynı zamanda bir [CSS değişkenidir](../card-css/).
