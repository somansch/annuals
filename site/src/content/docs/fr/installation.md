---
title: "Installation"
description: "Installer Annuals via le Marketplace (HACS) ou à la main."
---

## Marketplace (HACS)

La méthode recommandée. Annuals figure dans la liste par défaut du Marketplace - la boutique livrée avec Home Assistant 2026.11, HACS sur les versions antérieures - il n'y a donc aucun dépôt à ajouter :

[![Ouvrir le dépôt du Marketplace sur My Home Assistant](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=somansch&repository=annuals&category=Integration)

1. Cliquez sur le bouton ci-dessus, ou ouvrez Marketplace (HACS) dans Home Assistant et recherchez « Annuals »
2. Cliquez sur **Télécharger**

## Installation manuelle

Téléchargez `annuals.zip` depuis la [dernière version](https://github.com/somansch/annuals/releases/latest) et extrayez son contenu dans le répertoire `config/custom_components/annuals` :

```bash
mkdir -p custom_components/annuals
cd custom_components/annuals
wget https://github.com/somansch/annuals/releases/latest/download/annuals.zip
unzip annuals.zip
rm annuals.zip
```

Une installation manuelle ne demande aucune étape Lovelace séparée pour la ressource de la [carte de tableau de bord](../card/) : elle se trouve dans la même arborescence, et l'intégration la sert elle-même à chaque démarrage - y compris l'entrée sous **Paramètres → Tableaux de bord → Ressources**, qu'elle écrit et tient à jour toute seule.
