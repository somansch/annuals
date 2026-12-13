---
title: "Jours particuliers"
description: "Les années bissextiles, et les jours de personnes décédées."
---

## Années bissextiles

L'intégration tient compte des années bissextiles (29 février) lorsqu'elle calcule le nombre de jours jusqu'au prochain anniversaire.

Si votre anniversaire tombe le 29 février, il est calculé correctement et n'est pas reporté au 1er mars — les années non bissextiles, il tombe au contraire le 28 février.

Concrètement :
- Année bissextile (par ex. 2028) : l'événement tombe exactement le 29 février.
- Année non bissextile (2025, 2026, 2027, 2029, …) : l'événement tombe le 28 février.

C'est un choix de conception délibéré : il garantit une occurrence chaque année (et pas seulement une tous les quatre ans), et `occurrence_number` (par ex. « fête ses 30 ans ») compte toujours correctement, puisqu'il est simplement calculé comme année visée - année de naissance, indépendamment du jour exact.

## Jours de personnes décédées

On garde souvent un anniversaire après la disparition de la personne - pour se souvenir du jour, pas pour s'entendre dire que quelqu'un « a 90 ans aujourd'hui ». Le formulaire des événements annuels comporte pour cela un interrupteur **Décédé(e)**, pour les anniversaires, fêtes, anniversaires d'animaux et anniversaires de mariage. Lors de l'ajout d'un événement, l'interrupteur s'affiche quel que soit le type, puisque le type se choisit dans ce même formulaire et qu'un formulaire ne peut pas masquer un champ selon la valeur d'un autre ; il est ignoré pour les autres types, et le formulaire le dit. Lors de la modification, le type est connu, et l'interrupteur n'apparaît que pour ces quatre-là. L'événement reste, avec son année et son numéro d'occurrence, et trois choses changent :

- Le capteur porte `deceased: true`, un modèle ou une automatisation peut donc distinguer un tel jour sans nommer personne - `selectattr('attributes.deceased', 'equalto', false)` ne garde que les vivants.
- Son `reminder_message` dit *Aurait été aujourd'hui* / *Aurait été dans 7 jours* au lieu de *Aujourd'hui* / *dans 7 jours*, dans la langue du serveur - et c'est ce que dit la notification du blueprint de rappel fourni.
- La carte formule la phrase de la Timeline comme *le 90e anniversaire d'Anna aurait été aujourd'hui*, et la ligne est atténuée par défaut ; **Événements de personnes décédées** sous Mise en page → Général la règle sur atténuée, masquée ou dessinée comme tout autre événement. **Personnes décédées uniquement**, à côté des filtres VIP et Important, restreint la carte à ces jours - une carte à part pour les jours du souvenir.

Le marquage n'est jamais déduit d'une entrée Anniversaire de décès : le jour du décès est souvent inconnu, et un nom n'est pas une identité. L'import et l'export CSV le portent dans une colonne `deceased`.

![La carte en mise en page Timeline : le 95e anniversaire de Matthew aurait été demain, comme phrase au-dessus de l'axe, et dans la liste en dessous ce même jour et le 5e anniversaire d'animal de Cooper, atténués parmi les autres événements, chacun formulé avec aurait été](../../../assets/docs/annuals-card-deceased.png)
