---
title: "Kurulum"
description: "Annuals'ı Marketplace (HACS) üzerinden veya elle kurma."
---

## Marketplace (HACS)

Önerilen yol. Annuals, Marketplace'in – Home Assistant 2026.11 ile gelen mağazanın, önceki sürümlerde HACS'in – varsayılan listesindedir; bu yüzden eklenecek bir depo yoktur:

[![My Home Assistant üzerinde Marketplace deposunu aç](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=somansch&repository=annuals&category=Integration)

1. Yukarıdaki düğmeye tıklayın ya da Home Assistant'ta Marketplace'i (HACS) açıp "Annuals" araması yapın
2. **İndir**'e tıklayın

## Elle

[En son sürümden](https://github.com/somansch/annuals/releases/latest) `annuals.zip` dosyasını indirin ve içeriğini `config/custom_components/annuals` dizinine çıkarın:

```bash
mkdir -p custom_components/annuals
cd custom_components/annuals
wget https://github.com/somansch/annuals/releases/latest/download/annuals.zip
unzip annuals.zip
rm annuals.zip
```

Elle kurulumda [özel kontrol paneli kartı](../card/) için ayrı bir Lovelace kaynağı adımı gerekmez: kart aynı dizin ağacındadır ve entegrasyon onu her başlangıçta kendisi sunar – **Ayarlar → Kontrol panelleri → Kaynaklar** altındaki giriş dahil; onu kendisi yazar ve güncel tutar.
