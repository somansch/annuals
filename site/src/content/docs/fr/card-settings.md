---
title: "Ce que la carte affiche"
description: "Format de date, compte à rebours, jours fériés de plusieurs lieux, tâches et calendriers externes."
---

## Format de date

**Format de date** (Paramètres → Général) décide comment la [colonne Date](../card-list/#colonnes-de-ligne) écrit la date d'un événement. Huit options, chacune listée dans la liste déroulante sous forme de date réelle plutôt que de nom, vous choisissez donc en regardant le résultat :

| Option | en-US | de |
|---|---|---|
| Court (par défaut) | Aug 11 | 11. Aug. |
| Court, année si nécessaire | Aug 11 / Aug 11, 2027 | 11. Aug. / 11. Aug. 2027 |
| Court avec jour de la semaine | Wed, Aug 11 | Mi., 11. Aug. |
| Numérique | 8/11 | 11.8. |
| Numérique avec année | 8/11/2027 | 11.8.2027 |
| Long | August 11, 2027 | 11. August 2027 |
| Jour de la semaine seul | Wednesday | Mittwoch |
| Complet | Wed, Aug 11, 2027 | Mi., 11. Aug. 2027 |

L'ordre du jour et du mois, les séparateurs et l'écriture du mois viennent des données régionales du navigateur lui-même, chacune des 18 langues a donc ses propres conventions sans que vous ayez rien à configurer. La deuxième option n'ajoute l'année que pour les dates hors de l'année en cours - pratique sur une carte d'événements annuels, où l'année est superflue jusqu'à la seule entrée pour laquelle elle ne l'est pas (un [événement ponctuel](../one-time/#sur-les-cartes-de-home-assistant) dans deux ans, ou un événement qui vient de passer dans la nouvelle année).

Le même réglage pilote l'espace réservé `{date}` des [colonnes Texte libre](../card-list/#colonnes-de-ligne) et **Afficher la date** de la [mise en page Timeline](../card-timeline/), une carte se lit donc de façon cohérente. La date complète révélée en touchant un compte à rebours en est volontairement exclue : son rôle est d'écrire le jour sans ambiguïté, quel que soit le réglage des colonnes.

**Écrire « Aujourd'hui »** (juste en dessous) détermine si la colonne Date écrit « Aujourd'hui » au lieu de la date le jour même de l'événement. Activé par défaut ; désactivez-le pour une carte qui doit se lire comme une simple liste de dates.

## Compte à rebours en semaines et en mois

**Compte à rebours** (Paramètres → Général) décide comment une distance en jours est écrite. **Semaines, mois et années**, la valeur par défaut, garde les jours pour tout ce qui est à moins de deux semaines - *aujourd'hui*, *demain*, *dans 9 jours* - et arrondit ensuite à l'unité qui se lit naturellement : *dans 2 semaines* à 14 jours, *dans 8 semaines* à 55, *dans 2 mois* à 60, *dans 2 ans* à 730. **Jours** donne partout *dans 47 jours* et *il y a 120 jours*, ce que disait toute carte avant l'existence de ce réglage. La formulation est celle du navigateur pour la langue de la carte, *za 3 tygodnie* compte donc les semaines à la manière polonaise sans que la carte ait à savoir comment. Le réglage s'applique partout où la carte compte : la colonne Compte à rebours, l'espace réservé `{when}` et la phrase de la [Timeline](../card-timeline/).

## Jours fériés de plusieurs lieux

Dès qu'une carte contient des jours fériés de plus d'un pays ou d'une région, trois réglages de l'onglet Paramètres → Événements décident de la façon dont cela se lit.

**Fusionner les jours fériés communs à plusieurs pays** réunit un jour férié observé en plusieurs lieux en une seule ligne, en listant les lieux après le nom. **Format de région** écrit une région `US (California)` plutôt que `US (CA)` ; le pays reste un code dans les deux cas.

![Jours fériés de cinq États américains dans une seule carte, les jours fériés communs étant fusionnés en une seule ligne](../../../assets/docs/annuals-card-holiday-joined-2.png)

Les jours fériés nationaux affichent le pays seul (`US`), puisque c'est là qu'ils s'appliquent ; une ligne fusionnée liste chaque lieu dont elle provient (`US (Hawaii) · US (Illinois)`).

**Pays et régions** limite la carte à une partie de ce que vous avez importé. Tous sélectionnés signifie aucun filtre, un pays importé plus tard apparaît donc sans revenir à ce réglage. Notez que les jours fériés nationaux ne portent pas de région ; ne sélectionner que `US (California)` affiche donc les jours fériés propres à la Californie sans les jours fédéraux - ajoutez `US` pour les retrouver.

### Quand la fusion n'a pas lieu

La fusion compare les **noms**, deux lieux qui nomment différemment le même jour restent donc séparés - `Day After Thanksgiving` et `Friday After Thanksgiving` dans la capture d'écran ci-dessus sont le même vendredi. C'est à cela que sert [Nom et traductions](../holidays/#noms-des-jours-fériés-dans-votre-langue) : renommez l'un comme l'autre, et le prochain affichage les fusionne.

D'un pays à l'autre, c'est le cas normal plutôt que l'exception, car la bibliothèque `holidays` porte les noms de chaque pays dans les langues de ce pays - et il n'y a aucune raison qu'un calendrier espagnol ou français soit aussi traduit en allemand. Importez le 15 août de la Bavière, de la Sarre, de l'Espagne, de la France et de l'Italie, et vous obtenez `Mariä Himmelfahrt`, `Asunción de la Virgen`, `Assomption` et `Ferragosto` : un jour férié, cinq entrées, quatre noms différents, donc seules les deux allemandes fusionnent.

Donnez une fois le nom allemand aux trois qui ne sont pas allemandes, et tout l'ensemble se réunit en une seule ligne :

![Un jour férié observé en cinq lieux de quatre pays, fusionné en une seule ligne](../../../assets/docs/annuals-card-holiday-joined.png)

La même astuce convient à un pays dont la bibliothèque ne couvre pas du tout la langue : quel que soit le nom sous lequel il a été importé, vous pouvez lui donner un nom dans chacune des 18 langues, et la carte utilisera celui qui correspond à son propre réglage Langue.

## Tâches

Paramètres → Événements → **Tâches** indique à la carte une ou plusieurs de vos listes `todo.*` existantes. Tout événement ayant encore une tâche ouverte dans l'une d'elles reçoit un petit badge en forme d'épingle sur son icône - un rappel qu'il reste quelque chose à faire, là où vous regardez déjà :

![Badges d'épingle de tâche dans les mises en page Liste et Timeline](../../../assets/docs/annuals-card-todo-tasks.png)

Rien n'a besoin d'être relié à la main. La carte détermine elle-même quelle tâche appartient à quel événement :

- **D'abord la date d'échéance**, toujours. Une tâche sans date d'échéance, ou due un autre jour que l'événement, n'est jamais associée - quoi que dise son texte.
- **Ensuite le texte de la tâche**, en évaluant dans cet ordre le **nom complet**, le **nom**, le **type** et le **numéro d'occurrence** de l'événement. « Acheter un cadeau à Anna Miller » l'emporte donc sur un simple « Acheter un cadeau » qui n'a en commun que la date.
- **Une égalité est laissée de côté.** Si une tâche convient aussi bien à deux événements ce jour-là, elle n'est associée à aucun plutôt que devinée - le badge n'apparaît que là où la carte est réellement sûre.

Cela s'accorde naturellement avec le suivi optionnel des tâches du [blueprint de rappel](../blueprint/) fourni, qui écrit déjà la date et le nom de l'événement dans chaque tâche - mais les tâches écrites à la main fonctionnent exactement aussi bien, tant que la date d'échéance est juste.

**Terminer depuis la carte** (activé par défaut, même section) : cliquer sur l'icône d'un événement portant un badge demande confirmation, puis marque toutes les tâches ouvertes de cet événement comme terminées. Fonctionne sur l'icône de ligne en mise en page Liste, et sur l'icône d'en-tête et la liste Détails dépliée en [mise en page Timeline](../card-timeline/). Désactivez-le pour laisser le badge en simple indication. Le badge sur un point de l'axe de la Timeline n'est de toute façon qu'un affichage, puisque cliquer sur un point ouvre déjà son infobulle.

![Cliquer sur l'icône d'un événement portant un badge pour terminer sa tâche depuis la carte](/annuals/docs/annuals-card-todo-tasks.gif)

**Tâches ouvertes uniquement** (Mise en page → Général → **Afficher / Masquer**) fait de la même association un filtre : seuls les événements ayant encore une tâche ouverte sont affichés. Il restreint les bascules voisines **VIP uniquement** / **Important uniquement** au lieu de s'y ajouter - ces deux-là se combinent entre elles comme « l'un ou l'autre », et celui-ci s'applique ensuite par-dessus ; les trois activés signifient donc « les événements VIP ou Importants pour lesquels il reste quelque chose à faire ». Comme les deux autres, il ne restreint que les événements d'Annuals : un événement d'un [calendrier externe](#calendriers-externes) intégré ne peut jamais porter une tâche visible par la carte, il reste donc dans la liste au lieu d'être écarté par un test qu'il ne pourrait jamais réussir.

L'icône et les couleurs du badge se trouvent avec les autres badges sous Mise en page → Mise en évidence : une bascule **Tâches à faire**, l'icône MDI à utiliser (`mdi:pin` par défaut), et des couleurs séparées pour Liste/Timeline (le rouge du thème par défaut) - exactement les mêmes réglages que pour VIP et Important.

## Calendriers externes

Paramètres → Événements → **Calendriers externes** vous permet d'intégrer une ou plusieurs de vos entités `calendar.*` Home Assistant existantes (Google, CalDAV, un calendrier local, le calendrier d'une autre intégration, ...) à côté des événements d'Annuals, dans la même carte. Contrairement à un événement Annuals, un événement de calendrier externe apparaît à sa date réelle - pas à une « prochaine occurrence » annuelle - et, au sein d'un jour partagé avec d'autres événements, se trie selon sa propre heure (d'abord les événements sur la journée entière, puis ceux avec horaire, du plus tôt au plus tard) ; un événement Annuals se trie comme s'il durait la journée entière, sauf s'il s'agit d'un [événement ponctuel avec une heure](../one-time/#une-heure-dans-la-journée).

Choisissez autant de calendriers que vous voulez dans le sélecteur d'entités ; les événements de chacun situés dans la fenêtre de jours configurée de la carte (`days_ahead`/`days_past`/`soon_days`, comme pour tout le reste) sont repris automatiquement - pas d'étape d'import, pas d'entrée séparée, et aucun effet sur les filtres `types`/`categories`/VIP/Important d'Annuals, qui ne s'appliquent simplement pas à un événement de calendrier.

Une entrée couvrant plusieurs jours - des vacances dans un calendrier familial partagé, une conférence, des vacances scolaires - suit **Événements sur plusieurs jours** (Paramètres → Événements), le même réglage qu'un [événement ponctuel avec une date de fin](../one-time/#des-événements-sur-plusieurs-jours) : son premier jour, son dernier jour, les deux, ou une ligne par jour. Chaque ligne dit de quelle partie il s'agit, *Séjour au ski (début)* / *(fin)* / *(jour 3)*, dans la langue de la carte. Une entrée sur la journée entière est lue comme Home Assistant la rapporte, sa fin étant le lendemain matin - une entrée du lundi au vendredi compte donc cinq jours, pas six - et une entrée avec horaire qui passe minuit compte les jours qu'elle touche réellement, en gardant son heure de début sur la première ligne et son heure de fin sur la dernière. Un rendez-vous ordinaire, qui commence et finit le même jour, reste inchangé.

Pour afficher la plage horaire, le lieu ou la description propres à un événement de calendrier :

- **Mise en page Liste** : ajoutez une colonne **Heure**, **Lieu** et/ou **Description** ([Colonnes de ligne](../card-list/#colonnes-de-ligne)), ou utilisez les trois mêmes bascules directement dans le champ Type (le groupe **Calendriers externes uniquement** sous [Colonnes de ligne](../card-list/#colonnes-de-ligne)) - dans les deux cas, elles restent vides pour un événement qui n'a rien de tout cela.
- **Mise en page Timeline** : activez **Afficher l'heure** / **Afficher le lieu** / **Afficher la description** (Mise en page → Timeline → Options) - chacune s'ajoute dans la même parenthèse finale qu'utilise déjà **Afficher la date**, par ex. « ... est dans 3 jours (15:00–16:00 · Domicile · Point hebdomadaire) ». Les quatre sont des bascules indépendantes ; n'importe quelle combinaison (ou aucune) peut être activée à la fois.

L'icône d'un événement de calendrier vient de l'icône du calendrier source. La couleur de son point/texte suit la **Couleur du calendrier** propre à ce calendrier précis - chaque calendrier intégré garde sa propre couleur au lieu d'en partager une. Son texte de « type » - partout où une ligne ou une phrase de la Timeline en afficherait un - est par défaut le nom du calendrier source, par ex. « Réunion d'équipe - Famille », de la même façon qu'un événement Annuals affiche « Anna - Anniversaire » (désactivez cela avec la bascule **Nom du calendrier** quand Heure/Lieu/Description en disent déjà assez).

Heure, Lieu et Description ont chacun leur propre ligne sous **Champs de calendrier externe** dans l'onglet Design, que le champ se trouve dans une colonne à lui ou directement dans une colonne Type, une longue description peut donc être réduite sans rétrécir l'heure au-dessus. Les trois prennent par défaut la couleur de texte secondaire du thème. Les distinguer des champs Annuals voisins suffit généralement pour reconnaître d'un coup d'œil une entrée de calendrier intégré d'un événement Annuals, sans ajouter de colonne pour le dire. Le groupe n'apparaît que lorsqu'un calendrier est réellement intégré.

## Ce qui est passé

**Ce qui est passé disparaît** (Paramètres → Période) retire de la carte un événement du jour une fois son heure de fin passée. Un rendez-vous de 14 h à 15 h disparaît à 15 h, et un événement avec un début mais sans fin dès qu'il commence. La ligne s'en va d'elle-même : la carte programme une minuterie pour cette minute au lieu d'attendre qu'autre chose la redessine, un tableau de bord laissé ouvert reste donc à jour.

Seuls les événements avec une heure sont concernés - les rendez-vous d'un [calendrier externe](#calendriers-externes), et un événement Annuals auquel une **Heure** a été donnée. Un événement sur la journée entière reste jusqu'à la fin du jour, comme il l'a toujours fait, et tout ce qui se trouve un autre jour également. Tant qu'une période est affichée par la [Navigation calendaire](../card-navigation/#navigation-calendaire), toute la période est montrée dans tous les cas, jours passés compris.

Activé dès le départ. Désactivé, les événements du jour restent jusqu'à minuit.
