---
title: "Installatie"
description: "Annuals installeren via de Marketplace (HACS) of met de hand."
---

## Marketplace (HACS)

De aanbevolen manier. Annuals staat in de standaardlijst van de Marketplace - de winkel die met Home Assistant 2026.11 wordt meegeleverd, HACS op eerdere versies - dus er hoeft geen repository te worden toegevoegd:

[![Open de Marketplace-repository in My Home Assistant](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=somansch&repository=annuals&category=Integration)

1. Klik op de knop hierboven, of open Marketplace (HACS) in Home Assistant en zoek naar "Annuals"
2. Klik op **Download**

## Handmatig

Download `annuals.zip` van de [laatste release](https://github.com/somansch/annuals/releases/latest) en pak de inhoud uit in de map `config/custom_components/annuals`:

```bash
mkdir -p custom_components/annuals
cd custom_components/annuals
wget https://github.com/somansch/annuals/releases/latest/download/annuals.zip
unzip annuals.zip
rm annuals.zip
```

Bij een handmatige installatie is er geen aparte stap nodig voor een Lovelace-bron van de [eigen dashboardkaart](../card/): die zit in dezelfde mappenstructuur, en de integratie levert hem bij elke start zelf aan - inclusief de vermelding onder **Instellingen → Dashboards → Bronnen**, die ze zelf schrijft en actueel houdt.
