---
title: "Jours fériés"
description: "Importer les jours fériés d'un pays, les vacances scolaires, et leurs noms dans votre langue."
---

Trouvez **l'entrée de hub « Paramètres Annuals »** sous **Paramètres → Appareils et services → Annuals**, cliquez sur **Configurer** et choisissez **« Importer des événements » → « Jours fériés »**. Annuals utilise la bibliothèque Python [`holidays`](https://pypi.org/project/holidays/) - déjà une dépendance de cette intégration, pas un téléchargement séparé - qui couvre **plus de 250 pays et territoires et plus de 150 langues** pour les noms des jours fériés, de sorte que les jours fériés de la plupart des pays sont disponibles d'emblée. Le sélecteur propose les 249 d'entre eux que le sélecteur de pays de Home Assistant reconnaît - le Royaume-Uni apparaît comme `GB` (son code ISO) plutôt que sous l'alias `UK` de la bibliothèque, et le Kosovo n'est pas disponible car il n'a aucun code officiel à deux lettres.

L'assistant compte trois étapes :

1. **Pays** - à choisir dans la liste complète que prend en charge la bibliothèque `holidays`.
2. **Ce qu'il faut importer pour ce pays** - cinq choix :
   - **Quelle date** : la **date réelle** de chaque jour férié, la **date observée** dans la pratique, ou les deux comme événements séparés. Par défaut, uniquement la date réelle. De nombreux pays décalent un jour férié tombant un week-end vers un jour ouvré proche - un jour férié fédéral américain tombant un samedi est observé le vendredi précédent.
   - **Quelles parties d'une période de plusieurs jours**, pour les pays qui en ont - voir [Vacances scolaires](#vacances-scolaires-et-autres-périodes-de-plusieurs-jours) ci-dessous.
   - **Régions/provinces** : laissez vide pour les jours fériés nationaux uniquement ; en choisir ajoute les jours fériés propres à ces régions.
   - **Catégories**, comme `public`, `bank`, `school` ou `catholic`. Celles qui sont proposées dépendent entièrement de ce que fournissent les données de ce pays - voir le tableau ci-dessous.
   - **Langue** des noms de jours fériés, elle aussi dépendante du pays.

   Certaines catégories n'existent que pour certaines régions - *Optionnel (femmes)* en Inde ne concerne que l'Himachal Pradesh, les vacances scolaires allemandes dépendent du Land. Choisies sans l'une de ces régions, l'étape le signale et nomme les régions qui en ont, au lieu de continuer pour n'importer rien.
3. **Quels jours fériés** - tous les jours fériés que donnent ces choix, chacun avec sa prochaine date (`Thanksgiving Day - 26.11.2026`), dans l'ordre où ils arrivent, et une case à cocher pour chacun. Seuls ceux qui sont cochés sont importés. Quand plusieurs catégories sont choisies, la catégorie de chaque jour férié suit entre parenthèses. Décocher un jour férié déjà présent dans Annuals le laisse tel quel ; pour supprimer, il y a **Supprimer des événements → Jours fériés**.

Un jour férié observé dans tout le pays est enregistré **une seule fois**, sans région, quel que soit le nombre de régions de ce pays que vous importez ; seuls les jours fériés propres à une région sont gardés par région. Importer la Californie et l'Utah vous donne donc un seul Thanksgiving, plus Cesar Chavez Day pour la Californie et Pioneer Day pour l'Utah.

| Catégorie | Signification |
|---|---|
| Officiel | Jours fériés nationaux légaux |
| Bancaire | Jours de fermeture des banques en particulier |
| Administratif | Administrations et services publics fermés |
| Vacances scolaires | Vacances et congés scolaires (plusieurs jours, par ex. les vacances d'été - voir [Vacances scolaires](#vacances-scolaires-et-autres-périodes-de-plusieurs-jours)) |
| Optionnel | Jours fériés optionnels/facultatifs |
| Optionnel (femmes) | Jours fériés optionnels réservés aux employées (Inde : Himachal Pradesh - Raksha Bandhan, Karwa Chouth, Bhai Duj) |
| Non officiel | Observé, mais sans obligation légale |
| De facto | Observé dans la pratique dans tout le pays, sans statut légal formel (par ex. Suisse, Suède) |
| Demi-journée | Jour férié d'une demi-journée |
| Forces armées | Célébrations propres aux militaires |
| Jour travaillé | Un jour ouvré bien qu'il tombe près d'un jour férié (jour de rattrapage) |
| Catholique / Chrétien / Protestant / Orthodoxe / Juif / Islamique / Hindou / Sabéen / Yézidi | Célébrations religieuses |
| Albanais / Arménien / Bosniaque / Rom / Serbe / Turc / Valaque | Célébrations de communautés ethniques/minoritaires (surtout le calendrier multiethnique de la Macédoine du Nord) |

Les catégories proposées pour un pays donné dépendent entièrement de ce que fournissent les données de la bibliothèque `holidays` pour ce pays - la plupart ne proposent jamais qu'Officiel (et peut-être Bancaire/Vacances scolaires) ; les catégories ethniques et minoritaires ci-dessus sont de rares exceptions propres à un pays.

Relancer l'assistant plus tard pour le même pays (et la même subdivision) met à jour les événements cochés déjà présents au lieu de créer des doublons. Un jour férié que le pays a ajouté depuis apparaît décoché dans la liste - cochez-le pour l'ajouter. Le résultat dit lesquels sont lesquels, par ex. `16 holiday event(s) queued for US (7 new, 9 updated)`. Un jour férié est reconnu par son nom dans la langue par défaut de la bibliothèque, sans tenir compte des majuscules - cette bibliothèque réécrit parfois les majuscules d'un nom et rien d'autre (cinq des dix jours fériés néerlandais ont changé ainsi entre deux versions), ce qui amenait autrefois un réimport à ajouter une seconde copie de chacun. Là où une telle paire existe déjà, le premier démarrage après la mise à jour vers la v3.2.0 garde la graphie avec majuscules, y reporte les noms de jours fériés que vous avez saisis et supprime l'autre, en nommant les deux dans le journal.

Choisir **plusieurs catégories à la fois a toujours donné une seule entrée par jour férié** là où elles couvrent la même date - la bibliothèque classe un jour férié légal aussi bien sous *public* que sous *government*, souvent sous un nom différent dans chacune. Depuis la v3.2.0, cela vaut aussi lorsque les catégories sont importées l'une après l'autre, et par rapport aux catégories déjà importées : **officiel l'emporte**. Un jour férié officiel remplace tout ce qui se trouve à sa date, l'import d'une autre catégorie est ignoré là où quelque chose la couvre déjà, et entre deux catégories non officielles, celle importée en premier reste. Les vacances scolaires de plusieurs jours ne sont pas concernées, pas plus que l'entrée *(observed)* d'un jour férié, volontairement séparée de son entrée littérale.

## Vacances scolaires et autres périodes de plusieurs jours

![Une carte listant le début et la fin des vacances scolaires de deux Länder allemands, ainsi que le début et la fin d'un voyage de plusieurs jours](../../../assets/docs/annuals-card-holiday-school-and-vacation.png)

La plupart des jours fériés ne durent qu'un jour. Pas les vacances scolaires, et l'import les traite comme les périodes qu'elles sont. Trois cases à cocher décident de ce que vous obtenez, dans n'importe quelle combinaison :

| Option | Crée | Par défaut |
|---|---|---|
| **Importer le premier jour des vacances** | `Summer Break (start)` | Activé |
| **Importer le dernier jour des vacances** | `Summer Break (end)` | Désactivé |
| **Importer chaque jour des vacances** | `Summer Break (day 1)` … `(day 45)`, un événement chacun | Désactivé |

Ces suffixes sont traduits dans la langue de Home Assistant - un serveur en allemand écrit `(Beginn)`, `(Ende)`, `(Tag 3)`. Le texte est figé à la création de l'entrée, changer plus tard la langue du serveur ne renomme donc pas les événements que vous avez déjà.

Les options n'apparaissent que pour les pays dont les données contiennent réellement de telles périodes - dans la pratique, la poignée de pays ayant une catégorie **Vacances scolaires**. Tout le reste s'importe exactement comme avant.

**Le premier et le dernier jour sont calculés, pas repris des données.** Un calendrier scolaire ne recense que les jours d'école : les vacances d'automne 2026 de la Bavière y figurent du lun. 2 nov. au ven. 6 nov. Mais l'école s'arrête le vendredi précédent et reprend le lundi suivant, les vacances vont donc en réalité du sam. 31 oct. au dim. 8 nov. - et c'est ce qui est importé. Le premier jour se trouve en remontant le week-end et les jours fériés voisins, le dernier jour en avançant de la même façon. Le week-end vient du pays lui-même au lieu d'être supposé samedi et dimanche, le week-end vendredi/samedi d'Israël donne donc lui aussi les bonnes dates. Un jour férié contigu à une période y est également inclus : des vacances berlinoises listées comme le seul vendredi suivant l'Ascension sont importées du jeu. au dim., parce que ce jeudi est l'Ascension.

**Un même nom peut couvrir plusieurs périodes.** La Bavière classe ses vacances de février et ses vacances de Pâques sous `Oster-/Frühjahrsferien` ; chaque Land allemand classe la fin des vacances de Noël et le début des suivantes sous `Weihnachtsferien`. Les périodes sont donc repérées comme des suites de jours consécutifs et non par leur nom, et une période à cheval sur le Nouvel An reste une seule période au lieu d'être coupée au 1er janvier. Un jour férié *à l'intérieur* d'une période ne la coupe pas non plus, même s'il n'est pas un jour d'école et n'est donc pas listé - les vacances de Pâques du Bade-Wurtemberg contiennent le Vendredi saint, un week-end et le lundi de Pâques. Seul un jour ouvré ordinaire entre les deux en fait deux périodes.

**Les noms composés sont séparés.** Quand deux périodes partagent un même nom composé, chacune reçoit le sien : `Oster-/Frühjahrsferien` devient `Osterferien` et `Frühjahrsferien`, et en anglais `Easter/Spring Break` devient `Easter Break` et `Spring Break`. Les jours fériés que la période contient réellement décident quelle moitié va avec quelle période, jamais l'ordre dans lequel les moitiés sont écrites - la Bavière écrit Pâques en premier, mais c'est sa période *la plus tardive* qui est celle de Pâques, et sa période de février celle du printemps. Une période ne contenant aucun jour férié reçoit la moitié qu'aucun jour férié n'ancre nulle part ; c'est ainsi que les vacances de février de la Bavière et celles de mars de Hambourg deviennent toutes deux `Frühjahrsferien`. Quand une langue construit le composé dans l'autre sens - l'ukrainien et le thaï placent le mot commun en premier et la barre oblique dans la fin - le nom est laissé entier plutôt que mal séparé. Les périodes impossibles à distinguer ainsi gardent le nom composé, numéroté `(2)`, `(3)`.

La capture d'écran ci-dessus est une seule carte qui montre tout cela à la fois - les vacances scolaires de la Bavière et du Bade-Wurtemberg importées avec **premier jour** et **dernier jour** cochés, plus un voyage de plusieurs jours ([Des événements sur plusieurs jours](../one-time/#des-événements-sur-plusieurs-jours)) et, à la ligne *Vacation*, un événement ponctuel ordinaire d'un seul jour, sans suffixe puisqu'il n'y a rien à distinguer. Deux détails méritent d'être signalés :

- **Les deux Länder diffèrent là où ils diffèrent réellement.** Leurs vacances d'automne commencent à une semaine d'écart (24 oct. contre 31 oct.) et leurs vacances de Noël à un jour d'écart (23 déc. contre 24 déc.), elles restent donc des lignes séparées. Mais les deux vacances de Noël *finissent* le même dimanche et, avec *Fusionner les jours fériés communs à plusieurs pays* activé, cette seule ligne liste les deux lieux : `DE (Baden-Württemberg) · DE (Bayern)`. La fusion se fait par partie de période, pas par période.
- **Chaque date est calculée, aucune n'est listée.** Sam. 24 oct., sam. 31 oct., dim. 1er nov., dim. 8 nov. - tous des jours de week-end, aucun un jour d'école, aucun dans la base des jours fériés. Ce sont les jours où l'école s'arrête et reprend réellement.

> **Remarque :** Si vous avez importé des vacances scolaires avec une version antérieure, réimportez le même pays et la même région : ces entrées sont mises à jour sur place et passent du premier jour d'école listé au jour où l'école s'arrête réellement. Rien n'est dupliqué, et rien n'a besoin d'être supprimé au préalable.

## Noms des jours fériés dans votre langue

Chaque jour férié importé garde le nom sous lequel il a été importé. Là où la bibliothèque `holidays` n'a pas de traduction dans votre langue - ou si vous voulez simplement une autre formulation - utilisez **Configurer** sur ce jour férié et choisissez **Nom et traductions** : choisissez une langue, saisissez le nom, c'est fait. Le nom importé est lui aussi modifiable, `Assumption Day` peut donc devenir `Assumption of Mary`.

Un jour de bourse y a deux champs, un par texte : son **Nom**, le statut du marché (`European Central Bank closed`), prérempli avec la formulation d'Annuals dans la langue que vous avez choisie, et son **Motif**, le jour férié sur lequel il tombe (`New Year's Day`). La carte affiche chacun dans la langue de qui la regarde, là où vous en avez écrit un.

Ces noms font l'aller-retour par leur propre CSV, séparé de l'export des événements : **Configurer → Traductions des jours fériés**. Seuls y figurent les jours fériés auxquels vous avez réellement donné un nom. Ses colonnes sont `country,subdivision,category,holiday_key,observed,language,name,status` - pour un jour de bourse, `name` est son motif et `status` son propre nom, pour un jour férié `status` reste vide. Un fichier datant d'avant l'existence de `status` s'importe comme il l'a toujours fait.

Donner le même nom aux versions d'un jour férié dans plusieurs pays permet aussi à la carte de les réunir en une seule ligne - voir [Jours fériés de plusieurs lieux](../card-settings/#jours-fériés-de-plusieurs-lieux).
