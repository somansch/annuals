---
title: "L'éditeur visuel"
description: "Comment l'éditeur est organisé, et pourquoi il n'affiche qu'une partie de lui-même."
---

![Éditeur visuel de la carte Annuals](../../../assets/docs/annuals-card-editor.png)

L'éditeur est divisé en deux panneaux. **Paramètres** contient ce que la carte affiche - **Général** (titre, langue, format de date), **Événements** (quels types inclure, jours fériés, tâches, calendriers externes) et **Période** (jours à l'avance, jours passés, le seuil « bientôt »). **Mise en page** contient son apparence - **Général** (liste ou timeline, et les filtres d'événements), **Vue liste** (les colonnes de ligne, les séparateurs, les actions au toucher), **Timeline**, **Design** (un bloc par élément : sa couleur, sa police, son style), **Mise en évidence** (les badges et les couleurs par statut) et **Fond de carte**.

Cela fait beaucoup de réglages, et un formulaire les listant tous à la fois serait inutilisable. L'éditeur n'affiche donc que ce que votre carte peut réellement utiliser, et rien d'autre. Dans les onglets **Design** et **Mise en évidence**, chaque bloc se replie en outre sur une seule ligne : l'onglet liste ce qui peut être réglé, et cliquer sur une ligne l'ouvre - la couleur et la police d'un élément dans Design, les couleurs d'un type d'événement ou d'un calendrier intégré plus bas dans ce même onglet, l'icône et les couleurs d'un badge ou les couleurs propres d'un statut dans Mise en évidence. En ouvrir une ferme la précédente. Les interrupteurs placés sur une telle ligne continuent de fonctionner comme interrupteurs, un badge s'active et se place donc toujours depuis la ligne qui le nomme. Un réglage apparaît quand l'une de ces deux choses est vraie :

- **Les données existent.** Les réglages Heure, Lieu et Description attendent qu'un [calendrier externe](../card-settings/#calendriers-externes) soit intégré ; le filtre et le badge de tâche attendent une [liste de tâches](../card-settings/#tâches) ; les réglages des jours fériés attendent que les jours fériés fassent partie des types d'événements sélectionnés, et chaque type d'événement n'a son propre bloc que tant que ce type est sélectionné.
- **La fonction est activée.** Un champ de couleur apparaît quand son propre interrupteur est activé ; le bloc de la Barre d'accentuation apparaît quand cette colonne est dans la ligne ; les trois lignes du Bloc de date apparaissent avec la colonne Bloc de date ; tous les réglages propres à la liste disparaissent en mise en page Timeline, et inversement ; et tout le panneau Timeline se réduit à une note d'une ligne tant que la carte est en mise en page Liste.

Deux règles évitent que cela ne masque quelque chose dont vous avez encore besoin. **Tout ce que vous avez réellement configuré reste visible**, même après la disparition de sa source - retirez une liste de tâches, et les réglages de tâches que vous aviez faits sont toujours là, prêts pour la suivante. Et un `{placeholder}` dans une [colonne Texte libre](../card-list/#colonnes-de-ligne) compte comme une utilisation de ce champ, `{name} turns {occurrence}` garde donc les entrées Nom et Occurrence listées dans Design.

Chaque ligne porte un **« i »** avec une phrase sur ce qu'elle fait, vous n'avez donc jamais à deviner d'après le seul libellé.

## Où trouver quoi

| Où dans l'éditeur | Décrit dans |
| --- | --- |
| Paramètres → **Général** | Le titre de la carte, une section **Boutons** pour le [+ et le crayon et la corbeille de la ligne](../card-navigation/#ajouter-modifier-et-supprimer-depuis-la-carte), puis **Texte et format** : le [texte sans événement](../card/), le [Format de date](../card-settings/#format-de-date), la Langue et le Compte à rebours |
| Paramètres → **Événements** | [Jours fériés de plusieurs lieux](../card-settings/#jours-fériés-de-plusieurs-lieux), [Tâches](../card-settings/#tâches), [Calendriers externes](../card-settings/#calendriers-externes) |
| Paramètres → **Période** | [**Ce qui est passé disparaît**](../card-settings/#ce-qui-est-passé), jours à l'avance, jours passés et le seuil « bientôt » - un interrupteur et trois simples champs numériques ; avec la [Navigation calendaire](../card-navigation/#navigation-calendaire) activée, ils façonnent la liste avec laquelle la carte s'ouvre, et une période atteinte en feuilletant les ignore tous sauf le seuil |
| Mise en page → **Général** | Le choix de la mise en page, et les filtres VIP / Important / tâches ouvertes |
| Mise en page → **Vue liste** | [Navigation calendaire](../card-navigation/#navigation-calendaire), [Colonnes de ligne](../card-list/#colonnes-de-ligne), [Séparateurs de jour, de semaine et de mois](../card-list/#séparateurs-de-jour-de-semaine-et-de-mois), [Comportement au clic et au toucher](../card-list/#comportement-au-clic-et-au-toucher), ainsi que le repli et *Minimal* sous [Taille de la carte](../card/#taille-de-la-carte) |
| Mise en page → **Timeline** | [Mise en page Timeline](../card-timeline/) |
| Mise en page → **Design** et **Mise en évidence** | [Couleurs des lignes](../card-design/#couleurs-des-lignes), [Animations des icônes](../card-design/#animations-des-icônes) - et, à travers eux, la couleur et la police propres de chaque élément, plus un bloc **Boutons** pour la [taille, l'icône et la couleur des trois boutons](../card-navigation/#ajouter-modifier-et-supprimer-depuis-la-carte) |
| Mise en page → **Fond de carte** | Une couleur, une image, son dimensionnement et son opacité, le tout derrière un seul interrupteur |
