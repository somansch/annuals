---
title: "Ajouter un événement"
description: "Les genres d'événements, leurs champs, et les dates qui suivent une règle ou un intervalle."
---

**Paramètres → Appareils et services**, cliquez sur la tuile de l'intégration **« Annuals »** pour ouvrir la liste des entrées existantes, puis sur **Ajouter une entrée** - une fois par événement. (Vous ne passez par **Ajouter une intégration** qu'une seule fois, lors de la [mise en place](../setup/) ; tous les événements suivants s'ajoutent depuis la tuile « Annuals ».)

Le premier écran demande **de quel genre d'événement il s'agit**, car la réponse décide de ce que le formulaire suivant doit demander :

| | Genre | Couvre |
|---|---|---|
| 🎂 | **Une date annuelle pour quelqu'un** | Anniversaire, Date commémorative, Fête, Anniversaire de mariage, Anniversaire de décès, Anniversaire d'animal, Anniversaire professionnel |
| ⏳ | **Un événement ponctuel** | Événement ponctuel - une date unique, supprimée automatiquement une fois passée, sauf si vous la conservez |
| 🗓️ | **Un événement personnalisé** | Personnalisé - votre propre date annuelle, à un jour donné ou selon une [règle](#des-dates-qui-sont-une-règle-pas-un-jour) |

Chaque genre reçoit ensuite un formulaire ne portant que ses propres champs, au lieu d'un formulaire unique portant tous les champs avec des libellés expliquant à quels types ils ne s'appliquent pas. Modifier un événement plus tard saute cet écran : l'événement a déjà choisi son genre, **Configurer** ouvre donc directement son formulaire.

![Le premier écran lors de l'ajout d'un événement, qui propose une date annuelle pour quelqu'un, un événement ponctuel ou un événement personnalisé](../../../assets/docs/annuals-add-event.png)

| Champ | Description |
|---|---|
| **Nom** | À qui ou à quoi se rapporte l'événement (par ex. « Anna »). Devient le titre de l'entrée et le nom de l'entité (avec le Nom de famille, s'il est renseigné). |
| **Nom de famille** | Optionnel, non proposé pour les jours fériés. Permet de garder prénom et nom de famille séparés - par ex. n'utiliser que le prénom pour une carte compacte, ou le nom complet ailleurs. Exposé par les attributs de capteur `last_name` et `full_name` (prénom + nom, ou seulement le prénom si aucun nom de famille n'est renseigné), et par les espaces réservés `{last_name}`/`{full_name}` et des types de colonne dédiés dans la [carte de tableau de bord](../card/). |
| **Personne** | Optionnel, uniquement pour les sept types annuels. Une personne dans Home Assistant dont la photo représente cet événement : le capteur la porte comme `entity_picture`, la [carte de tableau de bord](../card/) la dessine à la place de l'icône, et le [blueprint de rappel](../blueprint/) la joint à la notification push. Une nouvelle photo de la personne est aussi une nouvelle photo ici. |
| **Type d'événement** | Les types que ce genre couvre - chacun reçoit une icône adaptée et son propre calendrier commun. Ponctuel et Personnalisé ne couvrent chacun qu'un seul type, leur liste déroulante indique donc lequel au lieu d'offrir un choix. Pour la même raison, il n'est pas possible de faire passer un événement d'un genre à un autre ; supprimez-le et ajoutez-le de nouveau. |
| **Jour** / **Mois** | La date récurrente. Volontairement des champs séparés plutôt qu'un sélecteur de date - un sélecteur vous obligerait à remonter mois par mois jusqu'à une année de naissance comme 1970. Un événement **Personnalisé** peut recevoir une règle au lieu d'un jour - *le premier dimanche de septembre* - voir [Des dates qui sont une règle, pas un jour](#des-dates-qui-sont-une-règle-pas-un-jour) ci-dessous. |
| **Année** | À saisir directement (une frappe au lieu d'un sélecteur). Optionnelle pour un événement annuel ou personnalisé - laissez-la vide si elle est inconnue et l'attribut `occurrence_number` est masqué, puisqu'il ne peut pas être calculé sans année de départ. Obligatoire pour un **événement ponctuel**, qui est une date exacte et n'a pas d'année inconnue à laisser vide. |
| **Date de fin** | **Événements ponctuels uniquement**, optionnel - voir [Des événements sur plusieurs jours](../one-time/#des-événements-sur-plusieurs-jours). |
| **Heure** / **Heure de fin** | **Événements ponctuels uniquement**, optionnel - voir [Une heure dans la journée](../one-time/#une-heure-dans-la-journée). |
| **Conserver après la date** / **Jours de conservation** | **Événements ponctuels uniquement**, optionnel - voir [Conserver un événement après sa date](../one-time/#conserver-un-événement-après-sa-date). |
| **Position dans le mois** / **Jour de la semaine** | **Événements personnalisés uniquement**, optionnel, les deux ensemble - voir [Des dates qui sont une règle, pas un jour](#des-dates-qui-sont-une-règle-pas-un-jour). |
| **Se répète tous les** / **…mois ou années** | **Événements personnalisés uniquement**, optionnel, les deux ensemble - voir [Des dates qui se répètent après quelques mois ou années](#des-dates-qui-se-répètent-après-quelques-mois-ou-années). |
| **Icône personnalisée** | Optionnel. Le sélecteur d'icônes natif de Home Assistant. Laissez vide pour utiliser l'icône par défaut du type. |
| **VIP Annual** | Optionnel, désactivé par défaut. Marque cet événement précis comme VIP - indépendamment du type ou du numéro d'occurrence, par ex. l'anniversaire d'un proche que vous voulez toujours voir ressortir. Un simple marquage d'affichage : la [carte de tableau de bord](../card/) peut filtrer sur les VIP uniquement et afficher un badge distinct. |
| **Décédé(e)** | Optionnel, désactivé par défaut, pour les anniversaires, fêtes, anniversaires d'animaux et anniversaires de mariage : la personne est décédée. Le jour est conservé et marqué - le capteur porte `deceased: true`, son rappel dit *Aurait été aujourd'hui*, et la carte indique ce que le jour aurait été. Voir [Jours de personnes décédées](../special-days/#jours-de-personnes-décédées). |

| Type | Icône par défaut |
|---|---|
| Anniversaire | `mdi:cake-variant` |
| Date commémorative | `mdi:calendar-star` |
| Fête | `mdi:calendar-account` |
| Anniversaire de mariage | `mdi:ring` |
| Anniversaire de décès | `mdi:candle` |
| Anniversaire d'animal | `mdi:paw` |
| Anniversaire professionnel | `mdi:briefcase` |
| Personnalisé | `mdi:calendar-heart` |
| Événement ponctuel | `mdi:timer-sand` |

**Événement ponctuel** diffère de tous les autres types : il ne revient jamais, son Année est donc obligatoire (et non optionnelle), et il n'a ni numéro d'occurrence ni jalon dans les Paramètres Annual. Une fois sa date passée, il est supprimé automatiquement au minuit suivant - aucun ménage manuel n'est nécessaire. Il est destiné à une chose unique et datée jusqu'à laquelle vous voulez un décompte, par ex. des vacances familiales réservées, qui n'a aucune raison de rester une fois passée. Quand elle en a une - une date à partir de laquelle compter les jours écoulés - activez [Conserver après la date](../one-time/#conserver-un-événement-après-sa-date).

Deux autres types, **Jour férié** et **Bourse**, ne sont pas proposés dans ce formulaire - un jour férié n'a pas de jour/mois/année unique à lui (la date d'un jour férié varie selon le pays et l'année), il n'est donc jamais créé que via [Importer des jours fériés](../holidays/), et un jour de bourse via [son propre import](../stock-exchange/).

Pour modifier ou supprimer un événement par la suite, trouvez son entrée sous **Paramètres → Appareils et services → Annuals**, et utilisez **Configurer** (modifier) ou le menu « ⋮ » (supprimer).

Pour ajouter de nombreux événements d'un coup plutôt qu'un par un, voir [Paramètres Annuals](../settings/).

## Des dates qui sont une règle, pas un jour

Certaines dates n'en sont pas. La fête des Mères est le deuxième dimanche de mai, donc le 10 mai une année et le 9 mai la suivante ; la fête des Pères en Australie est le premier dimanche de septembre. De tels jours sont des célébrations plutôt que des jours fériés, la base derrière [Importer des jours fériés](../holidays/) ne les contient donc généralement pas - et un jour et un mois fixes seraient justes une année et faux toutes les autres.

Un événement **Personnalisé** peut donc recevoir une règle au lieu d'un jour. Son formulaire comporte deux champs de plus pour cela : **Position dans le mois** (*Premier*, *Deuxième*, *Troisième*, *Quatrième* ou *Dernier*) et **Jour de la semaine**. Avec le **Mois** au-dessus, c'est toute la règle. Laissez les deux vides - c'est ainsi que le formulaire s'ouvre - et l'événement garde le jour et le mois simples que vous avez saisis, exactement comme avant.

Les deux champs se trouvent dans le formulaire de l'événement personnalisé et dans aucun autre, et c'est l'intérêt de choisir d'abord le genre d'événement. Tous les autres types sont la date propre d'une personne précise : un anniversaire a lieu le jour où il a eu lieu, pas un quelconque deuxième dimanche.

| Célébration | Règle |
|---|---|
| Fête des Mères (États-Unis et la plupart des pays) | Deuxième dimanche de mai |
| Fête des Pères (États-Unis, Royaume-Uni, Canada) | Troisième dimanche de juin |
| Fête des Pères (Australie, Nouvelle-Zélande) | Premier dimanche de septembre |
| Friendship Day (États-Unis) | Premier dimanche d'août |
| Sweetest Day (États-Unis) | Troisième samedi d'octobre |

Quelques remarques sur les cas limites :

- **Les deux champs vont ensemble.** Renseigner l'un sans l'autre est refusé plutôt qu'appliqué à moitié, de sorte qu'un événement ne se retrouve jamais à une date que personne n'a choisie.
- **Le champ Jour n'est pas lu tant qu'une règle est définie** - il reste exactement tel que vous l'avez saisi, si bien qu'effacer la règle remet l'événement à cette date.
- **Il n'y a pas de *Cinquième*.** Deux mois sur trois n'ont pas de cinquième dimanche, ce serait donc un choix qui, sans le dire, ne produit rien la plupart des années. ***Dernier*** est ce que l'on cherche en réalité, et c'est une règle à part entière : *le dernier lundi de mai* est le quatrième lundi certaines années et le cinquième d'autres.
- **La Saint-Valentin n'est pas candidate**, même si elle en a l'air - c'est le 14 février chaque année. Ajoutez-la comme événement Personnalisé avec un jour et un mois, comme avant.
- **Deux formes qu'une règle de ce genre ne peut pas exprimer** : une date comptée à partir d'une autre (Black Friday est le lendemain de Thanksgiving ; l'Election Day américain est le mardi suivant le premier lundi de novembre), et tout ce qui est lié à Pâques, qui se déplace selon son propre calcul. Les deux demandent toujours une date fixe chaque année, ou un calendrier à elles.
- **Les jours fériés qui *sont* dans la base des jours fériés ne sont pas concernés.** Thanksgiving, Memorial Day et les autres se calculent déjà d'eux-mêmes pour chaque année - importez-les comme d'habitude, rien de ce qui est dit ici ne s'applique à eux.

Le capteur indique où la règle est tombée dans `next_date`, comme pour tout événement, et porte la règle elle-même dans les attributs `weekday` (lundi = 0) et `nth` (`-1` pour le dernier). Un événement sans règle n'a ni l'un ni l'autre et reste inchangé à tous égards.

## Des dates qui se répètent après quelques mois ou années

Tout ce qui mérite un décompte ne revient pas une fois par an. Le dentiste vous attend tous les six mois, le contrôle technique revient tous les deux ans, un passeport tous les dix ans - et un événement fait comme un anniversaire, qui revient à son jour chaque année, ne peut pas le dire. Un événement **Personnalisé** peut donc recevoir un intervalle à la place : **Se répète tous les** avec un nombre, et **…mois ou années** à côté. Avec le jour, le mois et l'année au-dessus, c'est toute la règle - *à partir du 10 mars 2026, tous les 6 mois* - et l'événement tombe le 10 septembre 2026, le 10 mars 2027 et ainsi de suite, le jour du mois étant conservé et ramené au dernier jour d'un mois qui n'a pas de 31.

Ce qui en découle :

- **L'année est nécessaire.** Un intervalle se compte à partir de la date enregistrée, et une date sans année ne donne aucun point de départ - le formulaire le dit plutôt que de deviner.
- **Le numéro d'occurrence compte les pas**, pas les années : la date enregistrée est 0, un intervalle plus tard est 1. Le badge de la carte et `occurrence_number` du capteur se lisent ainsi tous les deux, et les [jalons](../settings/#paramètres-annual-jalons-automatiques) de Personnalisé s'y appliquent comme à tout autre numéro.
- **Pas avec une règle.** *Tous les 6 mois* et *le premier dimanche du mois* sont deux formes différentes de récurrence ; le formulaire refuse les deux à la fois.
- **Le calendrier liste chaque pas de la plage** - un événement semestriel deux fois dans l'année, un événement quinquennal la plupart du temps pas du tout - et la [navigation calendaire](../card-navigation/#navigation-calendaire) de la [carte de tableau de bord](../card/) fait de même quand vous parcourez les mois.
- **Le CSV le porte** sous forme de deux colonnes, `interval` et `interval_unit` - voir [Importer un fichier CSV](../import-csv/).

Le capteur indique `interval` et `interval_unit` comme attributs, absents de tout événement qui n'en a pas. Laisser les deux champs vides garde l'événement à son jour une fois par an, exactement comme avant.
