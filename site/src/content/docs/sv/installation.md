---
title: "Installation"
description: "Installera Annuals via Marketplace (HACS) eller för hand."
---

## Marketplace (HACS)

Det rekommenderade sättet. Annuals finns i standardlistan i Marketplace – butiken som följer med Home Assistant 2026.11, HACS i tidigare versioner – så det finns inget arkiv att lägga till:

[![Öppna Marketplace-arkivet i My Home Assistant](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=somansch&repository=annuals&category=Integration)

1. Klicka på knappen ovan, eller öppna Marketplace (HACS) i Home Assistant och sök efter ”Annuals”
2. Klicka på **Ladda ner**

## Manuellt

Ladda ner `annuals.zip` från den [senaste versionen](https://github.com/somansch/annuals/releases/latest) och packa upp innehållet i katalogen `config/custom_components/annuals`:

```bash
mkdir -p custom_components/annuals
cd custom_components/annuals
wget https://github.com/somansch/annuals/releases/latest/download/annuals.zip
unzip annuals.zip
rm annuals.zip
```

En manuell installation kräver inget separat steg med en Lovelace-resurs för det [egna dashboardkortet](../card/): det ligger i samma katalogträd, och integrationen levererar det själv vid varje start – inklusive posten under **Inställningar → Kontrollpaneler → Resurser**, som den skriver och håller aktuell på egen hand.
