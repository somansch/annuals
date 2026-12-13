---
title: "Événements ponctuels"
description: "Un décompte jusqu'à une date unique : sur plusieurs jours, avec une heure, et sur les cartes de Home Assistant."
---

Un événement ponctuel est une date unique qui ne revient pas : un voyage réservé, un rendez-vous, une livraison. Il lui faut une année, il n'a pas de numéro d'occurrence, et il est supprimé au minuit suivant sa fin.

## Des événements sur plusieurs jours

Un événement ponctuel peut avoir une **Date de fin** - c'est elle qui fait d'une date unique un voyage, une conférence ou un séjour à l'hôpital. Laissez-la vide et rien ne change ; renseignez-la et l'événement court de sa date de début jusqu'à ce jour inclus. La capture d'écran sous [Vacances scolaires et autres périodes de plusieurs jours](../holidays/#vacances-scolaires-et-autres-périodes-de-plusieurs-jours) en montre un : un voyage listé par son début et sa fin, à côté d'un simple événement ponctuel d'un jour qui ne porte aucun suffixe.

Ce qui change une fois qu'il en a une :

- Le compte à rebours décompte toujours jusqu'au **début**, puis **reste à 0** pendant toute la durée de l'événement au lieu de devenir négatif. `in_progress` distingue les deux.
- Des attributs supplémentaires s'ajoutent : `end_date`, `days_until_end`, `duration_days`, `in_progress` et `reminder_message_end` (la formule traduite du compte à rebours pour la *fin*, par ex. « dans 3 jours »). Ils sont absents des événements d'un seul jour, tout ce qui les lit peut donc utiliser leur présence comme « celui-ci s'étale sur plusieurs jours ».
- L'événement est **supprimé après son dernier jour**, pas après le premier - des vacances de deux semaines restent sur le tableau de bord pendant les deux semaines entières.
- Sur **l'entité de calendrier**, c'est un seul événement sur la journée entière couvrant toute la plage, au lieu d'un seul jour au début.
- La **[carte de tableau de bord](../card/)** peut le lister par son premier jour, son dernier jour, les deux, ou une ligne par jour - Événements → *Événements sur plusieurs jours*. Le même réglage régit une entrée sur plusieurs jours issue d'un [calendrier intégré](../card-settings/#calendriers-externes), il s'affiche donc dès que l'une des deux sources peut en produire une. Chaque ligne dit de quelle partie il s'agit - `Vacation (start)`, `(end)`, `(day 3)`, dans la langue dans laquelle la carte est lue - on ne peut donc pas la confondre avec une ligne ordinaire d'un seul jour. Chaque ligne compte à partir du jour qu'elle concerne, chacune est donc soumise aux réglages de la carte pour les événements passés : au cinquième jour d'une quinzaine, la liste jour par jour commence au cinquième jour, et la ligne du *premier jour* a disparu, sauf si la carte affiche les événements passés. Une carte réglée sur *Uniquement le premier jour* cesse donc de lister un voyage une fois qu'il a commencé - *Premier et dernier jour* le garde jusqu'à sa ligne de fin, *Chaque jour* jusqu'au jour en cours.
- Le **[blueprint de rappel](../blueprint/)** peut décompter jusqu'au début, jusqu'à la fin, ou les deux, chacun avec les mêmes seuils de « jours avant » - Événements sur plusieurs jours (Multi-day events) → *Rappeler (Remind about)*. Avec le suivi des tâches activé, le départ et le retour deviennent deux tâches séparées, plutôt qu'une seule que l'un ou l'autre peut cocher.

La colonne **end_date** accompagne aussi l'événement dans le [CSV des événements](../export/), comme date ISO `YYYY-MM-DD`. Un CSV écrit avant que cela existe s'importe sans changement.

## Une heure dans la journée

Un événement ponctuel peut recevoir une **Heure** - le concert à 20:00, le vol à 06:15 - et en option une **Heure de fin**. Le compte à rebours ne change pas : le capteur compte toujours des jours, et `in 5 days` reste `in 5 days`. Ce qui change, ce sont les endroits où l'événement a une heure à montrer :

- **L'entité de calendrier** le liste comme entrée avec horaire plutôt que sur la journée entière, de l'heure de début à l'heure de fin - ou pendant une heure si aucune fin n'a été donnée, ce que toute application de calendrier suppose pour un rendez-vous. Pour un [événement sur plusieurs jours](#des-événements-sur-plusieurs-jours), l'heure vaut pour son premier jour et l'heure de fin pour son dernier ; sans heure de fin, il court jusqu'à la fin de ce dernier jour.
- La **[carte de tableau de bord](../card/)** l'affiche comme elle affiche l'heure d'un [calendrier intégré](../card-settings/#calendriers-externes) : *20:00–22:30* dans la cellule Type dès que **Heure** est activé sous [Colonnes de ligne](../card-list/#colonnes-de-ligne), et dans l'espace réservé `{time}`. Les événements avec horaire se trient par heure au sein d'un jour, après ceux sur la journée entière.
- Le capteur porte `time` et `end_time` comme attributs, et le [CSV](../import-csv/) comme deux colonnes du même nom.

Une heure de fin nécessite une heure de début et, pour un événement d'un seul jour, doit lui être postérieure ; pour un événement sur plusieurs jours, elle se rapporte au dernier jour, toute heure de ce jour convient donc.

## Sur les cartes de Home Assistant

![Un badge, une carte Tuile et une carte Markdown affichant tous le même compte à rebours d'un événement ponctuel](../../../assets/docs/one-time-examples.png)

Le capteur d'un événement ponctuel (`state` = jours restants, plus les attributs `full_name` et `next_date`) fonctionne avec les cartes intégrées de Home Assistant - aucune carte personnalisée n'est nécessaire. Trois façons de l'afficher, de la plus petite à la plus souple :

- **Badge/pastille** (en haut d'une vue ou d'une carte En-tête) - **Paramètres** (icône crayon) → **Ajouter un badge** → choisissez le capteur de l'événement. Affiche son icône, son nom et « X jours » dans une petite pastille.
- **Carte Tuile** - ajoutez une carte, choisissez le capteur ; la carte Tuile suggérée affiche la même chose sous forme de petite carte autonome.
- **Carte Markdown** - pour une phrase complète qui s'adapte à mesure que le compte à rebours approche de zéro (par ex. « Encore 3 jours » → « C'est demain ! » → « C'est le grand jour ! 🎉 ») :

```yaml
type: markdown
content: >
  ## 🌴 {{ state_attr('sensor.annuals_one_time_vacation', 'full_name') }}

  {% set days = states('sensor.annuals_one_time_vacation') | int(0) %}
  {% if days == 0 %}
  **Today's the day!** 🎉
  {% elif days == 1 %}
  Starts **tomorrow**!
  {% else %}
  Still **{{ days }} days** to go
  {% endif %}

  📅 {{ state_attr('sensor.annuals_one_time_vacation', 'next_date') }}
```

Remplacez `sensor.annuals_one_time_vacation` par l'identifiant d'entité de votre propre événement ponctuel pour réutiliser ces exemples tels quels.
