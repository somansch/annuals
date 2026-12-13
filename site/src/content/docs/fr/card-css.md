---
title: "Variables CSS"
description: "Habiller toutes les cartes Annuals d'un coup."
---

Chaque couleur, taille de police et style de police que l'éditeur de la carte peut régler est aussi une propriété CSS personnalisée, avec une chaîne de repli qui se termine par les variables de thème de Home Assistant. Ainsi :

- Laisser un champ **vide** dans l'éditeur de la carte lui fait hériter de votre **thème** (ou de tout CSS personnalisé) au lieu d'une valeur codée en dur.
- Le régler dans l'éditeur remplace le thème pour cette seule carte, comme tout autre réglage par carte.

Pour habiller toutes les cartes Annuals d'un coup, définissez-les sous les `styles` d'un thème, ou globalement via `card-mod`/du CSS personnalisé ciblant `annuals-card`.

**Nommage.** Chaque variable se lit `--annuals-<scope>-<element>-<property>` :

| Partie | Valeurs |
| --- | --- |
| **scope** | `card` (la carte dans son ensemble), `row` (tout ce qui se trouve dans une ligne de la Liste), `timeline` (les éléments propres à la mise en page Timeline), `status` (les quatre couleurs que partagent les deux mises en page) |
| **element** | le nom du champ lui-même, en toutes lettres - `full-name-type-name`, `day-separator-label`, `vip-badge` |
| **property** | `color`, `background-color`, `size`, `weight`, `style`, `transform`, `decoration`, `spacing`, `width`, `image`, `opacity`, `repeat` |

## Référence

Quand une ligne liste ensemble les propriétés d'une police (`-size` / `-weight` / …), chacune est une variable à part entière, par ex. `--annuals-row-name-size` et `--annuals-row-name-weight`.

La colonne **Depuis** se lit ainsi : **3.0.0** - ce nom exact fonctionne depuis la 3.0.0 ; **3.0.0 · renommé** - la variable existait alors sous un autre nom, voir les tableaux sous [En venant de la 3.0.0](#en-venant-de-la-300) ; **3.1.0** - nouveau, il n'y avait rien à régler auparavant. Une ligne indiquant deux versions a deux moitiés arrivées à des moments différents, et les lignes de badges sont celles à lire attentivement.

### Carte

| Variable | Concerne | Valeur de repli | Depuis |
| --- | --- | --- | --- |
| `--annuals-card-title-color` | Couleur du texte du titre de la carte | hérité | 3.0.0 |
| `--annuals-card-title-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` | Police du titre de la carte | `1.2em` / normal | 3.0.0 · renommé |
| `--annuals-card-no-events-color` | Le [texte sans événement](../card/) | `--secondary-text-color` | 3.1.0 |
| `--annuals-card-no-events-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` | La police de ce texte | hérité / normal | 3.1.0 |
| `--annuals-card-background-color` / `-image` / `-size` / `-repeat` / `-opacity` | Fond de la carte | transparent / aucun | 3.0.0 · renommé |
| `--annuals-card-nav-label-color` | La période sur la barre de [navigation calendaire](../card-navigation/#navigation-calendaire) | `--primary-text-color` | 3.3.0 |
| `--annuals-card-nav-label-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` | La police de cette période | `12px` / `500` | 3.3.0 |
| `--annuals-card-nav-button-color` / `-background-color` | Les flèches, les boutons de mode et le bouton calendrier de la barre | `--secondary-text-color` / `--secondary-background-color` | 3.3.0 |
| `--annuals-card-nav-button-height` | Hauteur, et largeur minimale, de chaque bouton de la barre | `26px` | 3.3.0 |
| `--annuals-card-nav-button-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` | La lettre sur les boutons Jour, Semaine, Mois et Année | `11px` / `500` | 3.3.0 |
| `--annuals-card-nav-active-color` / `-background-color` | Le mode sélectionné, et le bouton calendrier tant que son sélecteur a le focus | `--text-primary-color` / `--primary-color` | 3.3.0 |
| `--annuals-card-add-button-color` / `--annuals-card-edit-button-color` / `--annuals-card-delete-button-color` | Le **+** à côté du titre et le crayon et la corbeille d'une ligne ([Ajouter, modifier et supprimer depuis la carte](../card-navigation/#ajouter-modifier-et-supprimer-depuis-la-carte)) | `--secondary-text-color` | 3.3.0 |
| `--annuals-card-add-button-hover-color` / `--annuals-card-edit-button-hover-color` / `--annuals-card-delete-button-hover-color` | Les trois mêmes tant que le pointeur est dessus ou que le clavier s'y trouve | `--primary-color`, `--error-color` pour la corbeille | 3.3.0 |
| `--annuals-card-add-button-size` / `--annuals-card-edit-button-size` / `--annuals-card-delete-button-size` | La largeur et la hauteur de ces trois boutons ; le symbole suit | `28px` pour le **+**, `26px` pour les deux d'une ligne (`22px` en compact ou minimal, `18px` dans la liste de la timeline) | 3.3.0 |
| `--annuals-card-search-color` / `-background-color` / `-size` | Le [champ de recherche](../card-navigation/#champ-de-recherche) | `--primary-text-color` / `--secondary-background-color` / `12px` | 3.3.0 |

### Statut - partagé par les deux mises en page

| Variable | Concerne | Valeur de repli | Depuis |
| --- | --- | --- | --- |
| `--annuals-status-accent-color` | Événements sans statut particulier | `--primary-text-color` | 3.0.0 · renommé |
| `--annuals-status-today-color` | Événements du jour | `--error-color` | 3.0.0 · renommé |
| `--annuals-status-soon-color` | Événements dans le seuil « bientôt » | `--warning-color` | 3.0.0 · renommé |
| `--annuals-status-past-color` | Événements passés | `--secondary-text-color` | 3.1.0 |

### Ligne - la mise en page Liste

| Variable | Concerne | Valeur de repli | Depuis |
| --- | --- | --- | --- |
| `--annuals-row-icon-color` | Une couleur fixe pour toutes les icônes de ligne | la couleur de statut de la ligne | 3.1.0 |
| `--annuals-row-name-color` + police | [Colonne Nom](../card-list/#colonnes-de-ligne) | hérité / normal | 3.0.0 · renommé |
| `--annuals-row-last-name-color` + police | Colonne Nom de famille | hérité / normal | 3.0.0 · renommé |
| `--annuals-row-full-name-color` + police | Colonne Nom complet | hérité / normal | 3.0.0 · renommé |
| `--annuals-row-type-color` + police | Colonne Type | hérité / normal | 3.0.0 · renommé |
| `--annuals-row-info-name-color` / `--annuals-row-info-type-color` + polices | Les deux lignes dans **Nom + type** | hérité / normal | 3.1.0 |
| `--annuals-row-full-name-type-name-color` / `--annuals-row-full-name-type-type-color` + polices | Les deux lignes dans **Nom complet + type** | hérité / normal | 3.1.0 |
| `--annuals-row-badge-color` / `--annuals-row-badge-background-color` + police | Badge Occurrence, texte et pastille | hérité / `rgba(128, 128, 128, 0.25)` | 3.0.0 · renommé |
| `--annuals-row-when-color` + police | Colonne Compte à rebours | hérité / normal | 3.0.0 · renommé |
| `--annuals-row-date-color` + police | [Colonne Date](../card-settings/#format-de-date) | hérité / normal | 3.0.0 · renommé |
| `--annuals-row-custom-text-color` + police | [Colonne Texte libre](../card-list/#colonnes-de-ligne) | hérité / normal | 3.0.0 · renommé |
| `--annuals-row-date-block-weekday-color` / `-day-` / `-month-` + polices | Les trois lignes du [Bloc de date](../card-list/#colonnes-de-ligne) | couleur de texte secondaire / principale / secondaire | 3.1.0 |
| `--annuals-row-accent-bar-color` / `-width` | La colonne [Barre d'accentuation](../card-list/#colonnes-de-ligne) | la couleur de la ligne / `3px` | 3.1.0 |
| `--annuals-row-calendar-color` + police | Repli commun pour les champs propres à un [événement de calendrier externe](../card-settings/#calendriers-externes) | `--secondary-text-color` | 3.0.0 · renommé |
| `--annuals-row-calendar-time-color` / `-location-` / `-description-` + polices | Ces trois champs, chacun séparément | `--annuals-row-calendar-color` | 3.1.0 |
| `--annuals-row-highlight-past-color` / `-today-` / `-soon-` | Teinte de la ligne par statut | `--secondary-text-color` / la couleur de statut correspondante | 3.0.0 · renommé |
| `--annuals-row-vip-badge-color` / `-background-color` | Badge VIP - l'étoile, et le disque derrière elle | blanc / `--error-color` | 3.1.0 / 3.0.0 |
| `--annuals-row-important-badge-color` / `-background-color` | Badge Important - symbole et disque | blanc / `--annuals-status-soon-color` | 3.1.0 / 3.0.0 |
| `--annuals-row-todo-badge-color` / `-background-color` | Épingle de [tâche](../card-settings/#tâches) - symbole et disque | `--error-color` / transparent | 3.0.0 / 3.1.0 |
| `--annuals-row-day-separator-color` / `-width` / `-style` | Le trait du [séparateur de jour](../card-list/#séparateurs-de-jour-de-semaine-et-de-mois) | `--primary-text-color` / `1px` / pointillés | 3.1.0 |
| `--annuals-row-week-separator-…` / `--annuals-row-month-separator-…` | Les trois mêmes, par échelle | tirets / continu | 3.1.0 |
| `--annuals-row-day-separator-label-color` / `-background-color` + police | L'[étiquette](../card-list/#séparateurs-de-jour-de-semaine-et-de-mois) de ce trait et sa pastille | `--primary-text-color` / le fond de la carte / `0.75em` | 3.1.0 |
| `--annuals-row-week-separator-label-…` / `--annuals-row-month-separator-label-…` | De même, par échelle | comme ci-dessus | 3.1.0 |

Trois autres sont écrites par la carte sur chaque ligne au lieu d'être lues dans un thème, et ne sont listées que pour qu'une règle `card-mod` puisse les lire : `--annuals-row-resolved-icon-color`, `--annuals-row-resolved-bar-color` et `--annuals-row-resolved-text-color` contiennent ce que cette ligne a réellement obtenu au bout de [toute la chaîne](../card-design/#couleurs-des-lignes). Les définir depuis un thème n'a aucun effet.

### Timeline

| Variable | Concerne | Valeur de repli | Depuis |
| --- | --- | --- | --- |
| `--annuals-timeline-header-color` + police | Phrase d'en-tête | hérité / normal | 3.0.0 |
| `--annuals-timeline-tooltip-color` + police | L'infobulle d'un point | `--secondary-text-color` / normal | 3.0.0 |
| `--annuals-timeline-list-color` + police | La liste Détails dépliable | hérité / normal | 3.0.0 |
| `--annuals-timeline-button-color` + police | Bouton Détails / Plus | `--secondary-text-color` / normal | 3.0.0 |
| `--annuals-timeline-line-color` / `-width` / `-style` | L'axe horizontal | `--divider-color` / `4px` / continu | 3.0.0 |
| `--annuals-timeline-divider-color` / `-width` / `-style` | La ligne verticale de séparation passé/futur | `--divider-color` / `4px` / continu | 3.0.0 |
| `--annuals-timeline-vip-badge-color` / `--annuals-timeline-important-badge-color` / `--annuals-timeline-todo-badge-color` | Étoile VIP / symbole Important / épingle de [tâche](../card-settings/#tâches), sur les points et dans l'en-tête et la liste Détails | `--error-color` / `--annuals-status-soon-color` / `--error-color` | 3.0.0 · renommé |

## En venant de la 3.0.0

Toutes les variables sont passées à ce schéma de nommage, un thème écrit pour la 3.0.0 doit donc voir ses noms Annuals mis à jour. Rien n'a changé dans la configuration d'une carte, et aucune carte n'a un autre aspect - seulement les noms que cible un thème ou une règle `card-mod`. Où vous en êtes :

| | |
| --- | --- |
| **83 noms sont inchangés** | chaque `--annuals-row-<field>-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing`, plus `--annuals-card-title-color` et les quatre variables de texte et de ligne de la Timeline. Rien à faire. |
| **40 noms ont changé** | listés ci-dessous. |
| **125 noms sont nouveaux** | marqués *3.1.0* dans la [référence](#référence). |

> **Deux d'entre elles ont changé de sens, pas seulement d'écriture.** En 3.0.0, `--annuals-vip-badge-color` et `--annuals-important-badge-color` coloraient le **disque** derrière le badge, et le symbole posé dessus était toujours blanc. En 3.1.0, les deux moitiés sont séparées, et le nom sans `background` est le **symbole**. Ces deux-là doivent donc devenir `--annuals-row-vip-badge-background-color` et `--annuals-row-important-badge-background-color` - notez le **background** au milieu. Ajouter simplement la portée `row` vous ferait colorer l'autre moitié sans vous en apercevoir. Le badge de tâche n'est pas concerné : son `-color` a toujours désigné le symbole, et le désigne toujours.

**Les 40 changements de nom**

**Les couleurs de statut reçoivent une portée `status`**

| 3.0.0 | 3.1.0 |
| --- | --- |
| `--annuals-accent-color` | `--annuals-status-accent-color` |
| `--annuals-soon-color` | `--annuals-status-soon-color` |
| `--annuals-today-color` | `--annuals-status-today-color` |

**Le titre et le fond de la carte reçoivent une portée `card`**

| 3.0.0 | 3.1.0 |
| --- | --- |
| `--annuals-bg-color` | `--annuals-card-background-color` |
| `--annuals-bg-image` | `--annuals-card-background-image` |
| `--annuals-bg-opacity` | `--annuals-card-background-opacity` |
| `--annuals-bg-repeat` | `--annuals-card-background-repeat` |
| `--annuals-bg-size` | `--annuals-card-background-size` |
| `--annuals-title-decoration` | `--annuals-card-title-decoration` |
| `--annuals-title-size` | `--annuals-card-title-size` |
| `--annuals-title-spacing` | `--annuals-card-title-spacing` |
| `--annuals-title-style` | `--annuals-card-title-style` |
| `--annuals-title-transform` | `--annuals-card-title-transform` |
| `--annuals-title-weight` | `--annuals-card-title-weight` |

**Les champs de ligne reçoivent la portée `row` que leurs propriétés de police avaient déjà**

| 3.0.0 | 3.1.0 |
| --- | --- |
| `--annuals-badge-bg-color` | `--annuals-row-badge-background-color` |
| `--annuals-badge-color` | `--annuals-row-badge-color` |
| `--annuals-calendar-color` | `--annuals-row-calendar-color` |
| `--annuals-date-color` | `--annuals-row-date-color` |
| `--annuals-full-name-color` | `--annuals-row-full-name-color` |
| `--annuals-highlight-past-color` | `--annuals-row-highlight-past-color` |
| `--annuals-highlight-soon-color` | `--annuals-row-highlight-soon-color` |
| `--annuals-highlight-today-color` | `--annuals-row-highlight-today-color` |
| `--annuals-last-name-color` | `--annuals-row-last-name-color` |
| `--annuals-name-color` | `--annuals-row-name-color` |
| `--annuals-row-template` | `--annuals-row-grid-template` |
| `--annuals-row-text-decoration` | `--annuals-row-custom-text-decoration` |
| `--annuals-row-text-size` | `--annuals-row-custom-text-size` |
| `--annuals-row-text-spacing` | `--annuals-row-custom-text-spacing` |
| `--annuals-row-text-style` | `--annuals-row-custom-text-style` |
| `--annuals-row-text-transform` | `--annuals-row-custom-text-transform` |
| `--annuals-row-text-weight` | `--annuals-row-custom-text-weight` |
| `--annuals-text-color` | `--annuals-row-custom-text-color` |
| `--annuals-type-color` | `--annuals-row-type-color` |
| `--annuals-when-color` | `--annuals-row-when-color` |

**Les badges de la Timeline placent la mise en page en tête, comme toutes les autres variables de la timeline**

| 3.0.0 | 3.1.0 |
| --- | --- |
| `--annuals-important-badge-timeline-color` | `--annuals-timeline-important-badge-color` |
| `--annuals-todo-badge-timeline-color` | `--annuals-timeline-todo-badge-color` |
| `--annuals-vip-badge-timeline-color` | `--annuals-timeline-vip-badge-color` |

**Les deux moitiés d'un badge portent désormais le nom de ce qu'elles colorent**

| 3.0.0 | 3.1.0 |
| --- | --- |
| `--annuals-important-badge-color` | `--annuals-row-important-badge-background-color` |
| `--annuals-todo-badge-color` | `--annuals-row-todo-badge-color` |
| `--annuals-vip-badge-color` | `--annuals-row-vip-badge-background-color` |
