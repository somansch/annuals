---
title: "İlk ayarlar"
description: "Kurulumdan kontrol panelindeki ilk etkinliğe."
---

**Ayarlar → Cihazlar ve hizmetler → Entegrasyon ekle → "Annuals"** yolunu ilk kez izlediğinizde yalnızca **"Annuals Ayarları" merkez girişi** ve paylaşılan takvimleri kurulur – etkinlik formu yoktur, henüz doldurulacak bir şey yoktur. Etkinliklerinizi sonrasında ekleyin, ister tek tek ister hepsini birden ([Annuals Ayarları](../settings/)).

## Hızlı başlangıç

1. [Marketplace (HACS)](../installation/#marketplace-hacs) üzerinden (veya [elle](../installation/#elle)) **kurun**.
2. **Ayarlar → Cihazlar ve hizmetler → Entegrasyon ekle → "Annuals"** – bu yalnızca paylaşılan "Annuals Ayarları" merkezini kurar, henüz etkinlik formu yoktur.
3. Yeni **"Annuals"** kutucuğunu açın ve ilk etkinliğinizi oluşturmak için **Giriş ekle**'ye tıklayın – bir ad, bir tür (örn. Doğum günü) ve bir gün/ay (yıl isteğe bağlı) ([Etkinlik ekleme](../events/)). Bunu her etkinlik için tekrarlayın, [CSV](../import-csv/), [ICS](../import-calendar/#ics-takvimi) veya [vCard](../import-calendar/#vcard-vcf-dosyası) içe aktarımıyla bütün bir listeyi tek seferde getirin ya da bir ülkenin resmi [tatillerini](../holidays/) ekleyin.
4. Etkinlikleri iki yoldan biriyle bir kontrol paneline ekleyin:
   - Oluşturulan `calendar.annuals_*` varlıklarını [yerleşik Takvim kartına](../card/#yerleşik-takvim-kartı) veya takvim varlıklarını destekleyen mevcut başka bir karta koyun.
   - Ya da bu iş için yapılmış bir liste/kompakt/zaman çizelgesi görünümü için [özel kontrol paneli kartını](../card/) kullanın ve isterseniz zaten var olan takvimlerinizi de oraya ekleyin ([Harici takvimler](../card-settings/#harici-takvimler)).
5. Yalnızca bakmak yerine önceden hatırlatılmasını mı istiyorsunuz? Birlikte gelen [hatırlatma taslağını](../blueprint/) içe aktarın ve ondan bir otomasyon oluşturun – YAML gerekmez.
