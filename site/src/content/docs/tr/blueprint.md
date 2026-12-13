---
title: "Hatırlatma taslağı"
description: "Hiç YAML yazmadan, önceden hatırlatma."
---

Kullanıma hazır bir otomasyon [taslağı](https://github.com/somansch/annuals/blob/main/blueprints/automation/annuals/annual_reminders.yaml), sık rastlanan "bana önceden hatırlat" durumunu kendiniz hiç YAML yazmadan karşılar:

[![Home Assistant örneğinizi açın ve belirli bir taslakla önceden doldurulmuş taslak içe aktarma iletişim kutusunu gösterin.](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fraw.githubusercontent.com%2Fsomansch%2Fannuals%2Fmain%2Fblueprints%2Fautomation%2Fannuals%2Fannual_reminders.yaml)

- Elle seçilmiş bir etkinlik listesini ya da seçilen bir veya daha fazla türün her etkinliğini (örn. tüm doğum günleri ve evlilik yıl dönümleri) **seçin** – varlıkları tek tek listelemeye veya yeni bir etkinlik eklediğinizde otomasyonu güncellemeye gerek yoktur.
- VIP ve/veya Important'a göre **filtreleyin**; her biri bağımsız olarak "olmalı" (Must be) veya "olmamalı" (Must NOT be) şeklinde ayarlanır – ikisi de etkinken birlikte mi eşleşmeleri gerektiğini (AND) yoksa birinin yeterli mi olduğunu (OR) seçin.
- **Çok günlü etkinlikler (Multi-day events)**: bitiş tarihi olan tek seferlik bir etkinlikte (bir tatil gezisi, bir konferans) başladığı güne, bittiği güne veya ikisine birden geri sayın – her biri aynı "kaç gün önce" eşiklerini kullanır. Bitiş hatırlatması kendi yapılacak öğesini alır; böylece "bavulları hazırla" öğesini tamamlamak eve dönüş hatırlatmasını yutmaz.
- Tatilleri **kategoriye** (Resmi, Okul, Banka, …) ve **çok günlü bir tatilin hangi bölümünün** hatırlatabileceğine – başlangıç, bitiş veya tek tek günler – göre **filtreleyin (Holiday filters)**. Filtrenin geçerli olmadığı her şey ondan geçer; böylece *Tatilin başlangıcı* ile *Resmi + Okul*, her resmi tatili hatırlatır, okul tatillerini ise kırk beş günün hepsinde değil yalnızca başladıkları gün hatırlatır. İkisi de yalnızca daraltan filtrelerdir ve VIP/Important AND-OR mantığının dışında kalır.
- Tek seferde **birden çok ön süre**, örn. bir hafta önce, bir gün önce ve o gün için `7,1,0` – her biri tek seferlik bir bildirimdir, tekrarlanan bir ısrar değil.
- **İstediğiniz yerde bildirim alın**; her biri kendi katlanabilir bölümüdür – serbestçe birleştirin:
  - **Mobil uygulama bildirimi (Mobile App Notify)**: Companion App üzerinden bir veya daha fazla cihaza anlık bildirim; her birinde dokunulabilir bir "Done" düğmesi ve etkinlikte varsa kişinin fotoğrafı ([Etkinlik ekleme](../events/) altındaki **Kişi** alanına bakın).
  - **Bildirimler (Notifications)**: Home Assistant'ın kendi bildirim zilinde gösterin ve/veya bir Markdown/Varlık kartı için bir kontrol paneli durum yardımcısını (`input_text`) güncel tutun.
  - **Sesli anons (Text-to-Speech Announcement)**: hatırlatmayı herhangi bir TTS motoruyla bir veya daha fazla medya oynatıcıda seslendirin – aynı gün zamanı gelen birkaç hatırlatma, hiç üst üste binmeden art arda duyurulur.
  - **Özel eylemler (Custom Actions)**: normal eylem düzenleyicisiyle başka her şey – e-posta/SMTP, WhatsApp/Telegram/Signal/ntfy, ne isterseniz.
- **Özelleştirilebilir metin**: bildirim başlığı ve iletisi, düzenleyebileceğiniz şablonlardır; etkinliğin adı, türü, tekrar numarası, kalan gün ve daha fazlası için değişkenler içerir – etkinlik türü ve geri sayım ifadesi (`{{ ev_type }}`, `{{ reminder_message }}`) Home Assistant'ta ayarlı dile önceden çevrilmiş olarak gelir.
- **İsteğe bağlı yapılacaklar listesi takibi (To-do Tracking)**: zamanı gelen her hatırlatma, metni olarak oluşturulan bildirim başlığını kullanarak seçtiğiniz bir yapılacaklar listesinde öğe olur – son tarih/saat ve açıklama etkinliğin kendi tarihinden ve bildirim iletisinden otomatik olarak ayarlanır; doldurulacak ek bir şey yoktur. Onu tamamlamak (listeden, mobil bildirimin "Done" düğmesiyle ya da doğrudan [kontrol paneli kartından](../card-settings/#yapılacaklar)) hatırlatmayı kalıcı olarak kapatır: işaretlendikten sonra o etkinlik yukarıdaki her kanal tarafından da atlanır ve sonraki bir ön süre veya elle yeniden çalıştırma tarafından yeniden oluşturulmaz.

Her seçeneğin tüm ayrıntıları için taslağın kendi alan açıklamalarına bakın (ondan bir otomasyon oluştururken görünürler).
