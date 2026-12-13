---
title: "Borsa günleri"
description: "Bir borsanın kapalı olduğu veya erken kapandığı günler."
---

Bir borsa, ülkenin resmi tatillerinde kapanmaz; kendi takvimini tutar. New York Stock Exchange, Columbus Day ve Veterans Day'de işlem yapar ama Good Friday'de kapalıdır; Thanksgiving'in ertesi günü ve Christmas Eve'de ise erken – saat 13:00'te – kapanır. Annuals bu günleri kendi etkinlik türü olan **Borsa** olarak içe aktarır: bunlar tatil değildir; bu yüzden kendi takvimlerini (`calendar.annuals_market`), kartın tür filtresinde kendi girişlerini ve kendi ifadelerini alırlar.

![Kartta borsa günleri: New York, Thanksgiving Day'de kapalı, ertesi gün ve Christmas Eve'de 13:00 itibarıyla kapalı; Sydney erken kapanıyor ve Londra Christmas Eve'de 12:30 itibarıyla kapalı; Avrupa Merkez Bankası Noel boyunca ve New Year's Day'de kapalı](../../../assets/docs/annuals-stock-exchange.png)

**"Etkinlikleri içe aktar" → "Borsalar"** seçin ve `holidays` kütüphanesinde takvimi bulunan piyasalardan birini belirleyin – New York, Nasdaq, Chicago, Toronto, Londra, Frankfurt, Zürih, Tokyo, Hong Kong, Sydney ve daha fazlası; adlarıyla ve piyasa kodlarıyla listelenir (`New York Stock Exchange (XNYS)`). Piyasada bir seçim varsa sonraki adım, hangi tür günlerin içe aktarılacağını ve adlarının dilini sorar. Yalnızca piyasanın bu yıl günü olan türler sunulur – Sydney hâlâ takassız günler listeler ama 2017'den beri hiç olmamıştır; bu yüzden yalnızca *Kapalı* ve *Kısaltılmış işlem* sunar:

| Tür | Anlamı |
|---|---|
| Kapalı | Piyasada işlem yapılmaz. |
| Kısaltılmış işlem | Piyasada işlem yapılır ama erken kapanır – verisi ne zaman olduğunu söyler, örn. `Christmas Eve (markets close at 1:00pm)`. |
| Takas yok | Piyasada işlem yapılır ama o gün hiçbir takas gerçekleşmez (Buenos Aires). |

Yalnızca tek gün türü ve tek dili olan bir piyasa – Avrupa Merkez Bankası'nın TARGET takvimi – bu adımı atlar. Son adım, tatillerdekiyle aynı listedir: sonraki tarihiyle her gün ve her biri için bir onay kutusu.

Her gün, piyasa için ne anlama geldiğine göre adlandırılır – `New York Stock Exchange closed`, `New York Stock Exchange closes at 1:00 PM`, verisinde saat olmayan yerde `Australian Securities Exchange closes early` – piyasa içe aktarılırken Home Assistant'ın çalıştığı dilde. Denk geldiği tatil onun **nedenidir** ve kartın tür yerinde gösterdiği de budur: *Thanksgiving Day*, *Christmas Eve*. Böylece kart yalnızca adı gösterse bile satır ne olduğunu söyler ve piyasanın günü hiçbir zaman yanındaki tatil gibi okunmaz. Bir tatilde ülkenin durduğu yerde piyasanın kodu durur (`XNYS`). Sensörler `sensor.annuals_market_<code>_<reason>` biçimindedir – `name` durum, `reason` tatildir, `category` `public`, `half_day` veya `restricted_settlement` olur ve `country` piyasa kodunu tutar – takvim ise bir günü `New York Stock Exchange closed (Thanksgiving Day)` olarak listeler. **Etkinlikleri kaldır → Borsalar** onları yeniden kaldırır; tek tek piyasalar halinde ya da hepsini birden.
