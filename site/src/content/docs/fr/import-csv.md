---
title: "Importer un fichier CSV"
description: "Les colonnes du fichier, le réimporter, et importer à intervalles planifiés."
---

Trouvez **l'entrée de hub « Paramètres Annuals »** sous **Paramètres → Appareils et services → Annuals**, cliquez sur **Configurer** et choisissez **« Importer des événements » → « CSV »**. L'import est pratique pour reprendre d'un coup toute une liste de contacts au lieu d'ajouter les événements un par un.

Le fichier a besoin d'une ligne d'en-tête avec ces colonnes :

| Colonne | Obligatoire | Description |
|---|---|---|
| `name` | Oui | À qui ou à quoi se rapporte l'événement. |
| `type` | Oui | L'une des clés anglaises internes, sans distinction de casse : `birthday`, `anniversary`, `name_day`, `wedding_anniversary`, `memorial`, `pet_birthday`, `work_anniversary`, `custom`, `one_time`. Toujours en anglais, quel que soit votre paramètre de langue - les libellés traduits ne sont pas acceptés ici. |
| `day`, `month` | Oui | La date récurrente. |
| `year` | Non, sauf pour `one_time` où elle est obligatoire | Laissez vide si elle est inconnue - non autorisé pour les lignes `one_time`, voir [Ajouter un événement](../events/). |
| `icon` | Non | Le nom d'une icône MDI (par ex. `mdi:cake-variant`) pour remplacer celle par défaut du type. |
| `vip` | Non | Accepte `1`/`true`/`yes`/`y`/`x` (peu importe la casse) pour marquer l'événement VIP. Sinon, laissez vide ou omettez la colonne. |
| `deceased` | Non | Les mêmes valeurs que `vip`, pour `birthday`, `name_day`, `pet_birthday` et `wedding_anniversary` : un jour d'une personne décédée - voir [Jours de personnes décédées](../special-days/#jours-de-personnes-décédées). Ignoré pour tous les autres types. |
| `last_name` | Non | Gardé séparé de `name` - voir [Ajouter un événement](../events/). |
| `end_date` | Non | Lignes `one_time` uniquement - une date ISO `YYYY-MM-DD` postérieure à celle de la ligne, qui en fait un événement sur plusieurs jours (voir [Des événements sur plusieurs jours](../one-time/#des-événements-sur-plusieurs-jours)). |
| `nth`, `weekday` | Non | Lignes `custom` uniquement, et seulement les deux ensemble - la règle de récurrence décrite sous [Des dates qui sont une règle, pas un jour](../events/#des-dates-qui-sont-une-règle-pas-un-jour). `nth` va de `1` à `4`, ou vaut `-1` pour le dernier du mois ; `weekday` va de `0` pour lundi à `6` pour dimanche. Le `month` de la ligne est le mois auquel la règle s'applique, et son `day` n'est alors pas lu. |
| `person` | Non | Les sept types annuels uniquement - l'identifiant d'une entité `person.*` dont la photo représente l'événement, voir [Ajouter un événement](../events/). |
| `interval`, `interval_unit` | Non | Lignes `custom` uniquement, seulement les deux ensemble, et seulement avec une `year` - l'intervalle de répétition décrit sous [Des dates qui se répètent après quelques mois ou années](../events/#des-dates-qui-se-répètent-après-quelques-mois-ou-années). `interval` est un nombre entier, `interval_unit` vaut `months` ou `years`. |
| `time`, `end_time` | Non | Lignes `one_time` uniquement - `HH:MM`, voir [Une heure dans la journée](../one-time/#une-heure-dans-la-journée). `end_time` nécessite une `time` et, pour une ligne d'un seul jour, doit lui être postérieure. |
| `keep_after`, `keep_days` | Non | Lignes `one_time` uniquement - `keep_after`, avec les mêmes valeurs que `vip`, conserve l'événement après sa fin, `keep_days` est le nombre de jours pendant lesquels il reste alors (vide : jusqu'à ce que vous le supprimiez), voir [Conserver un événement après sa date](../one-time/#conserver-un-événement-après-sa-date). |

Gardez toutes les colonnes même si une valeur est vide - une ligne à laquelle manque une virgule finale décale les valeurs suivantes vers la gauche. Une ligne avec une cellule de trop est lue sans elle. Les cellules peuvent être séparées par des virgules, des points-virgules ou des tabulations - selon ce qu'utilise la ligne d'en-tête - un fichier enregistré par un tableur qui écrit des points-virgules s'importe donc tel quel.

```csv
name,type,day,month,year,icon,vip,last_name,end_date,nth,weekday,person,interval,interval_unit,time,end_time,deceased,keep_after,keep_days
Anna,birthday,12,4,1988,,,Miller,,,,person.anna,,,,,,,
Max,pet_birthday,3,9,2020,mdi:dog,,,,,,,,,,,,,
Acme Corp,work_anniversary,1,7,2015,,,,,,,,,,,,,,
Test Custom,custom,1,1,,mdi:test-tube,1,,,,,,,,,,,,
Family Vacation,one_time,15,7,2026,mdi:airplane,,,2026-07-29,,,,,,,,,,
Mothers Day,custom,1,5,,mdi:flower,,,,2,6,,,,,,,,
Dentist,custom,10,3,2026,mdi:tooth,,,,,,,6,months,,,,,
Concert,one_time,20,9,2026,mdi:music,,,,,,,,,20:00,22:30,,,
Moved In,one_time,1,3,2026,mdi:home,,,,,,,,,,,,1,
```

Réimporter plus tard le même CSV - par ex. un fichier tenu de façon centralisée et synchronisé à intervalles planifiés - ne crée pas d'événements en double. Chaque ligne est comparée aux entrées existantes par type + jour/mois + nom (pas par année ni last_name, corriger une mauvaise année de naissance ou compléter un nom de famille manquant correspond donc toujours à la même personne) ; une correspondance met à jour les données de cet événement sur place au lieu d'en ajouter un second. La seule exception est une ligne dont le nom de famille diffère de celui que l'entrée correspondante a déjà : Anna Miller et Anna Smith, toutes deux nées un 3 mai, sont deux personnes et restent deux événements. Cela ne vaut que pour les événements importés par CSV - les événements ajoutés à la main ne sont jamais touchés ni associés par un import ultérieur.

Pour des imports planifiés ou automatisés (au lieu de cliquer à chaque fois dans l'interface), appelez l'action **`annuals.import_csv`** depuis une automatisation, un script ou Paramètres → Outils → Actions. Mêmes colonnes, même traitement des doublons que l'import à la main. Fournissez le CSV soit comme texte, soit comme chemin sur l'hôte HA :

**Importer depuis un chemin de fichier**

```yaml
action: annuals.import_csv
data:
  file_path: /config/annuals/contacts.csv
```

**Importer depuis un contenu en ligne**

```yaml
action: annuals.import_csv
data:
  content: |
    name,type,day,month,year,icon,vip,last_name
    Anna,birthday,12,4,1988,,,Miller
```

`file_path` doit se trouver dans un répertoire listé sous `homeassistant: allowlist_external_dirs` dans `configuration.yaml`. Combinez cela avec un **déclencheur horaire** pour garder synchronisé à intervalles planifiés un CSV tenu de façon centralisée, sans nouveau téléversement manuel.
