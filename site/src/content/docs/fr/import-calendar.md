---
title: "Importer un calendrier ou des contacts"
description: "Reprendre des événements depuis un calendrier ICS ou un fichier vCard."
---

## Calendrier ICS

1. **Téléversez** le fichier `.ics`. Seules les entrées sur la journée entière sont lues ; les entrées avec horaire (qui ne ressemblent pas à un anniversaire) sont ignorées automatiquement.
2. **Paramètres** - trois, tous optionnels :
   - **Inverser prénom/nom pour toutes les entrées à la fois**, pour un calendrier source qui indique le nom de famille en premier.
   - **Utiliser l'année trouvée dans la description de chaque entrée plutôt que sa date de début.** De nombreux calendriers « Anniversaires » exportés donnent à chaque événement une même année fictive et cachent la vraie année de naissance dans le texte de la description, par ex. « born 1985 ». Cette option y cherche une année plausible et l'utilise dès qu'elle en trouve une, sinon l'année de la date de début.
   - Le **type d'événement** sous lequel importer - Anniversaire par défaut.
3. **Vérification** - chaque entrée, une page à la fois pour les grandes listes de contacts, avec la séparation prénom/nom proposée (coupée à la dernière espace, par ex. « Anna Maria Miller » → prénom « Anna Maria », nom « Miller ») et l'anniversaire lui-même, le tout prérempli et modifiable, plus une case à cocher pour écarter toute entrée dont vous ne voulez pas. Un champ **Revenir à la page précédente** en haut ramène à la page précédente, ou à l'étape Paramètres depuis la première page, sans rien perdre de ce qui a été saisi. Les libellés des champs de cette page sont affichés uniquement en anglais, quel que soit votre paramètre de langue.

Si le jour/mois et le nom d'une entrée correspondent à un événement que vous avez déjà (du même type), elle est signalée comme doublon possible directement à l'étape de vérification, avec le nom de l'entrée existante - laissez la case « créer comme nouvelle entrée » décochée pour mettre à jour cette entrée plutôt que d'en ajouter une seconde, ou cochez-la pour avoir les deux côte à côte.

Comme pour l'import CSV, relancer l'opération plus tard pour le même calendrier met à jour sur place les entrées qui correspondent exactement (par type + jour/mois + nom) au lieu de créer des doublons - et tout ce que l'étape de vérification n'a pas repéré peut toujours être corrigé ensuite via le bouton **Configurer** de l'entrée, comme pour tout événement ajouté à la main.

## Fichier vCard (.vcf)

Trouvez **l'entrée de hub « Paramètres Annuals »**, cliquez sur **Configurer** et choisissez **« Importer des événements » → « vCard »** - un choix entre deux branches s'ouvre d'abord :

- **Importer les anniversaires** - l'assistant est identique à l'import ICS - téléversement, puis paramètres (inverser prénom/nom, choisir le type d'événement), puis la vérification page par page avec nom/date modifiables, la détection des doublons, le choix entre « créer comme nouvelle » et « mettre à jour l'existante », et le champ **Revenir à la page précédente**. Seuls les contacts avec un anniversaire renseigné sont lus - tout le reste est ignoré.
- **Importer d'autres dates (dates commémoratives, ...)** - lit toutes les dates d'un contact *sauf* l'anniversaire : le champ standard « Anniversary », ainsi que toute date à étiquette personnalisée que votre application de contacts permet d'ajouter par contact (par ex. « Anniversary », « Other », ou une étiquette saisie à la main). Comme elles ne sont pas toutes du même genre d'événement, il n'y a pas de type unique à choisir d'avance - l'étape des paramètres ne propose que l'inversion des noms, et chaque entrée de la vérification a son propre sélecteur de type d'événement, réglé par défaut sur Anniversaire de mariage pour tout ce qui porte l'étiquette « Anniversary » et sur Personnalisé sinon (l'étiquette détectée est affichée avec chaque entrée, une mauvaise supposition se repère et se corrige donc facilement).

Relancer l'une ou l'autre branche plus tard pour les mêmes contacts/dates met à jour sur place les entrées qui correspondent exactement, comme pour l'import ICS/CSV.
