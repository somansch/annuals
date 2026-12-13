---
title: "Kart"
description: "Kartı ekleme, dili, boyutu ve Home Assistant'ın kendi Takvim kartı."
---

Annuals kendi Lovelace kartını (`custom:annuals-card`) birlikte getirir. Kurulacak ayrı bir arayüz paketi yoktur: entegrasyonla birlikte gelir ve kendini otomatik olarak kaydeder.

Onu bir kontrol paneline olağan yoldan ekleyin – kart seçicide "Annuals Card" araması yapın – ya da **Varlığa göre** ekleyin. Orada bir Annuals etkinlik sensörü, Annuals'ın kendi takvimlerinden biri veya başka herhangi bir takvim seçtiğinizde kart, seçtiğinize göre zaten yapılandırılmış olarak önerilerin arasında sunulur.

Ondan sonraki her şey görsel düzenleyicide ayarlanır, YAML gerekmez: hangi etkinlik türlerinin gösterileceği, zaman penceresi, VIP ve Important filtreleri, satırdaki her öğenin görünümü, geçmiş, bugünkü ve yakındaki satırların nasıl göründüğü ve isteğe bağlı bir arka plan görseli veya rengi. Bir tatilin hem gerçek *hem de* kaydırılmış tarihini içe aktardıysanız **Kaydırılmış tarihi tercih et** (Ayarlar → Etkinlikler) çifti tek bir girişte toplar – "(observed)" son ekini atar ve kopyayı gizler.

Kartın kendi arayüz metni (sunucunuzun dil ayarını izleyen entegrasyon varlıkları/yapılandırma akışı değil) **kişisel profil dilinizi** – profil sayfanızdaki **Dil** ayarını (kenar çubuğunun altındaki adınıza tıklayın) – izler ve entegrasyonun geri kalanıyla aynı 18 dilde sunulur.

Bunu kart başına geçersiz kılmak için **Dil** (Ayarlar → Genel) ayarını bu 18 dil kodundan birine getirin: kart o zaman, kimin profili bakıyor olursa olsun, onu gören herkes için aynı okunur – duvara asılı bir tablet, ortak bir ev kontrol paneli ya da yalnızca belirli bir dilde istediğiniz bir kart için kullanışlıdır. Kartın kendi metnini ve tarih/saat biçimini birlikte kapsar; böylece ikisi hiçbir zaman farklı dillerde olmaz. **Otomatik** olarak bırakıldığında her izleyici eskisi gibi kendi dilini görmeye devam eder. Kart *düzenleyicisi* her zaman kendi profil dilinizde kalır; böylece bir kartı okumadığınız bir dile sabitlemek sizi asla içinden çıkamayacağınız bir formda bırakmaz. Bir dil mi eksik? Hemen alttaki **"Diliniz eksik mi?"** bağlantısı bunun için önceden doldurulmuş bir özellik isteği açar.

**Etkinlik yokken gösterilecek metin** (Ayarlar → Genel), kartın gösterecek bir şeyi olmadığında liste yerine yazdığı metindir. Boş bırakılırsa, kartın okunduğu dile çevrilmiş yerleşik ifade olarak kalır – boş bir **Kart başlığı**'nın varsayılanı koruması gibi. Kendi görünümü Düzen → **Tasarım** içinde, Kart başlığı'nın hemen altındaki bir blokta durur: diğer her öğe gibi bir renk, bir boyut ve dört stil anahtarı. İki düzen de aynı satıra döndüğü için blok, satır sütunlarını izlemek yerine her zaman listelenir.

Tek entegrasyon, aynı etkinlikleri okumanın altı yolu – Liste görünümü, Timeline, tek satırlık Kompakt kart, Minimal satır, izlediği yapılacaklar ve Ajanda tarzı bir liste:

![Aynı etkinliklerin yan yana altı görünümü: arama alanıyla liste, Timeline, tek satırlık Kompakt kart, Minimal satır, izlediği yapılacaklar ve takvim gezinme çubuğunun her gün için bir tarih bloğunun üzerinde durduğu Ajanda](../../../assets/docs/annuals-card-summary.png)

## Kart boyutu

**Bölümler** görünümündeki bir kart yeniden boyutlandırılabilir: düzenleyicisini açın, **Düzen** sekmesini seçin; bir kaydırıcı genişliği bölümün on ikide biri cinsinden, diğeri yüksekliği 56px'lik satırlar cinsinden ayarlar. Kart tam olarak kendisine verileni alır. Siz bir satır sayısı sabitleyene kadar yükseklik içeriği izler – **Otomatik yükseklik** – çünkü bu kart tam da budur: içindeki etkinlikler kadar uzun bir liste. Etkinliklerinden daha kısa sabitlendiğinde liste, sahip olduğu yüksekliğin içinde kayar.

Alt sınır **bir satır** ve Liste düzeninde **on iki sütundan altısıdır**: yaklaşık 240px'in altında satırlar kendi genişliklerini taşmaya başlar ve adlar, kart iki kat uzayana kadar alt satıra kayar. **Timeline** dört sütun ister; çok daha dar alanda da bütünlüğünü koruyan tek bir yatay eksendir.

![Beş etkinlikten sonra katlanmış, altında bir ok olan uzun bir liste kartı, bir Timeline kartı ve tek bir etkinlik gösteren bir satır yüksekliğinde bir kart](../../../assets/docs/annuals-card-flexible-sizing.png)

**Gerisini katla** (Düzen → **Liste görünümü**) yalnızca ilk birkaç etkinliği gösterir ve gerisini bir okun arkasına koyar; **Görünen etkinlikler** okun önünde kaç tane duracağını söyler – siz başka bir şey söylemedikçe üç. Gerisi, oka dokunulana kadar hiç oluşturulmaz; böylece katlamanın arkasındaki uzun bir listenin hiçbir maliyeti yoktur. Ok, listenin içinde değil altında durur ve liste altında kayarken yerinde kalır. Ona dokunmak bir görünümdür, ayar değildir: kontrol paneline asla yazılmaz; yani telefonunuzda bir kartı açmak onu herkes için açmaz. Yalnızca liste düzeninde – [Timeline](../card-timeline/) zaten eksenin altında kendi **Ayrıntılar** bölümüne sahiptir.

**Minimal (tek satır, dar kenarlar)** aynı sekmede *Kompakt*'ın hemen altında durur ve Kompakt açıkken sunulur. Kartın kendi kenarlarını 16px'ten 6px'e, satırın kendi boşluğunu 6px'ten 2px'e indirir; tek bir satırın bir ızgara satırı yüksekliğindeki karta sığmasını sağlayan budur – olağan kenarlar tek başına bunun yarısından fazlasını alır ve simgeli bir satır 56'nın 42px'ine ihtiyaç duyar. Satır, üst kenardan sarkmak yerine kalan yüksekliğin ortasına yerleştirilir. İki daraltma da **tek bir etkinlik** gösteren bir kart içindir: daha fazlasında gerisi eskisi gibi kesilir veya kaydırılması gerekir.

## Yerleşik Takvim kartı

Yerleşik bir takvim görünümü için `calendar.annuals_<type>` varlıklarından birini veya birkaçını gösteren bir **Takvim kartı** ekleyin:

![Tür başına takvimler](../../../assets/docs/calendars.png)

**Annuals'ın kendi `calendar.annuals_*` varlıkları diğer herhangi bir Home Assistant takvimi gibi çalışır** – onları yerleşik Takvim kartına veya takvim varlıklarını destekleyen başka bir özel karta koyun. **Ya da tersini yapın:** Annuals'ın kendi kontrol paneli kartını kullanın ve *mevcut* takvimlerinizi (Google, CalDAV, Yerel Takvim, ...) aynı kartta Annuals'ın etkinliklerinin yanına çekin – [Harici takvimler](../card-settings/#harici-takvimler) bölümüne bakın.
