---
title: "Inštalácia"
description: "Inštalácia Annuals cez Marketplace (HACS) alebo ručne."
---

## Marketplace (HACS)

Odporúčaný spôsob. Annuals je v predvolenom zozname Marketplace - obchodu, ktorý je súčasťou Home Assistant 2026.11, v starších verziách HACS - takže netreba pridávať žiadny repozitár:

[![Otvoriť repozitár Marketplace na My Home Assistant](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=somansch&repository=annuals&category=Integration)

1. Kliknite na tlačidlo vyššie alebo otvorte Marketplace (HACS) v Home Assistant a vyhľadajte „Annuals“
2. Kliknite na **Stiahnuť**

## Ručne

Stiahnite `annuals.zip` z [najnovšieho vydania](https://github.com/somansch/annuals/releases/latest) a rozbaľte jeho obsah do priečinka `config/custom_components/annuals`:

```bash
mkdir -p custom_components/annuals
cd custom_components/annuals
wget https://github.com/somansch/annuals/releases/latest/download/annuals.zip
unzip annuals.zip
rm annuals.zip
```

Ručná inštalácia nepotrebuje samostatný krok s prostriedkom Lovelace pre [vlastnú kartu panela](../card/): karta leží v tom istom strome a integrácia ju pri každom spustení sama poskytuje - vrátane záznamu v časti **Nastavenia → Panely → Prostriedky**, ktorý sama zapisuje a udržiava aktuálny.
