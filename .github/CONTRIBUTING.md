# Publier Polaris-Dices-Bubu

Le [journal du README public](https://github.com/lbuisson/Polaris-Dices-Bubu#journal-des-modifications) est la référence pour chaque version stable. Le [workflow](https://github.com/lbuisson/Polaris-Dices-Bubu/actions/workflows/journal.yml) en extrait la première entrée et met à jour uniquement le texte de la publication correspondante. GitHub héberge les notes que Foundry ouvre via `changelog`.

## Préparer chaque livraison

1. Vérifier les modifications et leur recette. Actualiser le numéro X.Y.Z dans les fichiers de livraison, le titre de version du README, le résumé, les liens et les procédures du MJ et des joueurs. Une modification documentaire seule ne justifie pas une nouvelle version du module.
2. Préserver l’identifiant `Polaris-Dices-Bubu` et [l’adresse permanente du manifeste](https://github.com/lbuisson/Polaris-Dices-Bubu/releases/latest/download/module.json). Utiliser `https://github.com/lbuisson/Polaris-Dices-Bubu/releases/tag/vX.Y.Z` pour `changelog` et le ZIP `Polaris-Dices-Bubu-X.Y.Z.zip` de la même publication pour `download`. Conserver le champ `readme` avec `https://github.com/lbuisson/Polaris-Dices-Bubu#readme`. La 1.1.0 distribuée reste inchangée. Vérifier les liens du projet et de signalement.
3. En tête du journal, inscrire la version, la date de publication GitHub en UTC, puis uniquement les rubriques utiles. Conserver les anciennes entrées, les illustrations, les crédits, les liens de soutien, les trois badges et leur lien vers le tableau de bord. Garder les essais intermédiaires dans les documents de développement. N’utiliser que des liens absolus dans les notes.
4. Préciser les changements vérifiés, la migration ou son absence et la compatibilité. Indiquer les précautions, les risques éventuels, les versions minimales et réellement testées et les dépendances. Si la compatibilité évolue, adapter les contrôles et les tests associés. Exécuter les tests du module, vérifier les dix dés et toutes les finitions dans Foundry et consigner les limites observées.
5. Exécuter les contrôles ci-dessous depuis la racine du dépôt public avec Python 3.8 ou ultérieur. Comparer les manifestes des deux dépôts, celui du ZIP et le fichier à joindre. Les quatre doivent être identiques. Ne jamais inclure les outils de développement, les documents de travail ou les fichiers de configuration GitHub dans le ZIP.
6. Relever les compteurs avant publication, conformément à [Github-Stats-Bubu](https://github.com/lbuisson/Github-Stats-Bubu/blob/main/MAINTENANCE.md). Avec autorisation, publier sur la branche principale, créer le tag `vX.Y.Z` sur le commit vérifié et préparer la publication en brouillon. Joindre le ZIP officiel, `module.json` et `Polaris-Dices-Bubu-SHA256SUMS.txt` avant de publier en version stable et de la définir comme dernière version. Les deux lignes de sommes SHA-256 suivent le format de `shasum -a 256 Polaris-Dices-Bubu-X.Y.Z.zip module.json`, dans cet ordre, sans chemin et avec fins de ligne LF.
7. Vérifier le [workflow](https://github.com/lbuisson/Polaris-Dices-Bubu/actions/workflows/journal.yml), la fiche publique, le manifeste permanent, les liens et l’intégrité des fichiers. Contrôler le relevé suivant dans le [tableau de bord](https://github.com/lbuisson/Github-Stats-Bubu#classement-des-modules) et les trois badges. Les téléchargements précédents doivent être conservés. Comparer les empreintes des fichiers locaux aux métadonnées GitHub pour éviter tout téléchargement de contrôle du ZIP.

## Contrôles et reprise

```sh
python3 -B .github/test_journal.py -v
python3 -B .github/journal.py
```

Le premier programme teste les garde-fous. Le second prévisualise les notes hors ligne. Le workflow s’exécute sur les modifications pertinentes de `main` et à la publication stable. Si la version du manifeste est en avance sur la dernière publication, il attend la sortie de celle-ci. Une nouvelle publication créée par une automatisation peut nécessiter un lancement manuel.

Dans **Actions → Journal des modifications Foundry → Run workflow**, sélectionner **main**. Le jeton temporaire fourni par GitHub suffit. Les notes destinées à rester manuelles vont avant `<!-- polaris-journal -->` ou après `<!-- /polaris-journal -->`. Ne pas recopier le journal dans la fiche. En cas d’écart, contrôler le tag, la date UTC, les marqueurs et les empreintes avant de corriger et relancer. Ne jamais remplacer un binaire déjà publié pour une correction documentaire, déplacer un tag, forcer un envoi ou réinitialiser les compteurs.

## Modèle du README

Remplacer la date par le jour, le mois français en minuscules et l’année. Supprimer chaque rubrique sans contenu. Conserver au moins une des quatre premières rubriques, la migration et la compatibilité.

```markdown
### X.Y.Z — jour mois année

**🆕 Nouveautés**

- Fonction disponible en jeu.

**🔧 Améliorations**

- Évolution visible.

**🐛 Corrections**

- Problème résolu.

**⚡ Performances**

- Gain vérifié.

**🎲 Pour le MJ**

- Accès et vérification.

**👤 Pour les joueurs**

- Choix et réglages.

**🔄 Migration et mise à jour**

- Procédure et sauvegarde ou absence de migration.

**⚙️ Compatibilité**

- Versions requises et testées.

**⚠️ Problèmes connus**

- Limite et solution éventuelle.
```

## Journal intégré depuis la 1.2.2

Appliquer la procédure foundry-changelog à chaque livraison. Générer l’historique embarqué depuis le README public avant de construire le ZIP. Comparer les versions, les dates, les notes et les manifestes. Préserver la préférence de lecture de chaque MJ et le lien GitHub propre à la version. Vérifier les notes synchronisées après publication.

Tester la mise à jour par manifeste en monde isolé, la première ouverture pour deux MJ, la relecture depuis les paramètres, une reconnexion, le saut de versions et la cohabitation avec Calendaria. Contrôler que la lecture fonctionne sans GitHub et que le joueur ne reçoit aucune fenêtre. Distinguer les essais simulés des observations en jeu. Laisser Laurent effectuer lui-même la mise à jour de son serveur.
