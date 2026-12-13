---
title: "Paramètres Annuals"
description: "Jalons, listes de tâches, import, export et suppression, au même endroit."
---

Quelques outils communs à tous les événements - seuils des jalons, association aux listes de tâches, import/export groupé, traductions des noms de jours fériés et suppression groupée - sont réunis au même endroit, à part de tout événement : **l'entrée de hub « Paramètres Annuals »**, créée lors de la [première mise en place](../setup/). Vous la trouvez sous **Paramètres → Appareils et services → Annuals** ; cliquez sur **Configurer** :

![Menu du hub Paramètres Annuals](../../../assets/docs/annuals-settings-summary.png)

## Paramètres Annual (jalons automatiques)

Au-delà du marquage manuel **VIP Annual** ([Ajouter un événement](../events/)), Annuals peut marquer automatiquement un événement comme **Important** selon son prochain numéro d'occurrence - par ex. un 18e, 30e ou 50e anniversaire, ou un 25e anniversaire de mariage. Cela se calcule par type d'événement à partir d'une liste de numéros d'occurrence, modifiable sous **Paramètres Annuals → Configurer → Paramètres Annual**.

Chaque type d'événement a sa propre liste de numéros d'occurrence séparés par des virgules (par ex. `18,21,30,40,50,60,65,70,75,80,85,90,95,100` pour les anniversaires), préremplie avec des valeurs par défaut culturellement sensées - les chiffres ronds et les anniversaires traditionnellement « particuliers », des pas de 5 ans pour les anniversaires professionnels, etc. Modifiez un champ pour changer ses jalons, ou videz-le entièrement pour désactiver la détection « Important » pour ce type. Les événements Fête et Personnalisé n'ont pas de convention culturelle, ils sont donc vides par défaut (jamais automatiquement « Important ») tant que vous ne définissez pas votre propre liste.

`vip` et `important` sont tous deux exposés comme attributs de capteur (voir [Entités créées](../entities/)) et alimentent tous deux les filtres et les badges de la [carte de tableau de bord](../card/) - VIP est un marquage manuel et permanent sur un événement ; Important est automatique et n'est vrai que l'année précise où un jalon est atteint.

Le même formulaire se termine par un champ **Listes de tâches**, qui choisit les listes `todo.*` dont les tâches encore ouvertes doivent marquer un événement. Chaque capteur d'événement porte alors un attribut `todo` (voir [Entités créées](../entities/)) - `true` tant qu'au moins une tâche ouverte lui est associée, `false` sinon - pour qu'un modèle, une automatisation ou n'importe quelle autre carte puisse réagir à « il reste quelque chose à faire pour cet événement » sans passer par la carte Annuals. Une tâche est associée de la même façon que le fait la [carte de tableau de bord](../card-settings/#tâches) : d'abord par sa date d'échéance, puis selon que son texte nomme l'événement (nom complet, nom, type, numéro d'occurrence) ; une tâche convenant aussi bien à deux événements reste non associée. L'attribut se met à jour dès qu'une des listes choisies change, et de nouveau après minuit, quand la prochaine date de chaque événement avance ; laissez le champ vide pour désactiver la fonction, et `todo` vaut simplement `false` partout.

Ce champ est volontairement séparé de l'option **Tâches** de la carte de tableau de bord : celui-ci est côté serveur et partagé par tout ce qui lit le capteur, tandis que celui de la carte vaut pour une seule carte et lui fournit aussi les tâches elles-mêmes, dont elle a besoin pour proposer de les cocher. On les règle généralement sur les mêmes listes, mais aucun des deux n'a besoin de l'autre.

## Importer des événements

![Choix de la source pour importer des événements](../../../assets/docs/annuals-settings-import.png)

Choisissez une source à importer - pratique pour reprendre d'un coup toute une liste de contacts, un calendrier ou les jours fériés d'un pays au lieu d'ajouter les événements un par un :

- **[CSV](../import-csv/)** - un simple fichier de tableur, une ligne par événement.
- **[Calendrier ICS](../import-calendar/#calendrier-ics)** - un calendrier « Anniversaires » exporté.
- **[vCard](../import-calendar/#fichier-vcard-vcf)** - une fiche de contact exportée, soit les anniversaires, soit toutes les autres dates du contact (dates commémoratives, ...).
- **[Jours fériés](../holidays/)** - les jours fériés de tout un pays (et, en option, d'une région/province).
- **[Bourses](../stock-exchange/)** - les jours où une bourse est fermée, et ceux où elle ferme plus tôt.

## Exporter les événements en CSV

Génère un CSV de tous les événements que vous avez ajoutés ou importés depuis un fichier CSV, ICS ou vCard, prêt à être réimporté tel quel ou gardé comme sauvegarde - voir [Exporter les événements](../export/).

## Supprimer des événements

Supprime uniquement les événements réellement créés par une source donnée - **Importés depuis ICS**, **Importés depuis vCard**, **Jours fériés** ou **Bourses** - sans toucher aux événements ajoutés à la main, aux événements importés par CSV ni à ceux d'une autre source. La page de chaque import explique sa propre option de suppression dans son contexte. Les jours fériés peuvent être supprimés par pays/région et par lots, plusieurs à la fois, ou tous d'un coup.

## Supprimer toutes les données Annuals

Supprime définitivement toutes les entrées d'événements, les calendriers partagés et le hub lui-même - toute l'intégration et tout ce qu'elle a créé. Un écran d'avertissement doit être confirmé avant toute suppression ; cette action est irréversible.
