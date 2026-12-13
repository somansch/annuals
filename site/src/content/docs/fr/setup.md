---
title: "Mise en place"
description: "De l'installation au premier événement sur un tableau de bord."
---

La première fois que vous allez dans **Paramètres → Appareils et services → Ajouter une intégration → « Annuals »**, seuls **l'entrée de hub « Paramètres Annuals »** et ses calendriers partagés sont créés - pas de formulaire d'événement, rien à remplir pour l'instant. Ajoutez vos événements ensuite, un par un ou tous à la fois ([Paramètres Annuals](../settings/)).

## Démarrage rapide

1. **Installez** via le [Marketplace (HACS)](../installation/#marketplace-hacs) (ou [à la main](../installation/#installation-manuelle)).
2. **Paramètres → Appareils et services → Ajouter une intégration → « Annuals »** - cela crée seulement le hub partagé « Paramètres Annuals », pas encore de formulaire d'événement.
3. Ouvrez la nouvelle tuile **« Annuals »** et cliquez sur **Ajouter une entrée** pour créer votre premier événement - un nom, un type (par ex. Anniversaire) et un jour/mois (année optionnelle) ([Ajouter un événement](../events/)). Répétez pour chaque événement, importez toute une liste d'un coup par [CSV](../import-csv/), [ICS](../import-calendar/#calendrier-ics) ou [vCard](../import-calendar/#fichier-vcard-vcf), ou ajoutez les [jours fériés](../holidays/) d'un pays.
4. Ajoutez les événements à un tableau de bord, de l'une de ces façons :
   - Placez les entités `calendar.annuals_*` créées dans la [carte Calendrier native](../card/#carte-calendrier-native) ou dans toute autre carte existante qui prend en charge les entités de calendrier.
   - Ou utilisez la [carte de tableau de bord](../card/) pour une vue en liste, compacte ou en timeline conçue pour cela, et ajoutez-y au besoin vos calendriers déjà existants ([Calendriers externes](../card-settings/#calendriers-externes)).
5. Vous préférez recevoir un rappel à l'avance plutôt que de consulter ? Importez le [blueprint de rappel](../blueprint/) fourni et créez une automatisation à partir de lui - sans YAML.
