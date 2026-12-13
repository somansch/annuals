---
title: "Jours de bourse"
description: "Les jours où une bourse est fermée ou ferme plus tôt."
---

Une bourse ne ferme pas les jours fériés d'un pays, elle suit son propre calendrier. Le New York Stock Exchange est ouvert le Columbus Day et le Veterans Day mais ferme le Vendredi saint, et il ferme plus tôt - à 13 h - le lendemain de Thanksgiving et la veille de Noël. Annuals importe ces jours comme un type d'événement à part entière, **Bourse** : ce ne sont pas des jours fériés, ils ont donc leur propre calendrier (`calendar.annuals_market`), leur propre entrée dans le filtre de types de la carte et leur propre formulation.

![Jours de bourse sur la carte : New York fermée à Thanksgiving et fermant à 13:00 le lendemain et la veille de Noël, Sydney fermant plus tôt et Londres à 12:30 la veille de Noël, et la Banque centrale européenne fermée à Noël et le jour de l'An](../../../assets/docs/annuals-stock-exchange.png)

Choisissez **« Importer des événements » → « Bourses »**, puis l'un des marchés pour lesquels la bibliothèque `holidays` a un calendrier - New York, Nasdaq, Chicago, Toronto, Londres, Francfort, Zurich, Tokyo, Hong Kong, Sydney et d'autres, listés par nom avec leur code de marché (`New York Stock Exchange (XNYS)`). Quand le marché laisse un choix, l'étape suivante demande quels types de jours importer et dans quelle langue sont leurs noms. Seuls sont proposés les types dont le marché a des jours cette année - Sydney liste encore des jours sans règlement, mais n'en a plus eu depuis 2017 ; elle ne propose donc que *Fermée* et *Séance écourtée* :

| Type | Signification |
|---|---|
| Fermée | Le marché ne négocie pas. |
| Séance écourtée | Le marché négocie, mais ferme plus tôt - ses données disent quand, par ex. `Christmas Eve (markets close at 1:00pm)`. |
| Sans règlement | Le marché négocie, mais rien n'est réglé ce jour-là (Buenos Aires). |

Un marché n'ayant qu'un seul type de jour et une seule langue - le calendrier TARGET de la Banque centrale européenne - saute cette étape. La dernière étape est la même liste que pour les jours fériés : chaque jour avec sa prochaine date et une case à cocher pour chacun.

Chaque jour est nommé d'après ce qu'il est pour le marché - `New York Stock Exchange closed`, `New York Stock Exchange closes at 1:00 PM`, `Australian Securities Exchange closes early` quand ses données ne donnent pas d'heure - dans la langue de Home Assistant au moment de l'import. Le jour férié sur lequel il tombe est son **motif**, et c'est ce que la carte affiche à la place d'un type : *Thanksgiving Day*, *Christmas Eve*. Une ligne dit donc ce qui se passe même quand la carte n'affiche que le nom, et le jour du marché ne se lit jamais comme le jour férié à côté. Le code du marché figure là où un jour férié a son pays (`XNYS`). Les capteurs sont `sensor.annuals_market_<code>_<reason>` - `name` est le statut, `reason` le jour férié, `category` vaut `public`, `half_day` ou `restricted_settlement`, et `country` contient le code du marché - et le calendrier liste un jour comme `New York Stock Exchange closed (Thanksgiving Day)`. **Supprimer des événements → Bourses** les supprime à nouveau, un marché à la fois ou tous d'un coup.
