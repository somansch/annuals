---
title: "Installation"
description: "Installing Annuals through the Marketplace (HACS) or by hand."
---

## Marketplace (HACS)

The recommended way. Annuals is in the default list of the Marketplace - the store Home Assistant 2026.11 ships, HACS on earlier versions - so there is no repository to add:

[![Open Marketplace repository on My Home Assistant](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=somansch&repository=annuals&category=Integration)

1. Click the button above, or open Marketplace (HACS) in Home Assistant and search for "Annuals"
2. Click **Download**

## Manual

Download `annuals.zip` from the [latest release](https://github.com/somansch/annuals/releases/latest) and extract its contents to the `config/custom_components/annuals` directory:

```bash
mkdir -p custom_components/annuals
cd custom_components/annuals
wget https://github.com/somansch/annuals/releases/latest/download/annuals.zip
unzip annuals.zip
rm annuals.zip
```

A manual install needs no separate Lovelace resource step for the [custom dashboard card](../card/): it sits in the same tree, and the integration serves it itself on every startup - including the entry under **Settings → Dashboards → Resources**, which it writes and keeps current on its own.
