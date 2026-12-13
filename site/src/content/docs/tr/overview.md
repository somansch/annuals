---
title: "Genel bakış"
description: "Annuals'ın ne yaptığı ve ne işe yaradığı."
---

![Aynı etkinliklerin yan yana altı görünümü: arama alanıyla liste, Timeline, tek satırlık Kompakt kart, Minimal satır, izlediği yapılacaklar ve takvim gezinme çubuğunun her gün için bir tarih bloğunun üzerinde durduğu Ajanda](../../../assets/docs/annuals-card-summary.png)

Doğum günlerini, tatilleri, yıl dönümlerini ve diğer yıllık tarihleri takip etmek genellikle ya bakmayı hatırlamanız gereken ayrı bir uygulama ya da yalnızca "Anna'nın doğum günü" diyen, bunun bu yıl 30. doğum günü olduğunu söylemeyen bir takvim girişi demektir. Annuals bunu Home Assistant'a taşır; böylece kontrol panelinizde görünebilir, mevcut bildirim otomasyonlarınızı besleyebilir ve her yıl elle kayıt tutmanıza gerek kalmadan "X'e kaç gün var ve bu kaçıncısı" sorusunu yanıtlayabilir.

## Ne işe yarar

- **Bir doğum gününü veya yıl dönümünü bir daha asla kaçırmayın** – mevcut bildirim düzeninizle (mobil uygulama, Alexa, TTS, elinizde ne varsa) ya da bunu sizin için YAML olmadan kuran, birlikte gelen [hatırlatma taslağıyla](blueprint/) o günün sabahında bir bildirim veya bir dönüm noktasından bir hafta önce bir ön uyarı alın.
- **Kaçıncısı olduğunu bir bakışta görün** – yalnızca "Anna'nın doğum günü" yerine "Anna 30 yaşına giriyor"; bir kez girdiğiniz yıldan otomatik olarak hesaplanır.
- **Doğum günlerinden fazlasını takip edin** – tatiller, isim günleri, evlilik yıl dönümleri, ölüm yıl dönümleri, evcil hayvan doğum günleri, iş yıl dönümleri veya özel herhangi bir şey; her birinin kendi simgesi ve toplu takvimi vardır.
- **Bütün bir ülkenin resmi tatillerini** birkaç tıklamayla içe aktarın, kategorilere ayrılmış olarak (resmi, banka, okul tatilleri, dini, ...) – ve tam olarak istediklerinizi seçin.
- **Borsanın ne zaman kapalı olduğunu bilin** – New York, Londra, Frankfurt, Tokyo veya başka bir piyasanın kapalı olduğu ya da erken kapandığı günleri, kendi takvimi olan [borsa günleri](stock-exchange/) olarak içe aktarın: *New York Stock Exchange 13:00 itibarıyla kapalı*, Thanksgiving'in ertesi günü için.
- **En önemlileri öne çıkarın** – yakın aileyi **VIP** olarak işaretleyin, böylece hep göze çarpsınlar; yuvarlak sayılı dönüm noktalarının (18., 30., 50., ...) ise kendilerini otomatik olarak **Important** işaretlemesine izin verin; hem birlikte gelen kontrol paneli kartında hem de kendi otomasyonlarınızda.
- **Bütün bir kişi listesini tek seferde getirin** – girişleri tek tek eklemek yerine CSV, ICS takvimi veya vCard içe aktarımıyla.
- **Tekrarlanmayacak tek bir tarihe geri sayın** – ayırtılmış bir tatil, bir randevu, bir teslimat tarihi – geçtikten sonraki gün kendini otomatik olarak temizleyen bir **tek seferlik etkinlikle**.
- **Nelerin hâlâ yapılacağını görün** – karta yapılacaklar listelerinizi gösterin; açık öğesi olan her etkinlik, simgesinde bir raptiye rozeti alır ve öğeyi tamamlamak için ona tıklayabilirsiniz ([Yapılacaklar](card-settings/#yapılacaklar)).
- **Her şeyi tek yerde görün** – mevcut Home Assistant takvimlerinizi (Google, CalDAV, Yerel Takvim, ...) aynı kontrol paneli kartında Annuals'ın kendi etkinliklerinin yanına gömün; satır listesi, tek satırlık kompakt bir cümle veya yatay bir zaman çizelgesi olarak.

## Nasıl çalışır

Annuals her yıl tekrarlanan etkinlikleri – doğum günleri, tatiller, yıl dönümleri, isim günleri, evlilik yıl dönümleri, ölüm yıl dönümleri veya özel herhangi bir şey – takip eder ve her biri için sonraki tekrarına kaç gün kaldığını ve bunun kaçıncı tekrar olacağını (örn. birinin 30. doğum günü) bildirir.

Her etkinlik kendi yapılandırma girişidir; Home Assistant'ın "yardımcı" tarzı entegrasyonlarda (Generic Thermostat, Threshold, Derivative, ...) kullandığı düzenin aynısı. Böylece belirli bir etkinliği sonradan bulup düzenlemek için bu entegrasyonun içinde özel bir seçici gerekmez – **Ayarlar → Cihazlar ve hizmetler** bölümünde zaten bir arama kutusu vardır ve bir girişte **Yapılandır**'a tıklamak, yalnızca o etkinliğin formunu önceden doldurulmuş ve düzenlemeye hazır olarak açar.

**Sorularınız veya geri bildiriminiz mi var, ya da başkalarının onunla neler yaptığını mı görmek istiyorsunuz?** [Home Assistant Community konusundaki](https://community.home-assistant.io/t/annuals-more-than-just-a-birthday-tracker/1017120) tartışmaya katılın.
