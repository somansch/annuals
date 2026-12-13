---
title: "CSS değişkenleri"
description: "Tüm Annuals kartlarına tek seferde tema uygulama."
---

Kart düzenleyicisinin ayarlayabildiği her renk, yazı tipi boyutu ve yazı tipi stili aynı zamanda bir CSS özel özelliğidir; yedek zinciri Home Assistant'ın kendi tema değişkenlerinde biter. Yani:

- Kart düzenleyicisinde bir alanı **boş** bırakmak, sabit bir değer yerine **temanızdan** (veya herhangi bir özel CSS'ten) devralmasını sağlar.
- Onu düzenleyicide ayarlamak, kart başına diğer her ayar gibi o tek kart için temayı geçersiz kılar.

Tüm Annuals kartlarına tek seferde tema uygulamak için bunları bir temanın `styles` bölümünde ya da `annuals-card` öğesini hedefleyen `card-mod`/özel CSS ile genel olarak ayarlayın.

**Adlandırma.** Her değişken `--annuals-<scope>-<element>-<property>` biçimindedir:

| Bölüm | Değerler |
| --- | --- |
| **scope** (kapsam) | `card` (bütün olarak kart), `row` (bir Liste satırındaki her şey), `timeline` (Timeline düzeninin kendi öğeleri), `status` (iki düzenin paylaştığı dört renk) |
| **element** (öğe) | alanın açık yazılmış kendi adı – `full-name-type-name`, `day-separator-label`, `vip-badge` |
| **property** (özellik) | `color`, `background-color`, `size`, `weight`, `style`, `transform`, `decoration`, `spacing`, `width`, `image`, `opacity`, `repeat` |

## Başvuru

Bir satır bir yazı tipinin özelliklerini birlikte listelediğinde (`-size` / `-weight` / …), her biri kendi başına bir değişkendir, örn. `--annuals-row-name-size` ve `--annuals-row-name-weight`.

**Sürüm** sütunu şöyle okunur: **3.0.0** – tam bu ad 3.0.0'dan beri çalışır; **3.0.0 · yeniden adlandırıldı** – değişken o zaman farklı bir adla vardı, [3.0.0'dan geçiş](#300dan-geçiş) altındaki tablolara bakın; **3.1.0** – yeni, önceden ayarlanacak bir şey yoktu. İki sürüm gösteren bir satırın farklı zamanlarda gelen iki yarısı vardır ve dikkatle okunması gerekenler rozet satırlarıdır.

### Kart

| Değişken | Etkilediği | Yedek değer | Sürüm |
| --- | --- | --- | --- |
| `--annuals-card-title-color` | Kart başlığının metin rengi | devralınır | 3.0.0 |
| `--annuals-card-title-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` | Kart başlığının yazı tipi | `1.2em` / normal | 3.0.0 · yeniden adlandırıldı |
| `--annuals-card-no-events-color` | ["Etkinlik yok" satırı](../card/) | `--secondary-text-color` | 3.1.0 |
| `--annuals-card-no-events-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` | O satırın yazı tipi | devralınır / normal | 3.1.0 |
| `--annuals-card-background-color` / `-image` / `-size` / `-repeat` / `-opacity` | Kart arka planı | saydam / yok | 3.0.0 · yeniden adlandırıldı |
| `--annuals-card-nav-label-color` | [Takvim gezinmesi](../card-navigation/#takvim-gezinmesi) çubuğundaki dönem | `--primary-text-color` | 3.3.0 |
| `--annuals-card-nav-label-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` | O dönemin yazı tipi | `12px` / `500` | 3.3.0 |
| `--annuals-card-nav-button-color` / `-background-color` | Çubuğun okları, mod düğmeleri ve takvim düğmesi | `--secondary-text-color` / `--secondary-background-color` | 3.3.0 |
| `--annuals-card-nav-button-height` | Çubuktaki her düğmenin yüksekliği ve en küçük genişliği | `26px` | 3.3.0 |
| `--annuals-card-nav-button-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` | Gün, Hafta, Ay ve Yıl düğmelerindeki harf | `11px` / `500` | 3.3.0 |
| `--annuals-card-nav-active-color` / `-background-color` | Seçili mod ve seçicisi odaktayken takvim düğmesi | `--text-primary-color` / `--primary-color` | 3.3.0 |
| `--annuals-card-add-button-color` / `--annuals-card-edit-button-color` / `--annuals-card-delete-button-color` | Başlığın yanındaki **+** ve satırdaki kalem ile çöp kutusu ([Karttan ekleme, düzenleme ve silme](../card-navigation/#karttan-ekleme-düzenleme-ve-silme)) | `--secondary-text-color` | 3.3.0 |
| `--annuals-card-add-button-hover-color` / `--annuals-card-edit-button-hover-color` / `--annuals-card-delete-button-hover-color` | Aynı üçü, imleç veya klavye üzerlerindeyken | `--primary-color`, çöp kutusu için `--error-color` | 3.3.0 |
| `--annuals-card-add-button-size` / `--annuals-card-edit-button-size` / `--annuals-card-delete-button-size` | Bu üçünün genişliği ve yüksekliği; işaret onları izler | **+** için `28px`, satırdaki ikisi için `26px` (kompakt veya minimalde `22px`, zaman çizelgesinin listesinde `18px`) | 3.3.0 |
| `--annuals-card-search-color` / `-background-color` / `-size` | [Arama alanı](../card-navigation/#arama-alanı) | `--primary-text-color` / `--secondary-background-color` / `12px` | 3.3.0 |

### Durum – iki düzenin paylaştığı

| Değişken | Etkilediği | Yedek değer | Sürüm |
| --- | --- | --- | --- |
| `--annuals-status-accent-color` | Özel durumu olmayan etkinlikler | `--primary-text-color` | 3.0.0 · yeniden adlandırıldı |
| `--annuals-status-today-color` | Bugünün etkinlikleri | `--error-color` | 3.0.0 · yeniden adlandırıldı |
| `--annuals-status-soon-color` | "Yakında" eşiği içindeki etkinlikler | `--warning-color` | 3.0.0 · yeniden adlandırıldı |
| `--annuals-status-past-color` | Geçmiş etkinlikler | `--secondary-text-color` | 3.1.0 |

### Satır – Liste düzeni

| Değişken | Etkilediği | Yedek değer | Sürüm |
| --- | --- | --- | --- |
| `--annuals-row-icon-color` | Her satır simgesi için tek bir sabit renk | satırın kendi durum rengi | 3.1.0 |
| `--annuals-row-name-color` + yazı tipi | [Ad sütunu](../card-list/#satır-sütunları) | devralınır / normal | 3.0.0 · yeniden adlandırıldı |
| `--annuals-row-last-name-color` + yazı tipi | Soyad sütunu | devralınır / normal | 3.0.0 · yeniden adlandırıldı |
| `--annuals-row-full-name-color` + yazı tipi | Tam ad sütunu | devralınır / normal | 3.0.0 · yeniden adlandırıldı |
| `--annuals-row-type-color` + yazı tipi | Tür sütunu | devralınır / normal | 3.0.0 · yeniden adlandırıldı |
| `--annuals-row-info-name-color` / `--annuals-row-info-type-color` + yazı tipleri | **Ad + tür** içindeki iki satır | devralınır / normal | 3.1.0 |
| `--annuals-row-full-name-type-name-color` / `--annuals-row-full-name-type-type-color` + yazı tipleri | **Tam ad + tür** içindeki iki satır | devralınır / normal | 3.1.0 |
| `--annuals-row-badge-color` / `--annuals-row-badge-background-color` + yazı tipi | Tekrar numarası rozeti, metin ve hap | devralınır / `rgba(128, 128, 128, 0.25)` | 3.0.0 · yeniden adlandırıldı |
| `--annuals-row-when-color` + yazı tipi | Geri sayım sütunu | devralınır / normal | 3.0.0 · yeniden adlandırıldı |
| `--annuals-row-date-color` + yazı tipi | [Tarih sütunu](../card-settings/#tarih-biçimi) | devralınır / normal | 3.0.0 · yeniden adlandırıldı |
| `--annuals-row-custom-text-color` + yazı tipi | [Özel metin sütunu](../card-list/#satır-sütunları) | devralınır / normal | 3.0.0 · yeniden adlandırıldı |
| `--annuals-row-date-block-weekday-color` / `-day-` / `-month-` + yazı tipleri | [Tarih bloğu](../card-list/#satır-sütunları) sütununun üç satırı | ikincil / birincil / ikincil metin rengi | 3.1.0 |
| `--annuals-row-accent-bar-color` / `-width` | [Vurgu çubuğu](../card-list/#satır-sütunları) sütunu | satırın kendi rengi / `3px` | 3.1.0 |
| `--annuals-row-calendar-color` + yazı tipi | Bir [harici takvim etkinliğinin](../card-settings/#harici-takvimler) kendi alanları için ortak yedek değer | `--secondary-text-color` | 3.0.0 · yeniden adlandırıldı |
| `--annuals-row-calendar-time-color` / `-location-` / `-description-` + yazı tipleri | Bu üç alan, her biri ayrı ayrı | `--annuals-row-calendar-color` | 3.1.0 |
| `--annuals-row-highlight-past-color` / `-today-` / `-soon-` | Durum başına satır tonu | `--secondary-text-color` / ilgili durum rengi | 3.0.0 · yeniden adlandırıldı |
| `--annuals-row-vip-badge-color` / `-background-color` | VIP rozeti – yıldız ve arkasındaki daire | beyaz / `--error-color` | 3.1.0 / 3.0.0 |
| `--annuals-row-important-badge-color` / `-background-color` | Important rozeti – işaret ve daire | beyaz / `--annuals-status-soon-color` | 3.1.0 / 3.0.0 |
| `--annuals-row-todo-badge-color` / `-background-color` | [Yapılacak](../card-settings/#yapılacaklar) raptiyesi – işaret ve daire | `--error-color` / saydam | 3.0.0 / 3.1.0 |
| `--annuals-row-day-separator-color` / `-width` / `-style` | [Gün ayırıcısı](../card-list/#gün-hafta-ve-ay-ayırıcıları) çizgisi | `--primary-text-color` / `1px` / noktalı | 3.1.0 |
| `--annuals-row-week-separator-…` / `--annuals-row-month-separator-…` | Aynı üçü, ölçek başına | kesikli / düz | 3.1.0 |
| `--annuals-row-day-separator-label-color` / `-background-color` + yazı tipi | O çizginin [etiketi](../card-list/#gün-hafta-ve-ay-ayırıcıları) ve zemini | `--primary-text-color` / kartın arka planı / `0.75em` | 3.1.0 |
| `--annuals-row-week-separator-label-…` / `--annuals-row-month-separator-label-…` | Aynısı, ölçek başına | yukarıdaki gibi | 3.1.0 |

Üç değişken daha bir temadan okunmak yerine kart tarafından her satıra yazılır ve yalnızca bir `card-mod` kuralı onları okuyabilsin diye listelenir: `--annuals-row-resolved-icon-color`, `--annuals-row-resolved-bar-color` ve `--annuals-row-resolved-text-color`, o satırın [bütün zincirden](../card-design/#satır-renkleri) sonra gerçekte aldığı değeri tutar. Onları bir temadan ayarlamanın etkisi yoktur.

### Timeline

| Değişken | Etkilediği | Yedek değer | Sürüm |
| --- | --- | --- | --- |
| `--annuals-timeline-header-color` + yazı tipi | Başlık cümlesi | devralınır / normal | 3.0.0 |
| `--annuals-timeline-tooltip-color` + yazı tipi | Bir noktanın ipucu | `--secondary-text-color` / normal | 3.0.0 |
| `--annuals-timeline-list-color` + yazı tipi | Genişletilebilir Ayrıntılar listesi | devralınır / normal | 3.0.0 |
| `--annuals-timeline-button-color` + yazı tipi | Ayrıntılar / Daha fazla düğmesi | `--secondary-text-color` / normal | 3.0.0 |
| `--annuals-timeline-line-color` / `-width` / `-style` | Yatay eksen | `--divider-color` / `4px` / düz | 3.0.0 |
| `--annuals-timeline-divider-color` / `-width` / `-style` | Geçmiş ile gelecek arasındaki dikey ayırıcı | `--divider-color` / `4px` / düz | 3.0.0 |
| `--annuals-timeline-vip-badge-color` / `--annuals-timeline-important-badge-color` / `--annuals-timeline-todo-badge-color` | VIP yıldızı / Important işareti / [yapılacak](../card-settings/#yapılacaklar) raptiyesi; noktalarda, başlıkta ve Ayrıntılar listesinde | `--error-color` / `--annuals-status-soon-color` / `--error-color` | 3.0.0 · yeniden adlandırıldı |

## 3.0.0'dan geçiş

Her değişken adlandırma düzenine taşındı; bu yüzden 3.0.0'a göre yazılmış bir temadaki Annuals adlarının güncellenmesi gerekir. Bir kartın kendi yapılandırmasında hiçbir şey değişmedi ve hiçbir kart farklı görünmüyor – yalnızca bir temanın veya `card-mod` kuralının hedeflediği adlar değişti. Durumunuz şöyle:

| | |
| --- | --- |
| **83 ad değişmedi** | her `--annuals-row-<field>-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing`, ayrıca `--annuals-card-title-color` ve dört Timeline metin ve çizgi değişkeni. Yapılacak bir şey yok. |
| **40 ad değişti** | aşağıda listelenmiştir. |
| **125 ad yeni** | [başvuru](#başvuru) bölümünde *3.1.0* olarak işaretlenmiştir. |

> **İkisinin yalnızca yazımı değil, anlamı da değişti.** 3.0.0'da `--annuals-vip-badge-color` ve `--annuals-important-badge-color` rozetin arkasındaki **daireyi** boyuyordu ve üzerindeki simge her zaman beyazdı. 3.1.0'da iki yarı ayrıdır ve içinde `background` olmayan ad **simgedir**. Bu yüzden bu ikisi `--annuals-row-vip-badge-background-color` ve `--annuals-row-important-badge-background-color` olmalıdır – ortadaki **background** kelimesine dikkat edin. Yalnızca `row` kapsamını eklemek, siz fark etmeden diğer yarıyı boyamanıza yol açardı. Yapılacak rozeti etkilenmez: onun `-color` değişkeni her zaman simge anlamına geliyordu ve hâlâ öyledir.

**40 yeniden adlandırmanın tümü**

**Durum renkleri bir `status` kapsamı kazanır**

| 3.0.0 | 3.1.0 |
| --- | --- |
| `--annuals-accent-color` | `--annuals-status-accent-color` |
| `--annuals-soon-color` | `--annuals-status-soon-color` |
| `--annuals-today-color` | `--annuals-status-today-color` |

**Kartın kendi başlığı ve arka planı bir `card` kapsamı kazanır**

| 3.0.0 | 3.1.0 |
| --- | --- |
| `--annuals-bg-color` | `--annuals-card-background-color` |
| `--annuals-bg-image` | `--annuals-card-background-image` |
| `--annuals-bg-opacity` | `--annuals-card-background-opacity` |
| `--annuals-bg-repeat` | `--annuals-card-background-repeat` |
| `--annuals-bg-size` | `--annuals-card-background-size` |
| `--annuals-title-decoration` | `--annuals-card-title-decoration` |
| `--annuals-title-size` | `--annuals-card-title-size` |
| `--annuals-title-spacing` | `--annuals-card-title-spacing` |
| `--annuals-title-style` | `--annuals-card-title-style` |
| `--annuals-title-transform` | `--annuals-card-title-transform` |
| `--annuals-title-weight` | `--annuals-card-title-weight` |

**Satır alanları, yazı tipi özelliklerinin zaten sahip olduğu `row` kapsamını kazanır**

| 3.0.0 | 3.1.0 |
| --- | --- |
| `--annuals-badge-bg-color` | `--annuals-row-badge-background-color` |
| `--annuals-badge-color` | `--annuals-row-badge-color` |
| `--annuals-calendar-color` | `--annuals-row-calendar-color` |
| `--annuals-date-color` | `--annuals-row-date-color` |
| `--annuals-full-name-color` | `--annuals-row-full-name-color` |
| `--annuals-highlight-past-color` | `--annuals-row-highlight-past-color` |
| `--annuals-highlight-soon-color` | `--annuals-row-highlight-soon-color` |
| `--annuals-highlight-today-color` | `--annuals-row-highlight-today-color` |
| `--annuals-last-name-color` | `--annuals-row-last-name-color` |
| `--annuals-name-color` | `--annuals-row-name-color` |
| `--annuals-row-template` | `--annuals-row-grid-template` |
| `--annuals-row-text-decoration` | `--annuals-row-custom-text-decoration` |
| `--annuals-row-text-size` | `--annuals-row-custom-text-size` |
| `--annuals-row-text-spacing` | `--annuals-row-custom-text-spacing` |
| `--annuals-row-text-style` | `--annuals-row-custom-text-style` |
| `--annuals-row-text-transform` | `--annuals-row-custom-text-transform` |
| `--annuals-row-text-weight` | `--annuals-row-custom-text-weight` |
| `--annuals-text-color` | `--annuals-row-custom-text-color` |
| `--annuals-type-color` | `--annuals-row-type-color` |
| `--annuals-when-color` | `--annuals-row-when-color` |

**Timeline'ın rozetleri, diğer her timeline değişkeni gibi düzeni başa alır**

| 3.0.0 | 3.1.0 |
| --- | --- |
| `--annuals-important-badge-timeline-color` | `--annuals-timeline-important-badge-color` |
| `--annuals-todo-badge-timeline-color` | `--annuals-timeline-todo-badge-color` |
| `--annuals-vip-badge-timeline-color` | `--annuals-timeline-vip-badge-color` |

**Bir rozetin iki yarısı artık boyadıklarına göre adlandırılır**

| 3.0.0 | 3.1.0 |
| --- | --- |
| `--annuals-important-badge-color` | `--annuals-row-important-badge-background-color` |
| `--annuals-todo-badge-color` | `--annuals-row-todo-badge-color` |
| `--annuals-vip-badge-color` | `--annuals-row-vip-badge-background-color` |
