---
title: "Installation"
description: "Annuals über den Marketplace (HACS) oder von Hand installieren."
---

## Marketplace (HACS)

Der empfohlene Weg. Annuals steht in der Standardliste des Marketplace – des Stores, den Home Assistant 2026.11 mitbringt, in früheren Versionen HACS –, du musst also kein Repository hinzufügen:

[![Marketplace-Repository in My Home Assistant öffnen](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=somansch&repository=annuals&category=Integration)

1. Klicke auf den Knopf oben, oder öffne den Marketplace (HACS) in Home Assistant und suche nach „Annuals“
2. Klicke auf **Herunterladen**

## Manuell

Lade `annuals.zip` aus dem [neuesten Release](https://github.com/somansch/annuals/releases/latest) herunter und entpacke den Inhalt in das Verzeichnis `config/custom_components/annuals`:

```bash
mkdir -p custom_components/annuals
cd custom_components/annuals
wget https://github.com/somansch/annuals/releases/latest/download/annuals.zip
unzip annuals.zip
rm annuals.zip
```

Auch bei einer manuellen Installation brauchst du für die [eigene Dashboard-Karte](../card/) keinen gesonderten Schritt mit einer Lovelace-Ressource: Sie liegt im selben Verzeichnis, und die Integration stellt sie bei jedem Start selbst bereit – einschließlich des Eintrags unter **Einstellungen → Dashboards → Ressourcen**, den sie selbst schreibt und aktuell hält.
