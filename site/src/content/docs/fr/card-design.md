---
title: "Couleurs et animations"
description: "Les couleurs par élément, par type d'événement et par statut, et les animations des icônes."
---

## Couleurs des lignes

Sans réglage, la couleur d'une ligne dit à quel point son événement est proche : les lignes ordinaires prennent la couleur **Accent**, celles du jour **Aujourd'hui**, et les prochains jours **Bientôt**. Tout ce qui suit est une chaîne où chaque étape remplace la précédente, vous pouvez donc aller aussi loin que vous voulez et vous arrêter là :

1. **Les valeurs par défaut de la carte** - ce avec quoi s'affiche une carte non modifiée.
2. **Design** - la couleur de chaque élément d'une ligne (Mise en page → Design) : le bloc Icône, la Barre d'accentuation, le nom, le type, le compte à rebours, etc. Réglée ici, elle s'applique à toutes les lignes.
3. **Types d'événements** - activez **Mettre en forme les lignes par type d'événement** (Mise en page → Design), et chaque type remplace Design pour ses propres lignes.
4. **Statut de l'événement** - les blocs **Événements passés**, **Aujourd'hui** et **Bientôt** (Mise en page → Mise en évidence) remplacent les deux, pour les lignes dans cet état.

**Mettre en forme les lignes par type d'événement** donne à chaque type d'événement - et à chaque [calendrier intégré](../card-settings/#calendriers-externes), qui relève de son calendrier plutôt que d'un type partagé - un bloc à lui, replié sur la ligne qui le nomme. En mise en page Liste, chaque bloc porte quatre réglages, chacun derrière son propre interrupteur - **Icône**, **Barre d'accentuation** et **Ligne entière**, qui ouvrent le bloc, chacun avec un **i** disant ce qu'il colore et chacun faisant apparaître sa propre ligne de couleur juste en dessous - le bloc reste donc aussi court que ce que vous utilisez réellement :

| Réglage | Colore |
| --- | --- |
| **Couleur de toute la ligne** | le texte de la ligne, son icône et sa barre d'accentuation ensemble |
| **Couleur de la barre d'accentuation** | uniquement la colonne [Barre d'accentuation](../card-list/#colonnes-de-ligne) - listé tant que cette colonne est utilisée |
| **Couleur de l'icône** | uniquement l'icône en tête de ligne |
| **Animation de l'icône** | les icônes de ce type - Pulsation, Rebond, Secousse, Rotation ou Clignotement |

La mise en page Timeline n'a ni ligne à teinter ni barre à colorer, ses blocs portent donc **Couleur du texte de l'entrée** (la phrase d'en-tête et la ligne de l'événement dans la liste Détails), **Couleur de l'icône** (le point, et les glyphes dans l'en-tête et la liste Détails) et la même **Animation de l'icône**.

Chaque champ de couleur est vide par défaut, ce qui signifie « la couleur propre de ce type » - celle dans laquelle la Timeline dessine ses points - et la pastille de chaque champ montre un aperçu de cette couleur, une ligne non modifiée montre donc déjà ce qu'elle affichera. Chaque calendrier intégré commence avec la couleur que Home Assistant enregistre lui-même pour cette entité de calendrier, deux calendriers se distinguent donc avant toute configuration.

**Statut de l'événement** (Mise en page → Mise en évidence) a le dernier mot. Trois blocs - **Événements passés**, **Aujourd'hui**, **Bientôt** - chacun avec une **Couleur de fond** (une teinte sur toute la ligne), une **Couleur de tout le texte**, une **Couleur de la barre d'accentuation**, une **Couleur de l'icône** et une **Animation de l'icône**. Chacun des quatre derniers porte un simple interrupteur : désactivé, le réglage se replie et la ligne prend ce qui s'appliquait avant lui - la couleur du type d'événement là où *Mettre en forme les lignes par type d'événement* est activé, la valeur par défaut de Design là où il ne l'est pas. Aujourd'hui et Bientôt commencent avec leurs couleurs remplacées, et c'est ce qui les fait ressortir ; Événements passés ne remplace rien, et aucun statut ne commence avec une animation, puisque toute animation commence sur *Aucune* et qu'un champ ouvert qui ne change rien n'est qu'une ligne en travers du chemin. La Timeline a les mêmes blocs, moins *Couleur de fond* et *Couleur de la barre d'accentuation* - elle n'a ni l'une ni l'autre.

## Animations des icônes

Une icône peut porter une animation en boucle - **Pulsation**, **Rebond**, **Secousse**, **Rotation** ou **Clignotement** - et elle suit la même chaîne que les couleurs, vous pouvez donc en régler une pour toute la carte puis la remplacer là où cela compte :

1. **Mise en page → Design → Icône → Animation** règle une animation pour toutes les icônes de la carte.
2. Chaque **type d'événement** peut la remplacer, sur sa propre ligne *Animation de l'icône* sous [Mettre en forme les lignes par type d'événement](#couleurs-des-lignes) - de même que chaque [calendrier intégré](../card-settings/#calendriers-externes), sous la même ligne.
3. Chaque **statut d'événement** peut remplacer les deux, sur sa propre ligne *Animation de l'icône* sous Mise en page → Mise en évidence.

Les trois s'appliquent aussi bien en mise en page Liste qu'en Timeline. Chaque étape commence sur *Aucune*, rien ne s'anime donc tant que vous ne le demandez pas - pratique pour faire ressortir d'un coup d'œil les événements du jour ou à venir :

![Animation de pulsation sur l'icône d'un jour férié à venir](/annuals/docs/holiday_small_animated.gif)

## Exemple

Tout ce que la carte dessine peut se régler dans son éditeur, élément par élément : les couleurs du nom, du type, du badge, de la date et de l'icône d'une ligne, leurs tailles de police et leurs styles gras/italique/souligné/majuscules, les teintes pour passé, aujourd'hui et bientôt, le fond de la carte, les colonnes dont se compose une ligne et dans quel ordre, et de même pour la Timeline, l'Agenda et la ligne minimale. Pas de YAML, pas de card-mod, pas de CSS - et ce qu'une carte ne règle pas suit le thème de votre Home Assistant, une carte non modifiée s'intègre donc d'elle-même.

![Cinq lectures entièrement remises en forme dans l'éditeur - une liste, un agenda, une ligne minimale, une Timeline et une ligne Compact, chacune avec ses propres couleurs, polices, badges et mises en évidence - avec les icônes d'événements animées](/annuals/docs/annuals-card-presets-custom.gif)

Cinq lectures, les mêmes événements, rien en commun que les données. Pour habiller tout un tableau de bord d'un coup plutôt que carte par carte, chacun de ces réglages est aussi une [variable CSS](../card-css/).
