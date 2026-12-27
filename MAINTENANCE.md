# Maintenance de Polaris-Dices-Bubu

À chaque livraison, appliquer le [guide de contribution](.github/CONTRIBUTING.md) et la [procédure des statistiques](https://github.com/lbuisson/Github-Stats-Bubu/blob/main/MAINTENANCE.md).

- Garder le journal du README public comme seule référence. Reporter la même entrée dans le guide de développement. Préserver les données de travail et les sources hors de la distribution publique.
- Vérifier les versions, les instructions MJ et joueurs, les tests de non-régression et la recette Foundry avant publication. Contrôler les notes synchronisées, le manifeste permanent, le ZIP par son empreinte et les compteurs après publication.
- Ne pas modifier le manifeste distribué ni les fichiers installés pour une correction du journal. Si le module doit changer, proposer une nouvelle version et obtenir l’autorisation requise.
- Pour tout nettoyage, effectuer et vérifier le relevé préalable, présenter la simulation et attendre l’accord sur la liste exacte avant toute suppression sur GitHub. Conserver par défaut les deux dernières versions stables, les tags, l’historique Git, les fichiers de la dernière publication et l’intégralité des relevés. Vérifier les statistiques après intervention.

## Journal intégré depuis la 1.2.2

Appliquer la procédure foundry-changelog à chaque livraison. Générer l’historique embarqué depuis le README public avant de construire le ZIP. Comparer les versions, les dates, les notes et les manifestes. Préserver la préférence de lecture de chaque MJ et le lien GitHub propre à la version. Vérifier les notes synchronisées après publication.

Tester la mise à jour par manifeste en monde isolé, la première ouverture pour deux MJ, la relecture depuis les paramètres, une reconnexion, le saut de versions et la cohabitation avec Calendaria. Contrôler que la lecture fonctionne sans GitHub et que le joueur ne reçoit aucune fenêtre. Distinguer les essais simulés des observations en jeu. Laisser Laurent effectuer lui-même la mise à jour de son serveur.
