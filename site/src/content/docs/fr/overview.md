---
title: "Vue d'ensemble"
description: "Ce que fait Annuals, et à quoi il sert."
---

![Six lectures des mêmes événements côte à côte : la liste avec son champ de recherche, la Timeline, une carte Compact d'une ligne, la ligne Minimal, les tâches suivies, et un Agenda dont la barre de navigation calendaire surmonte un bloc de date par jour](../../../assets/docs/annuals-card-summary.png)

Garder une trace des anniversaires, des jours fériés, des dates commémoratives et des autres dates annuelles demande en général soit une application à part qu'il faut penser à consulter, soit une entrée de calendrier qui dit seulement « anniversaire d'Anna » sans préciser qu'elle fête ses 30 ans cette année. Annuals amène cela dans Home Assistant : l'information peut s'afficher sur votre tableau de bord, alimenter vos automatisations de notification existantes et répondre à la question « combien de jours jusqu'à X, et de quelle occurrence s'agit-il » sans aucun suivi manuel d'une année à l'autre.

## À quoi il sert

- **Ne plus manquer un anniversaire ou une date commémorative** - recevez une notification le matin même, ou un avertissement une semaine avant un jalon, avec votre système de notification existant (application mobile, Alexa, TTS, ce que vous avez déjà) ou avec le [blueprint de rappel](blueprint/) fourni, qui met cela en place sans YAML.
- **Savoir d'un coup d'œil de quelle occurrence il s'agit** - « Anna a 30 ans » au lieu de simplement « anniversaire d'Anna », calculé automatiquement à partir de l'année que vous avez saisie une fois.
- **Suivre plus que des anniversaires** - jours fériés, fêtes, anniversaires de mariage, anniversaires de décès, anniversaires d'animaux, anniversaires professionnels ou tout événement personnalisé, chacun avec sa propre icône et son calendrier commun.
- **Importer les jours fériés de tout un pays** en quelques clics, classés par catégorie (officiels, bancaires, vacances scolaires, religieux, ...) - et choisir exactement ceux que vous voulez.
- **Savoir quand la bourse est fermée** - importez les jours où New York, Londres, Francfort, Tokyo ou un autre marché est fermé ou ferme plus tôt, sous forme de [jours de bourse](stock-exchange/) avec leur propre calendrier : *New York Stock Exchange fermée à partir de 13:00*, pour le lendemain de Thanksgiving.
- **Mettre en avant ceux qui comptent le plus** - marquez la famille proche comme **VIP** pour qu'elle ressorte toujours, et laissez les jalons en chiffres ronds (18, 30, 50 ans, ...) se marquer eux-mêmes comme **Important**, automatiquement, sur la carte de tableau de bord fournie comme dans vos propres automatisations.
- **Importer toute une liste de contacts d'un coup** par CSV, calendrier ICS ou vCard, au lieu d'ajouter les entrées une par une.
- **Décompter jusqu'à une date unique qui ne revient pas** - des vacances réservées, un rendez-vous, une date de livraison - avec un **événement ponctuel**, qui se supprime automatiquement le lendemain.
- **Voir ce qu'il reste à faire** - indiquez à la carte vos listes de tâches, et tout événement ayant une tâche ouverte reçoit un badge en forme d'épingle sur son icône, sur lequel vous pouvez cliquer pour cocher la tâche ([Tâches](card-settings/#tâches)).
- **Tout voir au même endroit** - intégrez vos calendriers Home Assistant existants (Google, CalDAV, calendrier local, ...) à côté des événements d'Annuals dans la même carte de tableau de bord, sous forme de liste de lignes, de phrase compacte d'une ligne ou de timeline horizontale.

## Comment cela fonctionne

Annuals suit des événements qui reviennent chaque année - anniversaires, jours fériés, dates commémoratives, fêtes, anniversaires de mariage, anniversaires de décès ou tout événement personnalisé - et indique, pour chacun, combien de jours il reste jusqu'à sa prochaine occurrence et quel numéro d'occurrence ce sera (par ex. le 30e anniversaire de quelqu'un).

Chaque événement est sa propre entrée de configuration, selon le même modèle que Home Assistant utilise pour les intégrations de type « helper » (Generic Thermostat, Threshold, Derivative, ...). Retrouver et modifier plus tard un événement précis ne demande donc pas de sélecteur particulier dans cette intégration - **Paramètres → Appareils et services** a déjà un champ de recherche, et cliquer sur **Configurer** d'une entrée ouvre le formulaire prérempli de cet événement, prêt à être modifié.

**Des questions, des retours, ou simplement envie de voir ce que les autres en font ?** Rejoignez la discussion sur le [fil de la communauté Home Assistant](https://community.home-assistant.io/t/annuals-more-than-just-a-birthday-tracker/1017120).
