---
title: "Installazione"
description: "Installare Annuals tramite il Marketplace (HACS) o a mano."
---

## Marketplace (HACS)

Il modo consigliato. Annuals è nell'elenco predefinito del Marketplace - lo store fornito con Home Assistant 2026.11, HACS nelle versioni precedenti - quindi non c'è alcun repository da aggiungere:

[![Apri il repository del Marketplace su My Home Assistant](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=somansch&repository=annuals&category=Integration)

1. Fai clic sul pulsante qui sopra, oppure apri Marketplace (HACS) in Home Assistant e cerca «Annuals»
2. Fai clic su **Scarica**

## A mano

Scarica `annuals.zip` dall'[ultima versione](https://github.com/somansch/annuals/releases/latest) ed estrai il contenuto nella cartella `config/custom_components/annuals`:

```bash
mkdir -p custom_components/annuals
cd custom_components/annuals
wget https://github.com/somansch/annuals/releases/latest/download/annuals.zip
unzip annuals.zip
rm annuals.zip
```

Un'installazione a mano non richiede un passaggio separato per la risorsa Lovelace della [scheda per la plancia](../card/): si trova nella stessa cartella, e l'integrazione la fornisce da sé a ogni avvio - compresa la voce in **Impostazioni → Plance → Risorse**, che scrive e tiene aggiornata da sola.
