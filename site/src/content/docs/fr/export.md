---
title: "Exporter les événements"
description: "Un fichier CSV de vos événements, depuis les paramètres ou par une action."
---

Trouvez **l'entrée de hub « Paramètres Annuals »** sous **Paramètres → Appareils et services → Annuals**, cliquez sur **Configurer** et choisissez **« Exporter les événements en CSV »** - le fichier est généré aussitôt, un **lien de téléchargement** est proposé (un vrai fichier, avec exactement les mêmes colonnes que l'import CSV - voir [Importer un fichier CSV](../import-csv/) - de sorte qu'un fichier fraîchement exporté peut être réimporté tel quel), et le contenu s'affiche aussi sur place dans un bloc de code copiable, en solution de repli. Le fichier téléchargé commence par une marque d'ordre des octets UTF-8, pour qu'un tableur l'ouvre avec les noms accentués intacts ; l'import le lit dans les deux cas. Seuls les événements ajoutés à la main et importés par CSV/ICS/vCard sont inclus ; les jours fériés importés ne le sont pas, réimportez-les plutôt via [Importer des jours fériés](../holidays/).

**Utilisez Ctrl/Cmd+clic (ou clic droit → « Enregistrer le lien sous ») sur le lien de téléchargement, pas un simple clic** - l'interface de Home Assistant intercepte un simple clic sur tout lien de ce genre de boîte de dialogue pour sa propre navigation interne, et le téléchargement n'a alors jamais lieu. La boîte de dialogue elle-même le rappelle.

Pour des exports planifiés ou automatisés (par ex. une sauvegarde nocturne), appelez plutôt l'action **`annuals.export_csv`**. Elle renvoie toujours le CSV comme données de réponse et peut, en option, l'écrire en même temps dans un fichier sur l'hôte HA :

**Exporter et lire la réponse**

```yaml
action: annuals.export_csv
response_variable: export
```

**Exporter directement dans un fichier**

```yaml
action: annuals.export_csv
data:
  file_path: /config/annuals/backup.csv
```

`file_path` doit se trouver dans un répertoire listé sous `homeassistant: allowlist_external_dirs` dans `configuration.yaml`, comme pour l'import CSV.
