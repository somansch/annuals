---
title: "Installation"
description: "Installation af Annuals via Marketplace (HACS) eller manuelt."
---

## Marketplace (HACS)

Den anbefalede måde. Annuals står på standardlisten i Marketplace – den butik, Home Assistant 2026.11 leveres med, HACS i tidligere versioner – så der er intet repository at tilføje:

[![Åbn Marketplace-repositoryet på My Home Assistant](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=somansch&repository=annuals&category=Integration)

1. Klik på knappen ovenfor, eller åbn Marketplace (HACS) i Home Assistant, og søg efter "Annuals"
2. Klik på **Download**

## Manuelt

Download `annuals.zip` fra [den seneste udgivelse](https://github.com/somansch/annuals/releases/latest), og pak indholdet ud i mappen `config/custom_components/annuals`:

```bash
mkdir -p custom_components/annuals
cd custom_components/annuals
wget https://github.com/somansch/annuals/releases/latest/download/annuals.zip
unzip annuals.zip
rm annuals.zip
```

En manuel installation kræver ikke noget særskilt trin med en Lovelace-ressource til [kortet til betjeningspanelet](../card/): det ligger i det samme mappetræ, og integrationen leverer det selv ved hver opstart – inklusive posten under **Indstillinger → Betjeningspaneler → Ressourcer**, som den selv skriver og holder opdateret.
