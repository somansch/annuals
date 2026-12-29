---
title: "Entités"
description: "Le capteur de chaque événement, les calendriers, et tous leurs attributs."
---

Chaque événement que vous ajoutez est sa propre entrée de configuration, intitulée `<Type>: <Name>` (par ex. « Anniversaire: Anna »), pour que la page de l'intégration regroupe et recherche par type. L'unique **entrée de hub « Paramètres Annuals »**, créée lors de la première mise en place, possède les calendriers partagés par type (et toute future entité commune à plusieurs événements). Elle n'a pas de champs d'événement à elle au-delà des outils décrits sous [Paramètres Annuals](../settings/) ; ne la supprimez pas à la main, sauf si vous retirez toute l'intégration.

| Entité | Description |
|---|---|
| `sensor.annuals_<type>_<name>` | Une par événement. L'état est le nombre de jours jusqu'à sa prochaine occurrence (négatif pour un événement ponctuel [conservé après sa date](../one-time/#conserver-un-événement-après-sa-date)) ; le nom affiché est le nom traduit de l'événement, précédé de son type (par ex. « Anniversaire Anna »). Le `<type>` dans l'entity_id évite que deux événements partageant un nom (par ex. un anniversaire et un anniversaire de mariage) n'entrent en conflit, et vaut pour tous les types, y compris « Personnalisé ». |
| `calendar.annuals_<type>` | Une par *type* d'événement (onze au total, avec Jour férié et Bourse), nommée au pluriel (par ex. « Anniversaires »), réunissant tous les événements de ce type parmi toutes vos entrées - à ouvrir depuis le tableau de bord Calendrier intégré. |

Attributs du capteur de chaque événement :

| Attribut | Description |
|---|---|
| `state` | Jours jusqu'à la prochaine occurrence. |
| `type` | L'un de `birthday`, `anniversary`, `name_day`, `wedding_anniversary`, `memorial`, `pet_birthday`, `work_anniversary`, `custom`, `one_time`, `holiday`, `market` (voir [Jours de bourse](../stock-exchange/)). |
| `type_label` | Le type ci-dessus, traduit dans la langue de serveur configurée dans Home Assistant (par ex. « Birthday »/« Anniversaire ») - pratique pour construire des phrases sans coder en dur vos propres libellés de type. |
| `name` | Le nom simple tel que saisi (par ex. « Anna »), sans le préfixe de type intégré au nom affiché de l'entité - pratique pour construire des phrases sur un tableau de bord. |
| `last_name` | Le champ **Nom de famille** tel que saisi, ou une chaîne vide s'il n'est pas renseigné. Toujours une chaîne vide pour les événements `holiday`. |
| `full_name` | `name` + `last_name` (par ex. « Anna Miller »), ou seulement `name` si aucun nom de famille n'est renseigné. Toujours égal à `name` pour les événements `holiday`. |
| `next_date` | Date (format ISO) de la prochaine occurrence - pour les événements `one_time`, leur date fixe et non récurrente, pratique pour construire l'affichage d'un compte à rebours. |
| `previous_date` | Événements `holiday` et `market` uniquement - date (format ISO) de la dernière occurrence avant aujourd'hui, `null` avant la première. C'est à partir d'elle que compte la fenêtre **Jours passés** de la carte, puisqu'un jour férié mobile n'était pas au même jour il y a un an. |
| `occurrence_number` | Quelle occurrence sera la prochaine date (par ex. `30` pour un 30e anniversaire) - `null` si aucune année n'a été saisie. Toujours `null` pour les événements `holiday` et `one_time`, puisque ni les uns ni les autres ne reviennent d'une façon à laquelle un « numéro d'occurrence » s'applique. |
| `reminder_message` | Une formule de compte à rebours traduite et prête à l'emploi pour `state`, par ex. « dans 7 jours », « Demain » ou « Aujourd'hui » - dans la même langue que `type_label`. |
| `day`, `month`, `year` | La date de l'événement telle que saisie (`year` vaut `null` si elle est inconnue - toujours renseignée pour les événements `one_time`, voir [Ajouter un événement](../events/)). Sans objet pour les événements `holiday` - voir plutôt `next_date`, puisque la date d'un jour férié varie selon l'année. Pour un événement `custom` avec une règle de récurrence, `day` est la date à laquelle il reviendrait sans elle, pas celle où il se trouve - `next_date` indique où il tombe réellement. |
| `weekday`, `nth` | Événements `custom` avec une règle de récurrence uniquement (voir [Des dates qui sont une règle, pas un jour](../events/#des-dates-qui-sont-une-règle-pas-un-jour)) - `weekday` va de `0` pour lundi à `6` pour dimanche, `nth` va de `1` à `4` ou vaut `-1` pour le dernier du mois. Tous deux absents de tout événement sans règle, leur simple présence signifie donc « cette date est une règle ». |
| `interval`, `interval_unit` | Événements `custom` avec un intervalle de répétition uniquement (voir [Des dates qui se répètent après quelques mois ou années](../events/#des-dates-qui-se-répètent-après-quelques-mois-ou-années)) - le nombre et `months` ou `years`. `occurrence_number` compte alors les pas depuis la date enregistrée. |
| `person`, `entity_picture` | Événements auxquels une **Personne** a été attribuée uniquement - l'identifiant de l'entité `person.*`, et la photo de cette personne comme image du capteur. |
| `time`, `end_time` | Événements `one_time` ayant une heure uniquement - `HH:MM`, voir [Une heure dans la journée](../one-time/#une-heure-dans-la-journée). |
| `todo` | `true` si une tâche encore ouverte d'une des listes choisies sous [Paramètres Annual](../settings/#paramètres-annual-jalons-automatiques) est actuellement associée à cet événement, `false` sinon (et toujours `false` tant qu'aucune liste n'est choisie). |
| `vip` | `true` si le marquage **VIP Annual** est activé pour cet événement, `false` sinon. |
| `deceased` | `true` pour un anniversaire, une fête, un anniversaire d'animal ou un anniversaire de mariage marqué **Décédé(e)**, `false` pour tout le reste - voir [Jours de personnes décédées](../special-days/#jours-de-personnes-décédées). Son `reminder_message` dit alors *Aurait été aujourd'hui*. |
| `important` | `true` si le prochain numéro d'occurrence correspond à l'un des jalons de ce type dans les [Paramètres Annual](../settings/#paramètres-annual-jalons-automatiques), `false` sinon (toujours `false` si aucune année n'a été saisie, puisqu'il n'y a pas de numéro d'occurrence à vérifier - et toujours `false` pour les événements `one_time`, pour la même raison). |
| `category`, `country`, `subdivision`, `holiday_key` | Événements `holiday` et `market` uniquement - la catégorie du jour férié importé (voir [Importer des jours fériés](../holidays/)), le code du pays (un code de marché comme `XNYS` pour un événement `market`), le code de la subdivision (vide si aucune n'a été choisie), et sa clé d'identité stable (par ex. « New Year's Day »), qui sert à l'associer à son pendant réel/observé. `null`/absent pour tous les autres types. |
| `observed` | Événements `holiday` uniquement - `true` si cette entité suit la date observée dans la pratique (décalée du week-end) du jour férié plutôt que sa date littérale, voir [Importer des jours fériés](../holidays/). `false`/absent pour tous les autres types. |
| `end_date`, `days_until_end`, `duration_days`, `in_progress`, `reminder_message_end` | Événements ponctuels sur plusieurs jours uniquement (voir [Des événements sur plusieurs jours](../one-time/#des-événements-sur-plusieurs-jours)) - le dernier jour comme date ISO, le compte à rebours jusqu'à lui, le nombre de jours que couvre l'événement, s'il est en cours en ce moment, et la formule traduite du compte à rebours pour la fin. Tous absents des événements d'un seul jour et de tous les autres types. |
| `days_since` | Événements ponctuels [conservés après leur date](../one-time/#conserver-un-événement-après-sa-date) uniquement, et seulement une fois terminés - les jours écoulés depuis le dernier jour de l'événement. Absent partout ailleurs. |
| `break_part` | Événements `holiday` uniquement - quelle partie d'une période de plusieurs jours est cette entité : `start`, `end` ou `day` (voir [Vacances scolaires](../holidays/#vacances-scolaires-et-autres-périodes-de-plusieurs-jours)). `null` pour les jours fériés d'un seul jour et pour tous les autres types, ce qui permet à un filtre sur cet attribut de les laisser tranquilles. |

Attributs de chaque calendrier par type (les attributs standard des entités de calendrier de Home Assistant, reflétant l'événement en cours ou le prochain de ce type) :

| Attribut | Description |
|---|---|
| `state` | `on` quand aujourd'hui tombe dans l'un des événements de ce type (toute la journée, ou pendant ses propres heures pour un événement ponctuel avec une [heure](../one-time/#une-heure-dans-la-journée)), `off` sinon. |
| `message` | Le résumé de l'événement affiché dans le calendrier, par ex. « Anna - Anniversaire (26) » (seulement le nom pour les événements personnalisés et ponctuels, puisque répéter le type ou un numéro d'occurrence toujours `null` serait redondant). |
| `all_day` | `true`, sauf pour un événement ponctuel avec une heure. |
| `start_time`, `end_time` | La date de l'événement, au format `YYYY-MM-DD HH:MM:SS` (début à minuit, fin au minuit suivant - ou ses propres heures pour un événement ponctuel avec une heure). |
| `location`, `description` | Toujours vides - non renseignés actuellement. |
