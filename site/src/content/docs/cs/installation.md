---
title: "Instalace"
description: "Instalace Annuals přes Marketplace (HACS) nebo ručně."
---

## Marketplace (HACS)

Doporučený způsob. Annuals je ve výchozím seznamu Marketplace – obchodu, který je součástí Home Assistantu 2026.11, ve starších verzích HACS – takže není třeba přidávat žádný repozitář:

[![Otevřít repozitář Marketplace v My Home Assistant](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=somansch&repository=annuals&category=Integration)

1. Klikněte na tlačítko výše, nebo v Home Assistantu otevřete Marketplace (HACS) a vyhledejte „Annuals“
2. Klikněte na **Stáhnout**

## Ručně

Stáhněte `annuals.zip` z [nejnovějšího vydání](https://github.com/somansch/annuals/releases/latest) a rozbalte jeho obsah do adresáře `config/custom_components/annuals`:

```bash
mkdir -p custom_components/annuals
cd custom_components/annuals
wget https://github.com/somansch/annuals/releases/latest/download/annuals.zip
unzip annuals.zip
rm annuals.zip
```

Ruční instalace nevyžaduje pro [vlastní kartu ovládacího panelu](../card/) žádný samostatný krok se zdrojem Lovelace: karta leží ve stejném stromu a integrace ji při každém spuštění poskytuje sama – včetně záznamu v **Nastavení → Ovládací panely → Zdroje**, který sama zapíše a udržuje aktuální.
