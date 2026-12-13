---
title: "Özel durumlar"
description: "Artık yıllar ve vefat etmiş kişilerin günleri."
---

## Artık yıllar

Entegrasyon, sonraki yıl dönümüne kalan gün sayısını hesaplarken artık yılları (29 Şubat) dikkate alır.

Doğum gününüz 29 Şubat ise doğru hesaplanır ve 1 Mart'a kaymaz — bunun yerine artık olmayan yıllarda 28 Şubat'a düşer.

Somut olarak:
- Artık yıl (örn. 2028): etkinlik tam 29 Şubat'a düşer.
- Artık olmayan yıl (2025, 2026, 2027, 2029, …): etkinlik 28 Şubat'a düşer.

Bu bilinçli bir tasarım kararıdır: her yıl bir tekrarı garanti eder (yalnızca dört yılda bir değil) ve `occurrence_number` (örn. "30 yaşına giriyor") yine doğru sayar; çünkü kesin günden bağımsız olarak yalnızca hedef yıl - doğum yılı şeklinde hesaplanır.

## Vefat etmiş kişilerin günleri

Bir doğum günü çoğu kez kişi aramızdan ayrıldıktan sonra da korunur – birinin "bugün 90 yaşına girdiğini" duymak için değil, o günü anmak için. Yıllık etkinlik formunda bunun için doğum günlerinde, isim günlerinde, evcil hayvan doğum günlerinde ve evlilik yıl dönümlerinde bir **Vefat etti** anahtarı vardır. Etkinlik eklerken anahtar tür ne olursa olsun gösterilir, çünkü tür aynı formda seçilir ve bir form bir alanı başka bir alanın değerine göre gizleyemez; diğer türlerde yok sayılır ve form bunu söyler. Düzenlerken tür bellidir ve anahtar yalnızca bu dördünde bulunur. Etkinlik, yılı ve tekrar numarasıyla birlikte kalır ve üç şey değişir:

- Sensör `deceased: true` taşır; böylece bir şablon veya otomasyon, kimsenin adını anmadan böyle bir günü ayırt edebilir – `selectattr('attributes.deceased', 'equalto', false)` hayatta olanları tutar.
- `reminder_message` değeri, *Bugün* / *7 gün sonra* yerine sunucunun dilinde *Bugün olacaktı* / *7 gün sonra olacaktı* olur – birlikte gelen hatırlatma taslağının bildiriminde yazan da budur.
- Kart, Timeline cümlesini *Anna: 90. doğum günü bugün olacaktı* şeklinde kurar ve satır varsayılan olarak soluktur; Düzen → Genel altındaki **Vefat edenlerin etkinlikleri** bunu soluk, gizli veya diğer etkinlikler gibi çizilecek şekilde ayarlar. VIP ve Important filtrelerinin yanındaki **Yalnızca vefat edenler** kartı bu günlere daraltır – anma günleri için ayrı bir kart.

İşaret hiçbir zaman bir ölüm yıl dönümü girişinden tahmin edilmez: ölüm günü çoğu kez bilinmez ve bir ad kimlik değildir. CSV içe ve dışa aktarımı onu `deceased` sütunu olarak taşır.

![Timeline düzeninde kart: eksenin üzerindeki cümle Matthew: 95. doğum günü yarın olacaktı; alttaki listede o ve Cooper'ın 5. evcil hayvan doğum günü diğer etkinliklerin arasında soluk, ikisi de olacaktı diye yazılmış](../../../assets/docs/annuals-card-deceased.png)
