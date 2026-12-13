---
title: "Installasjon"
description: "Installer Annuals gjennom Marketplace (HACS) eller for hånd."
---

## Marketplace (HACS)

Den anbefalte måten. Annuals står i standardlisten i Marketplace – butikken som følger med Home Assistant 2026.11, HACS i tidligere versjoner – så det er ikke noe repositorium å legge til:

[![Åpne Marketplace-repositoriet i My Home Assistant](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=somansch&repository=annuals&category=Integration)

1. Klikk på knappen over, eller åpne Marketplace (HACS) i Home Assistant og søk etter «Annuals»
2. Klikk på **Last ned**

## For hånd

Last ned `annuals.zip` fra den [nyeste utgivelsen](https://github.com/somansch/annuals/releases/latest) og pakk ut innholdet i mappen `config/custom_components/annuals`:

```bash
mkdir -p custom_components/annuals
cd custom_components/annuals
wget https://github.com/somansch/annuals/releases/latest/download/annuals.zip
unzip annuals.zip
rm annuals.zip
```

En installasjon for hånd trenger ikke noe eget steg med Lovelace-ressurser for det [egne dashbordkortet](../card/): Det ligger i samme mappetre, og integrasjonen leverer det selv ved hver oppstart – også oppføringen under **Innstillinger → Dashbord → Ressurser**, som den skriver og holder oppdatert på egen hånd.
