---
title: "La carte"
description: "Ajouter la carte, sa langue, sa taille, et la carte Calendrier de Home Assistant."
---

Annuals fournit sa propre carte Lovelace (`custom:annuals-card`). Il n'y a pas de paquet frontend séparé à installer : elle est livrée avec l'intégration et s'enregistre automatiquement.

Ajoutez-la à un tableau de bord de la façon habituelle - recherchez « Annuals Card » dans le sélecteur de cartes - ou ajoutez-la **Par entité**. Y choisir un capteur d'événement Annuals, l'un des calendriers d'Annuals ou tout autre calendrier propose la carte parmi les suggestions, déjà configurée pour ce que vous avez choisi.

Tout le reste se règle dans l'éditeur visuel, sans YAML : quels types d'événements afficher, la période, les filtres VIP et Important, l'apparence de chaque élément d'une ligne, l'aspect des lignes passées, du jour et « bientôt », et en option une image ou une couleur de fond. Si vous avez importé la date réelle *et* la date observée d'un jour férié, **Préférer la date observée** (Paramètres → Événements) réunit la paire en une seule entrée - le suffixe « (observed) » disparaît et le doublon est masqué.

Le texte de l'interface de la carte (pas les entités ni les formulaires de l'intégration, qui suivent le paramètre de langue de votre serveur) suit **la langue de votre profil personnel** - le réglage **Langue** de votre page de profil (cliquez sur votre nom en bas de la barre latérale) - et existe dans les mêmes 18 langues que le reste de l'intégration.

Pour remplacer cela carte par carte, réglez **Langue** (Paramètres → Général) sur l'un de ces 18 codes de langue : la carte se lit alors de la même façon pour tous ceux qui la voient, quel que soit le profil qui la regarde - utile pour une tablette murale, un tableau de bord familial partagé, ou simplement une carte que vous voulez dans une langue précise. Cela couvre à la fois le texte de la carte et le format de ses dates et heures, les deux ne se retrouvent donc jamais dans des langues différentes. Laissée sur **Automatique**, chacun continue de voir sa propre langue, exactement comme avant. L'*éditeur* de la carte reste toujours dans la langue de votre profil, fixer une carte sur une langue que vous ne lisez pas ne vous laisse donc jamais coincé dans un formulaire dont vous ne retrouvez pas la sortie. Une langue manque ? Le lien **« Votre langue manque ? »** juste en dessous ouvre une demande de fonctionnalité préremplie à ce sujet.

**Texte sans événement** (Paramètres → Général) est ce que la carte écrit à la place de la liste quand elle n'a rien à afficher. Laissé vide, il reste la phrase intégrée, traduite dans la langue dans laquelle la carte est lue - de la même façon qu'un **Titre de la carte** vide garde celui par défaut. Son apparence se trouve sous Mise en page → **Design**, dans un bloc juste sous Titre de la carte : une couleur, une taille et les quatre bascules de style, comme tout autre élément. Les deux mises en page retombent sur la même phrase, le bloc est donc toujours listé au lieu de dépendre des colonnes de ligne.

Une intégration, six façons de lire les mêmes événements - la vue Liste, la Timeline, une carte Compact d'une ligne, la ligne Minimal, les tâches suivies, et une liste de style Agenda :

![Six lectures des mêmes événements côte à côte : la liste avec son champ de recherche, la Timeline, une carte Compact d'une ligne, la ligne Minimal, les tâches suivies, et un Agenda dont la barre de navigation calendaire surmonte un bloc de date par jour](../../../assets/docs/annuals-card-summary.png)

## Taille de la carte

Une carte dans une vue **Sections** peut être redimensionnée : ouvrez son éditeur, choisissez l'onglet **Mise en page**, et un curseur règle la largeur en douzièmes de la section tandis que l'autre règle la hauteur en lignes de 56px. La carte prend exactement ce qu'on lui donne. La hauteur suit le contenu tant que vous ne fixez pas un nombre de lignes - **Hauteur automatique** - parce que c'est ce qu'est cette carte : une liste aussi longue que les événements qu'elle contient. Fixée plus courte que ses événements, la liste défile dans la hauteur dont elle dispose.

Le minimum est **une ligne**, et **six colonnes sur douze** en mise en page Liste : en dessous d'environ 240px, les lignes commencent à déborder de leur propre largeur et les noms passent à la ligne jusqu'à ce que la carte soit deux fois plus haute. La **Timeline** en demande quatre, puisqu'elle est un seul axe horizontal qui tient encore bien à une largeur beaucoup plus faible.

![Une haute carte en liste repliée après cinq événements avec un chevron en dessous, une carte Timeline, et une carte haute d'une ligne affichant un seul événement](../../../assets/docs/annuals-card-flexible-sizing.png)

**Replier le reste** (Mise en page → **Vue liste**) n'affiche que les premiers événements et place le reste derrière un chevron, **Événements affichés** disant combien se trouvent avant lui - trois, sauf indication contraire. Le reste n'est pas construit du tout tant que le chevron n'est pas touché, une longue liste derrière le pli ne coûte donc rien. Le chevron se trouve sous la liste et non dedans, et reste en place pendant que la liste défile au-dessus. Le toucher est un affichage, pas un réglage : ce n'est jamais écrit dans le tableau de bord, déplier une carte sur votre téléphone ne la déplie donc pas pour tous les autres. Mise en page Liste uniquement - la [Timeline](../card-timeline/) a déjà son propre **Détails** sous l'axe.

**Minimal (une ligne, bords réduits)** se trouve juste sous *Compact* dans ce même onglet, et est proposé tant que Compact est activé. Il réduit les bords de la carte de 16px à 6px et l'espacement propre de la ligne de 6px à 2px, ce qui permet à une seule ligne de tenir dans une carte haute d'une ligne de grille - les bords habituels en prennent à eux seuls plus de la moitié, et une ligne avec une icône a besoin de 42px sur les 56. La ligne est centrée dans la hauteur restante au lieu d'être accrochée au bord supérieur. Les deux réductions sont faites pour une carte affichant **un seul événement** : au-delà, le reste est coupé ou il faut faire défiler, exactement comme avant.

## Carte Calendrier native

Ajoutez une **carte Calendrier** pointant sur une ou plusieurs des entités `calendar.annuals_<type>` pour une vue de calendrier native :

![Les calendriers par type](../../../assets/docs/calendars.png)

**Les entités `calendar.annuals_*` d'Annuals fonctionnent exactement comme n'importe quel autre calendrier Home Assistant** - placez-les dans la carte Calendrier native, ou dans toute autre carte personnalisée qui prend en charge les entités de calendrier. **Ou dans l'autre sens :** utilisez la carte de tableau de bord d'Annuals et intégrez vos calendriers *existants* (Google, CalDAV, calendrier local, ...) à côté des événements d'Annuals dans la même carte - voir [Calendriers externes](../card-settings/#calendriers-externes).
