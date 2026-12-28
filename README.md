# Polaris-Dices-Bubu

<!-- Github-Stats-Bubu · Conserver ce bloc lors des mises à jour. Avant toute suppression de publication, suivre https://github.com/lbuisson/Github-Stats-Bubu/blob/main/MAINTENANCE.md -->
[![Téléchargements ZIP cumulés](https://raw.githubusercontent.com/lbuisson/Github-Stats-Bubu/main/badges/dices-total.svg)](https://github.com/lbuisson/Github-Stats-Bubu#classement-des-modules) [![Téléchargements ZIP de la version actuelle](https://raw.githubusercontent.com/lbuisson/Github-Stats-Bubu/main/badges/dices-version.svg)](https://github.com/lbuisson/Github-Stats-Bubu#classement-des-modules) [![Nouveaux téléchargements ZIP sur 30 jours](https://raw.githubusercontent.com/lbuisson/Github-Stats-Bubu/main/badges/dices-30j.svg)](https://github.com/lbuisson/Github-Stats-Bubu#classement-des-modules)

[Statistiques et historique des téléchargements](https://github.com/lbuisson/Github-Stats-Bubu#readme) · Relevé quotidien des ZIP, mises à jour comprises.
<!-- /Github-Stats-Bubu -->

**Version 1.3.1** · [Journal des modifications](#journal-des-modifications) · [Notes de version](https://github.com/lbuisson/Polaris-Dices-Bubu/releases/tag/v1.3.1) · [💗 Soutenir mon travail sur GitHub Sponsors](https://github.com/sponsors/lbuisson?utm_source=chatgpt.com)

Dix dés en acier marin patiné pour **Foundry VTT v14** et **Dice So Nice! 6.4.6 ou version ultérieure**.

**Nouveautés de la 1.3.1** — Des gravures plus lisibles et des [effets plus courts](#effets-des-tests-polaris) pour enchaîner les jets. Vos réglages et vos finitions sont conservés.

| Vous êtes… | Première utilisation | Mise à jour |
| --- | --- | --- |
| MJ ou administrateur du serveur | [Installer et activer les modules](#installation-mj) | [Mettre à jour le serveur](#mise-à-jour-mj) |
| Joueur ou joueuse (PJ) | [Choisir votre finition](#configuration-pj) | [Retrouver vos dés après la mise à jour](#mise-à-jour-pj) |

[**Voir les huit planches en détail**](#les-huit-finitions) · [Lire les dés](#lire-les-dés) · [Dépannage](#dépannage)

![Nuancier des huit finitions des dés Polaris](Polaris-Dices-Bubu-finitions.jpg)

## Installation MJ

L’administrateur installe les modules **une seule fois sur le serveur**. Le MJ les active ensuite **dans chaque monde**. Pour vos jets de MJ, suivez la [configuration PJ](#configuration-pj) avec votre compte.

### 1. Installer les modules sur le serveur

1. Depuis l’écran d’accueil de Foundry, hors partie, ouvrez **Modules** (*Add-on Modules* en anglais). Si le monde est ouvert, prévenez les joueurs avant de choisir **Paramètres → Retour à l’accueil**.
2. Vérifiez la version de **Dice So Nice!**. Si vous avez déjà la 6.4.6, la 7.0.0 ou la 7.0.1, passez à l’étape 3. Pour une première installation, cliquez sur **Installer un module**, collez le manifeste de la 7.0.1 dans **URL du manifeste** et cliquez sur **Installer**. Vérifiez aussi les besoins de vos autres mondes.

   ```text
   https://gitlab.com/riccisi/foundryvtt-dice-so-nice/-/raw/7.0.1/module/module.json
   ```

3. Revenez dans **Modules → Installer un module**. Pour **Polaris-Dices-Bubu**, collez l’adresse permanente ci-dessous dans **URL du manifeste**, en bas de la fenêtre.

   ```text
   https://github.com/lbuisson/Polaris-Dices-Bubu/releases/latest/download/module.json
   ```

4. Cliquez sur **Installer**. Attendez la confirmation et vérifiez que **Polaris-Dices-Bubu 1.3.1** figure dans la liste. Conservez cette adresse pour les prochaines versions.

### 2. Activer les dés dans le monde

1. Lancez votre monde et connectez-vous en tant que MJ.
2. Dans la barre latérale, cliquez sur la roue dentée **Paramètres → Gestion des modules**.
3. Cochez **Dice So Nice!** et **Polaris-Dices-Bubu**. Enregistrez, puis acceptez le rechargement du monde.
4. Vérifiez que les huit finitions apparaissent dans **Modifier mes dés**. Transmettez le [guide des joueurs](https://github.com/lbuisson/Polaris-Dices-Bubu#configuration-pj) à votre groupe.

## Mise à jour MJ

**Depuis la 1.0.1 ou une version ultérieure**, utilisez le bouton de mise à jour du module. Le passage de la 1.0.1 à la 1.3.1 conserve le bleu Abysses. Inutile de ressaisir le manifeste ou de désinstaller le module.

1. Consultez les [notes de version](https://github.com/lbuisson/Polaris-Dices-Bubu/releases/latest) et les consignes de migration. Hors séance, sauvegardez le monde et revenez à l’accueil de Foundry.
2. Ouvrez **Modules**, recherchez **Polaris-Dices-Bubu** et cliquez sur **Vérifier les mises à jour** ou **Mettre à jour**. Vous pouvez conserver Dice So Nice! 6.4.6 ou 7.0.0. Pour passer à la 7.0.1, mettez d’abord les dés à jour. Si la 7.0.1 est déjà présente, mettez à jour les dés puis vérifiez leur activation.
3. Attendez la fin du téléchargement. Contrôlez le numéro de version affiché. Si Foundry indique **À jour**, aucune autre installation n’est nécessaire.
4. Relancez le monde, vérifiez que les deux modules sont actifs, puis demandez aux joueurs de recharger la partie. Le [journal du MJ](#journal-du-mj) s’ouvre après le chargement du monde. Faites un jet privé avec `/selfroll 1d4 + 1d20`.

**Vous utilisez encore la 1.0.0 ?** L’identifiant du module a changé. Sauvegardez vos données, désactivez l’ancien module de dés `polaris-dice` dans les mondes concernés, puis revenez à l’accueil. Dans **Modules**, faites un clic droit sur l’ancienne édition et choisissez **Désinstaller**. Gardez Dice So Nice! installé. Reprenez ensuite [l’installation MJ](#installation-mj). Chaque joueur devra sélectionner à nouveau le préréglage et le thème.

<details>
<summary>Installation ou mise à jour manuelle avec le ZIP</summary>

1. Téléchargez [Polaris-Dices-Bubu-1.3.1.zip](https://github.com/lbuisson/Polaris-Dices-Bubu/releases/download/v1.3.1/Polaris-Dices-Bubu-1.3.1.zip) depuis la [publication officielle du module](https://github.com/lbuisson/Polaris-Dices-Bubu/releases/tag/v1.3.1). Les archives **Source code** de GitHub ne contiennent pas le module installable.
2. Arrêtez Foundry. En cas de mise à jour, déplacez l’ancien dossier du module hors de `Data/modules` pour le sauvegarder.
3. Extrayez le ZIP dans `Data/modules/Polaris-Dices-Bubu/`. Le fichier `Data/modules/Polaris-Dices-Bubu/module.json` doit se trouver directement dans ce dossier.
4. Redémarrez Foundry et vérifiez l’activation des deux modules dans chaque monde.

</details>

## Journal du MJ

Chaque MJ voit le journal une fois par version dans chaque monde. Fermez d’abord le journal de Calendaria s’il est ouvert. Au premier lancement de cette version, la 1.3.1 et la 1.3.0 sont dépliées. Par la suite, les nouveautés depuis votre dernière consultation sont dépliées automatiquement.

Pour relire une version, ouvrez **Paramètres de la partie → Polaris-Dices-Bubu → Journal des modifications**, puis cliquez sur son numéro. L’historique est inclus dans le module. Seul le lien vers la [publication GitHub](https://github.com/lbuisson/Polaris-Dices-Bubu/releases/tag/v1.3.1) demande un accès à Internet.

## Effets des tests Polaris

Dans **Paramètres de la partie → Configurer les paramètres → Polaris-Dices-Bubu**, le MJ choisit les effets pour tous les participants du monde. Les deux cases sont indépendantes et décochées par défaut. Enregistrez pour appliquer le choix sans recharger la partie. Chaque monde conserve ses réglages.

- **Activer les effets visuels** ajoute une animation autour du D20. Les éclairs produisent des variations lumineuses rapides. Laissez cette option décochée en cas de sensibilité aux flashs.
- **Activer les effets sonores** ajoute un bruitage. Chaque participant peut régler le volume de l’interface de Foundry. Les bruits de roulement habituels se règlent dans Dice So Nice!

| Résultat | Animation | Son | Durée |
| --- | --- | --- | ---: |
| Réussite | Balayage sonar | Écho sonar | 0,9 s |
| Réussite critique | Apparition du léviathan | Chant de baleine | 2,8 s |
| Échec | Fermeture du diaphragme | Perte de puissance | 0,8 s |
| Échec critique | Éclairs bleus | Tonnerre | 1,8 s |
| Catastrophe | Tempête du flux | Grondement et bulles | 3,2 s |

Un nouveau lancer coupe le décor précédent. Aux bords, le décor se resserre autour du dé. Si la place manque, le résultat reste prioritaire.

**Pour essayer**, choisissez une finition Polaris dans Dice So Nice! et lancez un test public depuis une fiche du système Polaris 3.1. L’effet attend la fin du lancer et, si nécessaire, le second D20. Un Ω seul ne suffit pas à reconnaître une catastrophe. Les jets privés, aveugles, les commandes simples et les tests sans résultat identifiable restent sans effet additionnel. Gardez la partie au premier plan. Si plusieurs jets se terminent ensemble, le dernier effet prend le relais pour éviter la superposition des sons et des animations. Les résultats restent dans la discussion.

## Configuration PJ

**Vous n’avez rien à installer sur votre ordinateur.** Une fois les deux modules activés par le MJ, rejoignez le monde avec votre compte.

1. Avec **Dice So Nice! 7.0.0 ou 7.0.1**, ouvrez l’onglet **Dice So Nice** de la barre latérale et cliquez sur **Ouvrir la config 3D**. Avec la 6.4.6, passez par **Paramètres → Paramètres de la partie → Dice So Nice! → Modifier mes dés**.
2. Ouvrez **Apparence** et sélectionnez **Global** sous l’aperçu pour appliquer la même finition à tous vos dés.
3. Dans **Préréglages de dés (faces)**, choisissez votre finition dans le groupe **Polaris-Dices-Bubu**. Par exemple, sélectionnez **Polaris-Dices-Bubu · Émeraude** pour le vert marin.
4. Dans **Thème**, choisissez **Polaris-Dices-Bubu** pour les huit finitions. Laissez **Texture** sur **Aucun / Auto (Thème)**, **Matériau** sur **Auto (Thème / Texture)** et **Police** sur **Auto (Thème)**.
5. Cliquez sur **Jet de test**, puis sur **Sauvegarder**. Essayez `/selfroll 1d4 + 1d20` dans le tchat. Vous seul voyez ce jet. Pour essayer la pièce au léviathan, utilisez `/selfroll 4dc`.

## Mise à jour PJ

Le MJ met à jour le module sur le serveur. Une fois la partie relancée, rechargez la page ou reconnectez-vous au monde.

- **Vous utilisiez déjà la 1.1.0** — rechargez la partie et vérifiez votre finition dans l’aperçu.
- **Vous utilisiez déjà la 1.0.1** — votre ancien préréglage correspond à **Polaris-Dices-Bubu · Abysses**. Pour garder le bleu, faites simplement un jet de contrôle.
- **Vous venez de la 1.0.0** — refaites la [configuration PJ](#configuration-pj) et sauvegardez votre choix.
- **Vous voulez changer de couleur** — modifiez uniquement **Préréglages de dés (faces)**, gardez le thème commun et sauvegardez. Votre choix reste personnel.

## Les huit finitions

Cliquez sur une planche pour l’agrandir. Chacune montre les dix dés, la comparaison du D4 en lumière faible et les deux faces de la pièce DC.

*Les planches de référence montrent les finitions de la 1.1.0 sur les formes natives de Dice So Nice. La mention « Textures 1.0.1 » désigne la base graphique. La 1.3.1 conserve ces fonds et améliore le contraste des inscriptions. Le rendu dépend de l’éclairage.*

| **01 · Abysses** — Acier bleu nuit (par défaut) | **02 · Réacteur** — Rouge industriel |
| :---: | :---: |
| [![Abysses, acier bleu nuit — dix dés, détail du D4 et pièce DC](docs/planches/Polaris-Dices-Bubu-01-abysses.webp)](docs/planches/Polaris-Dices-Bubu-01-abysses.webp) | [![Réacteur, rouge industriel — dix dés, détail du D4 et pièce DC](docs/planches/Polaris-Dices-Bubu-02-reacteur.webp)](docs/planches/Polaris-Dices-Bubu-02-reacteur.webp) |

| **03 · Émeraude** — Vert marin | **04 · Cuivre** — Cuivre oxydé |
| :---: | :---: |
| [![Émeraude, vert marin — dix dés, détail du D4 et pièce DC](docs/planches/Polaris-Dices-Bubu-03-emeraude.webp)](docs/planches/Polaris-Dices-Bubu-03-emeraude.webp) | [![Cuivre, cuivre oxydé — dix dés, détail du D4 et pièce DC](docs/planches/Polaris-Dices-Bubu-04-cuivre.webp)](docs/planches/Polaris-Dices-Bubu-04-cuivre.webp) |

| **05 · Anomalie** — Violet abyssal | **06 · Orichalque** — Laiton ancien |
| :---: | :---: |
| [![Anomalie, violet abyssal — dix dés, détail du D4 et pièce DC](docs/planches/Polaris-Dices-Bubu-05-anomalie.webp)](docs/planches/Polaris-Dices-Bubu-05-anomalie.webp) | [![Orichalque, laiton ancien — dix dés, détail du D4 et pièce DC](docs/planches/Polaris-Dices-Bubu-06-orichalque.webp)](docs/planches/Polaris-Dices-Bubu-06-orichalque.webp) |

| **07 · Titane** — Argent satiné | **08 · Obsidienne** — Anthracite |
| :---: | :---: |
| [![Titane, argent satiné — dix dés, détail du D4 et pièce DC](docs/planches/Polaris-Dices-Bubu-07-titane.webp)](docs/planches/Polaris-Dices-Bubu-07-titane.webp) | [![Obsidienne, anthracite — dix dés, détail du D4 et pièce DC](docs/planches/Polaris-Dices-Bubu-08-obsidienne.webp)](docs/planches/Polaris-Dices-Bubu-08-obsidienne.webp) |

[Retour au choix de la finition](#configuration-pj)

## Dépannage

| Problème | Vérification |
| --- | --- |
| Bouton de mise à jour absent | À l’accueil, le MJ peut faire un clic droit sur le module et choisir **Déverrouiller** s’il est verrouillé. |
| Le thème ou les huit finitions manquent | Le MJ vérifie les versions, puis l’activation des deux modules dans le monde. Rechargez la partie. |
| Le résultat apparaît uniquement dans le tchat | Dans **Modifier mes dés → Préférences → Visibilité des dés**, choisissez **Afficher tous les dés** ou **Afficher seulement les miens**, puis sauvegardez. |
| Un seul dé conserve une autre couleur | Vérifiez les réglages propres à ce dé, le profil chargé et les couleurs sauvegardées dans Dice So Nice. |

## Lire les dés

| Type | Marquage |
| --- | --- |
| D2, D4, D6, D8, D12 et D20 | Ω pour le maximum. Lire le D4 au sommet. |
| D10 | Ω remplace 0 et vaut 10 sur le dé seul. |
| D100 | Ω remplace 00. Pour un percentile, Ω vaut zéro dans sa colonne. Deux Ω donnent 100. |
| Pièce DC | Baleine léviathan pour T (0), Ω pour H (1). |
| Fate DF | −, face vierge, + pour −1, 0 et +1. |

![Pièce DC — les deux textures à plat](Polaris-Dices-Bubu-piece.png)

L’éclairage et les préférences individuelles influencent le rendu, notamment sur le D4. Si les couleurs diffèrent, vérifier les réglages par dé, les profils et les couleurs sauvegardées. Les plaques sont simulées par les textures et les cartes de relief.

[Signaler un problème](https://github.com/lbuisson/Polaris-Dices-Bubu/issues) en précisant les versions de Foundry et de Dice So Nice, ainsi que la formule du jet.

[Procédure de maintenance](MAINTENANCE.md) · [Guide de contribution](.github/CONTRIBUTING.md)

## Journal des modifications

Les versions publiées figurent ici de la plus récente à la plus ancienne. Les fiches GitHub de 1.0.1 et 1.0.0 ont été retirées. Pour ces deux versions, la date indiquée est celle du dépôt public dans Git. La date exacte de publication n’est plus vérifiable. Les essais et versions candidates sont exclus.

### 1.3.1 — 28 décembre 2026

**🔧 Améliorations**

- Le sonar de réussite dure 0,9 s et la panne 0,8 s. Le léviathan reste 2,8 s, les éclairs 1,8 s et la tempête du flux 3,2 s. Les cinq bruitages se terminent en fondu.
- Les inscriptions au sommet du D4 sont plus grandes. Les nombres à deux chiffres et les omégas se détachent mieux du métal. Le trait sous les 6 et les 9 isolés est plus marqué.

**🐛 Corrections**

- Le décor s’adapte à la taille du dé et à la place disponible au bord de l’écran. Les deux D20 d’un test restent dégagés. Un nouveau lancer interrompt le décor précédent.

**🎲 Pour le MJ**

- Vous gardez vos deux réglages indépendants pour les animations et les sons. Les deux restent désactivés par défaut. En cas de sensibilité aux flashs, laissez les animations désactivées.

**👤 Pour les joueurs**

- Rechargez la partie et gardez votre finition. Vous pouvez relancer immédiatement, sans attendre la fin d’un effet.

**🔄 Migration et mise à jour**

- Aucune migration depuis la 1.3.0. Sauvegardez le monde avant la mise à jour habituelle par manifeste. Les dix dés, les huit finitions et les résultats des jets sont conservés.

**⚙️ Compatibilité**

- Foundry VTT 14 et Dice So Nice! 6.4.6 minimum. Contrôles automatisés avec Foundry 14.371, Dice So Nice! 6.4.6, 7.0.0 et 7.0.1 et Polaris 3.1 en version 0.85.0. Seuls les effets nécessitent le système Polaris 3.1.

### 1.3.0 — 28 décembre 2026

**🆕 Nouveautés**

- Cinq ambiances accompagnent les tests publics de Polaris 3.1. Un sonar signale la réussite et un léviathan la réussite critique. L’échec coupe la puissance, l’échec critique déclenche des éclairs et la catastrophe fait surgir une tempête du flux.

**🎲 Pour le MJ**

- Dans Paramètres de la partie → Configurer les paramètres → Polaris-Dices-Bubu, activez les animations, les sons ou les deux pour ce monde. Les deux options sont désactivées par défaut. En cas de sensibilité aux flashs, laissez les animations désactivées.

**👤 Pour les joueurs**

- Gardez votre finition Polaris et lancez un test public depuis une fiche. Les effets suivent le résultat sans changer sa valeur. Ajustez le volume de l’interface pour les bruitages.

**🔄 Migration et mise à jour**

- Aucune migration depuis la 1.2.2. Sauvegardez le monde avant la mise à jour habituelle par manifeste. Les dix dés et les huit finitions sont conservés.

**⚙️ Compatibilité**

- Foundry VTT 14 et Dice So Nice! 6.4.6 minimum. Essais en monde isolé avec Foundry 14.371, Dice So Nice! 7.0.1 et Polaris 3.1 en version 0.85.0. Contrôles automatisés supplémentaires avec Dice So Nice! 6.4.6 et 7.0.0. Le système Polaris 3.1 est requis uniquement pour les effets.

**⚠️ Problèmes connus**

- Les jets privés, aveugles, les commandes de dés simples et les tests dont le résultat ne peut être reconnu restent sans effet additionnel.

### 1.2.2 — 27 décembre 2026

**🆕 Nouveautés**

- Le journal des dés s’ouvre au lancement du monde une fois par version pour chaque MJ. Les six versions sont consultables sans connexion à GitHub.

**🎲 Pour le MJ**

- La première ouverture présente aussi la 1.2.1. Ensuite, les versions manquées sont dépliées. Si le journal de Calendaria est ouvert au démarrage, fermez-le pour lire celui des dés.
- Pour relire les notes, ouvrez **Paramètres de la partie → Polaris-Dices-Bubu → Journal des modifications**.

**👤 Pour les joueurs**

- Aucune fenêtre ne s’ouvre pour les joueurs. Les dix dés, les huit finitions et vos réglages sont conservés.

**🔄 Migration et mise à jour**

- Aucune migration des données du monde n’est nécessaire. Depuis la 1.0.1, utilisez **Mettre à jour** dans Foundry. Depuis la 1.0.0, suivez le [guide de réinstallation](https://github.com/lbuisson/Polaris-Dices-Bubu#mise-à-jour-mj).

**⚙️ Compatibilité**

- Foundry VTT 14 et Dice So Nice! 6.4.6 minimum. Contrôles sur Foundry 14.371 avec les versions 6.4.6, 7.0.0 et 7.0.1 de Dice So Nice! Calendaria reste facultatif.

### 1.2.1 — 27 décembre 2026

**🐛 Corrections**

- Foundry pouvait empêcher l’activation des dés avec Dice So Nice! 7.0.1. Le manifeste ne bloque plus les versions supérieures à 7.0.0. Les dix dés, les huit finitions et les résultats des jets restent inchangés.

**🎲 Pour le MJ**

- Depuis l’accueil de Foundry, ouvrez **Modules** et mettez à jour **Polaris-Dices-Bubu** avant de passer à Dice So Nice! 7.0.1. Si cette version est déjà installée, mettez les dés à jour puis vérifiez que les deux modules sont actifs dans le monde.

**👤 Pour les joueurs**

- Rechargez la partie. Votre finition et vos réglages sont conservés.

**🔄 Migration et mise à jour**

- Aucune migration des données du monde n’est nécessaire. Depuis la 1.0.1, le [manifeste permanent](https://github.com/lbuisson/Polaris-Dices-Bubu/releases/latest/download/module.json) reste le même. Depuis la 1.0.0, suivez le [guide de réinstallation](https://github.com/lbuisson/Polaris-Dices-Bubu#mise-à-jour-mj).

**⚙️ Compatibilité**

- Foundry VTT 14 et Dice So Nice! 6.4.6 minimum. Aucun autre module ni système particulier n’est requis.
- Tests automatisés hors serveur avec Foundry VTT 14.371, Dice So Nice! 6.4.6, 7.0.0 et 7.0.1, et Polaris 3.1 en 0.84.0. Les versions ultérieures de Dice So Nice! restent à vérifier.

### 1.2.0 — 27 décembre 2026

**🔧 Améliorations**

- Les dix dés et les huit finitions prennent en charge Dice So Nice! 7.0.0. La version 6.4.6 reste utilisable.
- Les inscriptions au sommet du D4 et les nombres à deux chiffres du D20 et du dé des dizaines sont plus grands. Un contour sombre sépare mieux les gravures du métal sur les D4, D10, D20 et D100. Le trait sous les 6 et les 9 isolés est plus épais.
- Les fonds, les couleurs des huit finitions et les résultats des jets restent identiques. Le manifeste inclut désormais un lien vers le guide.

**🎲 Pour le MJ**

- Après la mise à jour, vérifiez l’activation des deux modules dans le monde. Essayez `/selfroll 1d4 + 1d20 + 1d100`. Pour une première installation, utilisez [le manifeste permanent](https://github.com/lbuisson/Polaris-Dices-Bubu/releases/latest/download/module.json).
- Dans Polaris 3.1, Ω sur le D20 vaut 20. Le système détermine la réussite ou l’échec critique selon les chances de réussite du personnage.

**👤 Pour les joueurs**

- Rechargez la partie. Les huit préréglages conservent leurs noms. Si nécessaire, cliquez sur **Ouvrir la config 3D** dans l’onglet **Dice So Nice** de la version 7.0.0 et choisissez votre finition dans **Apparence → Global**. Gardez le thème **Polaris-Dices-Bubu**.

**🔄 Migration et mise à jour**

- Depuis la 1.0.1 ou la 1.1.0, aucune migration des données du monde n’est nécessaire. Sauvegardez le monde avant la mise à jour. Si Dice So Nice! est déjà en 7.0.0, mettez les dés à jour puis vérifiez leur activation.
- Depuis la 1.0.0, suivez la [procédure de réinstallation](https://github.com/lbuisson/Polaris-Dices-Bubu#mise-à-jour-mj).

**⚙️ Compatibilité**

- Foundry VTT 14 uniquement, contrôlé en 14.371. Dice So Nice! est obligatoire, de 6.4.6 à 7.0.0 incluses. Les deux versions ont été testées hors serveur avec Polaris 3.1 en 0.84.0 et 0.85.0. En jeu, les dix dés et les huit finitions ont été vérifiés avec Dice So Nice! 7.0.0 et Polaris 3.1 en 0.84.0. Aucun système particulier ni module supplémentaire n’est requis.

**⚠️ Problèmes connus**

- Les reflets restent sensibles à l’éclairage. Le D3 utilise l’apparence de Dice So Nice. Les tirages que la création de personnage effectue en interne sans envoyer de jet à Foundry ne déclenchent pas d’animation.

### 1.1.0 — 26 décembre 2026

**🆕 Nouveautés**

- Huit finitions pour les dix dés. Le préréglage de la 1.0.1 conserve son bleu Abysses.

**🔧 Améliorations**

- Sur le D4, les chiffres et le symbole Ω sont agrandis d’environ 10 %. Une ombre améliore le contraste au sommet.
- Les formes, les résultats du tchat, les effets de corrosion, le léviathan et les inserts cyan sont conservés.

**🎲 Pour le MJ**

- Après la mise à jour, vérifiez que les huit préréglages apparaissent dans le monde. Essayez `/selfroll 1d4 + 1d20` pour contrôler la lecture des dés en privé.

**👤 Pour les joueurs**

- Pour garder le bleu Abysses, rechargez la partie. Pour changer de couleur, [comparez les huit planches](https://github.com/lbuisson/Polaris-Dices-Bubu#les-huit-finitions) puis sauvegardez votre choix dans Dice So Nice. Il reste personnel.

**🔄 Migration et mise à jour**

- Depuis la 1.0.1, aucune migration des données ni nouvelle sélection du préréglage n’est nécessaire. Sauvegardez le monde avant la mise à jour habituelle.
- Depuis la 1.0.0, l’identifiant a changé. Suivez la [procédure de réinstallation du MJ](https://github.com/lbuisson/Polaris-Dices-Bubu#mise-à-jour-mj) et sélectionnez à nouveau vos dés.

**⚙️ Compatibilité**

- Foundry VTT 14 uniquement, testé en 14.371. Dice So Nice! 6.4.6 est obligatoire. Aucun système de jeu particulier ni autre module n’est requis.

**⚠️ Problèmes connus**

- Les reflets peuvent encore gêner la lecture du D4 selon l’éclairage et l’angle de vue. Lisez le chiffre au sommet.

### 1.0.1 — 19 décembre 2026 (date Git)

**🔧 Améliorations**

- Le module, les fichiers, le préréglage et le thème portent désormais le même nom, **Polaris-Dices-Bubu**. Les dix dés conservent leurs formes et leurs résultats.

**🔄 Migration et mise à jour**

- L’identifiant passe de `polaris-dice` à `Polaris-Dices-Bubu`. Sauvegardez le monde, retirez l’ancienne installation et installez le module avec le manifeste permanent. Chaque joueur doit sélectionner le nouveau préréglage et le thème.

**⚙️ Compatibilité**

- Foundry VTT 14 et Dice So Nice! 6.4.6. Le manifeste indique Foundry 14.371 comme version vérifiée.

[Consulter les changements de la 1.0.1 dans Git](https://github.com/lbuisson/Polaris-Dices-Bubu/commit/ff120c5cb386fa8a64da6b97ffe3001c733e8ab9)

### 1.0.0 — 19 décembre 2026 (date Git)

**🆕 Nouveautés**

- Première édition des dix dés en acier bleu patiné, avec coraux et inserts cyan. Le symbole Ω marque les faces hautes et remplace les zéros du D10 et du D100. La pièce oppose le léviathan à Ω.
- Chaque joueur peut choisir ses dés sans modifier l’apparence de ceux des autres joueurs.

**🔄 Migration et mise à jour**

- Aucune migration pour une première installation. Cette édition utilisait l’ancien identifiant `polaris-dice`.

**⚙️ Compatibilité**

- Foundry VTT 14, testé en 14.371 avec Dice So Nice! 6.4.6.

[Consulter le guide d’origine dans Git](https://github.com/lbuisson/Polaris-Dices-Bubu/blob/5bcca534343489efae9369776fa7e18902d34a03/README.md)

## Crédits

### Univers de Polaris

**Polaris**, un jeu de rôle de Philippe TESSIER.<br>
© 2016 Black Book Editions - Tous droits réservés.

### Ambiances sonores

Écho sonar de [Peter_Gross](https://freesound.org/people/Peter_Gross/sounds/12677/) (CC0). Chant et bulles de baleine à bosse enregistrés à [Glacier Bay, National Park Service](https://www.nps.gov/glba/learn/nature/soundclips.htm), extraits de « Humpback whale bubble-feeding and vocalizing ». Découpage, ajustement des niveaux et mixage pour les dés.

### Dés et module Foundry VTT

Création communautaire indépendante de Laurent Buisson (bubu). Visuels, développement et documentation réalisés avec l’aide de l’IA. Projet sans affiliation officielle avec les éditeurs de Polaris et de Foundry VTT ni avec les auteurs de [Dice So Nice](https://foundryvtt.com/packages/dice-so-nice/).

Ces dés vous plaisent ? Vous pouvez soutenir le travail de Laurent sur Polaris.

[💗 Soutenir mon travail sur GitHub Sponsors](https://github.com/sponsors/lbuisson?utm_source=chatgpt.com)
