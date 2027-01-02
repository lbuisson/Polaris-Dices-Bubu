# Polaris-Dices-Bubu

<!-- Github-Stats-Bubu · Conserver ce bloc lors des mises à jour. Avant toute suppression de publication, suivre https://github.com/lbuisson/Github-Stats-Bubu/blob/main/MAINTENANCE.md -->
[![Téléchargements ZIP cumulés](https://raw.githubusercontent.com/lbuisson/Github-Stats-Bubu/main/badges/dices-total.svg)](https://github.com/lbuisson/Github-Stats-Bubu#classement-des-modules) [![Téléchargements ZIP de la version actuelle](https://raw.githubusercontent.com/lbuisson/Github-Stats-Bubu/main/badges/dices-version.svg)](https://github.com/lbuisson/Github-Stats-Bubu#classement-des-modules) [![Nouveaux téléchargements ZIP sur 30 jours](https://raw.githubusercontent.com/lbuisson/Github-Stats-Bubu/main/badges/dices-30j.svg)](https://github.com/lbuisson/Github-Stats-Bubu#classement-des-modules)

[Statistiques et historique des téléchargements](https://github.com/lbuisson/Github-Stats-Bubu#readme) · Relevé quotidien des ZIP, mises à jour comprises.
<!-- /Github-Stats-Bubu -->

**Version 1.7.0** · [Notes de version](https://github.com/lbuisson/Polaris-Dices-Bubu/releases/tag/v1.7.0) · [💗 Soutenir mon travail sur GitHub Sponsors](https://github.com/sponsors/lbuisson?utm_source=chatgpt.com)

[Présentation](#présentation-rapide) · [Installation et mise à jour](#installation-et-mise-à-jour) · [Manuel utilisateur](#manuel-utilisateur) · [Journal des modifications](#journal-des-modifications) · [Crédits](#crédits)

**Nouveautés de la 1.7.0** — Dans une [opposition publique](#oppositions-publiques), un seul effet désigne le vainqueur, même lorsqu’un autre joueur répond plus tard.

## Présentation rapide

Personnalisez vos jets dans Foundry VTT avec **19 types de dés en acier patiné** et **huit finitions**. Chaque joueur choisit sa couleur. Les formes de Dice So Nice! et les résultats des jets sont conservés. Avec le système **Polaris 3.1**, le MJ peut aussi activer des animations et des sons pour les tests simples publics, les oppositions de compétences et les défenses victorieuses au contact.

[![Les 19 types de dés en finition Abysses](docs/captures/1.4.2/famille.webp)](docs/captures/1.4.2/famille.webp)

*Finition Abysses par défaut. Planche de la 1.4.2 assemblée à partir des rendus de Dice So Nice! 7.1.0 sous Foundry VTT 14.371.*

| Vous souhaitez… | Accès direct |
| --- | --- |
| Préparer une partie en tant que MJ | [Installer](#installation-mj) · [Mettre à jour](#mise-à-jour-mj) · [Activer le son ou les animations](#effets-des-tests-polaris) |
| Jouer avec vos dés | [Choisir votre finition](#configuration-pj) · [Comparer les huit couleurs](#les-huit-finitions) · [Lire Ω et les grands dés](#lire-les-dés) · [Mes préférences](#mes-préférences) · [Après une mise à jour](#mise-à-jour-pj) |
| Résoudre une difficulté | [Dépannage](#dépannage) · [Relire les nouveautés](#journal-du-mj) |

## Installation et mise à jour

**Prérequis** — Foundry VTT 14 et [Dice So Nice!](https://foundryvtt.com/packages/dice-so-nice/) 6.4.6 minimum. Essais en partie avec Foundry 14.371, Dice So Nice! 7.1.0 et Polaris 3.1 en versions 0.85.0, 0.88.0 et 0.89.0. Les contrôles automatisés couvrent Dice So Nice! 6.4.6, 7.0.0, 7.0.1 et 7.1.0. Le système Polaris 3.1 est facultatif pour les dés et indispensable pour les cinq effets.

**Contrôle après installation ou mise à jour.** Ouvrez [Tester les effets Polaris](#tester-les-effets-polaris) avec le compte qui lancera les dés. Dépliez **Diagnostic du D20**. Chaque joueur peut vérifier sa finition sans lancer de dé ni publier de message. Pour observer une défense, passez ensuite à un [test public au contact](#défense-au-contact).

### Installation MJ

L’administrateur installe les modules une fois sur le serveur. Le MJ les active dans chaque monde. **Les joueurs n’ont rien à installer.**

<a id="1-installer-les-modules-sur-le-serveur"></a>

1. À l’accueil de Foundry, hors partie, ouvrez **Modules → Installer un module**. Recherchez et installez **Dice So Nice!** si vous ne disposez pas déjà d’une version compatible.
2. Revenez dans **Installer un module**, collez le manifeste permanent ci-dessous dans **URL du manifeste**, puis cliquez sur **Installer**.

   ```text
   https://github.com/lbuisson/Polaris-Dices-Bubu/releases/latest/download/module.json
   ```

3. Vérifiez que **Polaris-Dices-Bubu** apparaît dans la liste des modules installés.
4. <a id="2-activer-les-dés-dans-le-monde"></a>Lancez le monde et connectez-vous comme MJ. Dans **Paramètres → Gestion des modules**, cochez **Dice So Nice!** et **Polaris-Dices-Bubu**. Enregistrez et acceptez le rechargement.
5. [Configurez vos propres dés](#configuration-pj) et transmettez le [guide des joueurs](https://github.com/lbuisson/Polaris-Dices-Bubu#configuration-pj) à votre groupe.

<details>
<summary>Installer précisément la version 7.1.0 de Dice So Nice!</summary>

Vérifiez d’abord les besoins de vos autres mondes. Dans **Installer un module**, vous pouvez utiliser ce manifeste de Dice So Nice! pour reproduire la configuration testée.

```text
https://gitlab.com/riccisi/foundryvtt-dice-so-nice/-/raw/7.1.0/module/module.json
```

</details>

### Mise à jour MJ

**Depuis la 1.0.1 ou une version ultérieure**, utilisez la mise à jour habituelle. Le manifeste reste le même. Aucune migration des données du monde n’est nécessaire pour la 1.7.0. Depuis la 1.3.1, les cases du MJ et les finitions sont conservées. La fréquence initiale est **Complet**.

1. Consultez les [notes de publication](https://github.com/lbuisson/Polaris-Dices-Bubu/releases/latest), prévenez le groupe et sauvegardez le monde hors séance.
2. Revenez à l’accueil. Dans **Modules**, recherchez **Polaris-Dices-Bubu**, puis choisissez **Vérifier les mises à jour** ou **Mettre à jour**. Si vous prévoyez de passer à Dice So Nice! 7.1.0, mettez d’abord les dés à jour.
3. Vérifiez le numéro de version, relancez le monde et contrôlez l’activation des deux modules. Le [journal du MJ](#journal-du-mj) présente les nouveautés.
4. Demandez aux joueurs de recharger la partie. Vérifiez la finition et la lecture du D4 avec `/selfroll 1d4 + 1d20`. Ce jet privé ne déclenche aucun [effet Polaris](#effets-des-tests-polaris).

<details>
<summary>Ancienne version 1.0.0 avec l’identifiant polaris-dice</summary>

L’identifiant a changé en 1.0.1. Sauvegardez vos données, désactivez `polaris-dice` dans les mondes concernés et revenez à l’accueil. Dans **Modules**, faites un clic droit sur l’ancienne édition et choisissez **Désinstaller**. Gardez Dice So Nice! installé. Reprenez [l’installation MJ](#installation-mj). Chaque participant devra sélectionner à nouveau le préréglage et le thème.

</details>

<details>
<summary>Installation ou mise à jour manuelle avec le ZIP</summary>

1. Téléchargez [Polaris-Dices-Bubu-1.7.0.zip](https://github.com/lbuisson/Polaris-Dices-Bubu/releases/download/v1.7.0/Polaris-Dices-Bubu-1.7.0.zip) depuis la [publication officielle du module](https://github.com/lbuisson/Polaris-Dices-Bubu/releases/tag/v1.7.0). Les archives **Source code** de GitHub ne contiennent pas le module installable.
2. Arrêtez Foundry. En cas de mise à jour, déplacez l’ancien dossier du module hors de `Data/modules` pour le sauvegarder.
3. Extrayez le ZIP dans `Data/modules/Polaris-Dices-Bubu/`. Le fichier `Data/modules/Polaris-Dices-Bubu/module.json` doit se trouver directement dans ce dossier.
4. Redémarrez Foundry et vérifiez l’activation des deux modules dans chaque monde.

</details>

## Manuel utilisateur

### Configuration PJ

Connectez-vous avec votre compte. Le MJ suit les mêmes étapes pour ses propres jets.

1. **Dice So Nice! 7** — Dans la barre latérale, ouvrez **Dice So Nice → Ouvrir la config 3D**. En 6.4.6, passez par **Paramètres → Paramètres de la partie → Dice So Nice! → Modifier mes dés**.
2. Dans **Apparence**, gardez **All dice** (*Global* selon la version) pour appliquer la même couleur aux 19 types de dés. Cliquez sur un dé dans l’aperçu uniquement si vous souhaitez le personnaliser séparément.
3. Dans **Préréglages de dés (faces)**, choisissez **Polaris-Dices-Bubu · Abysses** pour reproduire la capture ou sélectionnez une autre [finition](#les-huit-finitions). Dans **Thème**, sélectionnez **Polaris-Dices-Bubu** quelle que soit la finition.
4. Laissez la texture, le matériau, l’encre et la police suivre le thème. Cliquez sur **Jet de test**, puis sur **Sauvegarder**.
5. Saisissez `/selfroll 1d4 + 1d20 + 1d100` dans le tchat. Vous seul voyez ce jet. Pour essayer la pièce, utilisez `/selfroll 4dc`.

**Vous ne voyez que dix dés ?** Dans **Apparence**, cochez **Activer la personnalisation des dés supplémentaires** pour afficher les neuf autres dans l’aperçu. Vérifiez le préréglage global puis sauvegardez. Testez par exemple `/r 1d7 + 1d16 + 1d30`. Si un dé garde sa couleur d’origine, vérifiez son réglage individuel avant de modifier le thème global.

[![Modifier mes dés en version 7.0.1 avec le préréglage Abysses et le thème commun Polaris-Dices-Bubu](docs/captures/1.3.1/apparence.jpg)](docs/captures/1.3.1/apparence.jpg)

*Dice So Nice! 7.0.1 avec Polaris-Dices-Bubu 1.3.1. Pour passer du bleu Abysses au vert Émeraude, changez uniquement le préréglage et sauvegardez. Le thème reste commun aux huit finitions. Votre choix reste personnel.*

**Avec Dice So Nice! 7.1.0** — Si les chiffres paraissent petits, essayez le curseur de taille dans l’onglet du plateau de dés (*Dice size*). Le MJ peut choisir une finition par défaut dans **Rôles des dés → Base**. Laissez **Les joueurs peuvent personnaliser ce rôle** coché pour préserver le choix de chacun. Pour les jets interactifs, les dés créés ensemble sont déjà sélectionnés.

### Mise à jour PJ

Rechargez la page après la mise à jour du serveur. Depuis la 1.1.0, votre finition est conservée. L’ancien préréglage de la 1.0.1 correspond au bleu **Abysses**. Si vous venez de la 1.0.0, reprenez la [configuration PJ](#configuration-pj).

### Vérifier son premier jet

1. **Joueur** — Après avoir sauvegardé votre finition, comparez **Mon D20** à votre choix global. Si seul le D20 garde son ancienne apparence, modifiez ce dé dans **Modifier mes dés**, puis actualisez le diagnostic.
2. **MJ** — Pour essayer le sonar avec Polaris 3.1, activez les effets visuels et choisissez **Complet**. Le joueur doit aussi autoriser l’image sur son poste.
3. **À deux joueurs en 1.7.0** — Lancez une [opposition publique de compétences](#oppositions-publiques) et invitez le second joueur à répondre. L’invitation reste silencieuse. Attendez la réponse et comparez le signal au vainqueur indiqué dans le chat.
4. **Au contact** — Résolvez une défense en public. Attendez la confirmation avant de relancer. Une réussite qui perd l’opposition ne déclenche pas le sonar. Si deux écrans diffèrent, retenez le verdict du chat.

### Les huit finitions

Cliquez sur une capture pour l’agrandir. Toutes montrent les mêmes dix dés dans l’aperçu de Dice So Nice! avec la version 1.3.1.

| **01 · Abysses** · Acier bleu nuit (par défaut) | **02 · Réacteur** · Rouge industriel |
| :---: | :---: |
| [![Dix dés en finition Abysses](docs/captures/1.3.1/abysses.jpg)](docs/captures/1.3.1/abysses.jpg) | [![Dix dés en finition Réacteur](docs/captures/1.3.1/reacteur.jpg)](docs/captures/1.3.1/reacteur.jpg) |

| **03 · Émeraude** · Vert marin | **04 · Cuivre** · Cuivre oxydé |
| :---: | :---: |
| [![Dix dés en finition Émeraude](docs/captures/1.3.1/emeraude.jpg)](docs/captures/1.3.1/emeraude.jpg) | [![Dix dés en finition Cuivre](docs/captures/1.3.1/cuivre.jpg)](docs/captures/1.3.1/cuivre.jpg) |

| **05 · Anomalie** · Violet abyssal | **06 · Orichalque** · Laiton ancien |
| :---: | :---: |
| [![Dix dés en finition Anomalie](docs/captures/1.3.1/anomalie.jpg)](docs/captures/1.3.1/anomalie.jpg) | [![Dix dés en finition Orichalque](docs/captures/1.3.1/orichalque.jpg)](docs/captures/1.3.1/orichalque.jpg) |

| **07 · Titane** · Argent satiné | **08 · Obsidienne** · Anthracite |
| :---: | :---: |
| [![Dix dés en finition Titane](docs/captures/1.3.1/titane.jpg)](docs/captures/1.3.1/titane.jpg) | [![Dix dés en finition Obsidienne](docs/captures/1.3.1/obsidienne.jpg)](docs/captures/1.3.1/obsidienne.jpg) |

<details>
<summary>Nuancier et huit planches historiques avec le D4 en lumière faible et les deux faces de la pièce</summary>

![Nuancier des huit finitions des dés Polaris](Polaris-Dices-Bubu-finitions.jpg)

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

</details>

### Lire les dés

[![Comparaison des inscriptions sur fond clair et sombre](docs/captures/1.6.0/lecture.webp)](docs/captures/1.6.0/lecture.webp)

*Rendus de Dice So Nice! 7.1.0 sous Foundry 14.371, assemblés à la même échelle sur deux fonds.*

Sur un petit écran, ouvrez la planche en grand pour comparer les chiffres. En partie, si les zéros du D10000 se confondent, augmentez la taille des dés dans Dice So Nice! ou lisez le total dans le chat.

| Dé | Comment lire la face |
| --- | --- |
| D2, D3, D4, D5, D6, D7, D8, D12, D14, D16, D20, D24 et D30 | Ω représente le maximum. Sur le D4, lisez le chiffre au sommet. Le trait sous le 6 ou le 9 indique le bas du chiffre. |
| D10 seul | Ω remplace le 0 imprimé et vaut 10. |
| D100 et D10 des unités | Le premier indique les dizaines, le second les unités. Ω vaut zéro dans sa colonne. Deux Ω donnent 100. |
| D1000 et D10000 | Lisez les centaines et les milliers avec les dizaines et les unités. Trois Ω sur le D1000 donnent 1 000, quatre Ω sur le D10000 donnent 10 000. |
| Pièce DC | Léviathan pour T (0), Ω pour H (1). |
| Dé Fate DF | − vaut −1, la face vierge vaut 0 et + vaut +1. |

Le D3, le D5 et le D7 utilisent les formes à 6, 10 et 14 faces de Dice So Nice! Chaque valeur est imprimée deux fois. Pour les grands nombres, additionnez les valeurs visibles. Sur un D10000, `4000 + Ω + 20 + 7` donne **4 027**. En cas de jets mélangés, le tchat permet de retrouver chaque résultat.

**Exemples pour le D100** — `30 + Ω` donne **30**, `Ω + 7` donne **7** et `Ω + Ω` donne **100**. Sur un D20, Ω signifie **20**. Le système Polaris détermine ensuite le résultat du test.

<details>
<summary>Voir les deux faces de la pièce DC à plat</summary>

![Pièce DC avec le léviathan et le symbole Ω](Polaris-Dices-Bubu-piece.png)

</details>

### Effets des tests Polaris

Dans **Paramètres → Paramètres de la partie → Polaris-Dices-Bubu**, le MJ choisit ce que le monde autorise. Les deux cases **Activer les effets visuels** et **Activer les effets sonores** sont indépendantes et décochées par défaut. Le réglage **Fréquence des effets** fixe les résultats autorisés. **Bruitages Polaris** permet de réduire encore les sons.

| Mode du MJ | Résultats accompagnés |
| --- | --- |
| **Complet** (par défaut) | Les cinq résultats, selon les cases cochées. |
| **Discret** | Réussite critique, échec critique et catastrophe. |
| **Désactivé** | Aucun effet. Les deux cases gardent leur valeur. |

[![Réglages du monde, deux canaux actifs et fréquence complète](docs/captures/1.4.0/monde.jpg)](docs/captures/1.4.0/monde.jpg)

*Vue du MJ en 1.4.0. Les deux cases ont été activées pour la démonstration.*

Pour réserver les sons aux événements exceptionnels sans aucune animation, cochez uniquement **Activer les effets sonores**, choisissez **Discret** et cliquez sur **Sauvegarder**. Les changements prennent effet sans rechargement.

#### Oppositions publiques

**Qui a gagné ?** Dans une opposition de compétences, Polaris départage les deux tests. Avec les effets activés en mode **Complet**, une victoire ordinaire déclenche le sonar et une victoire critique fait apparaître le léviathan. En mode **Discret**, seule la victoire critique est signalée.

| Situation | Ce que vous voyez |
| --- | --- |
| Les deux jets figurent sur une seule carte | Un seul effet autour du D20 du vainqueur, même si le perdant a dû lancer un dé supplémentaire. |
| Vous invitez un autre joueur à répondre | Aucun effet à l’invitation. Après sa réponse et la confirmation de Polaris, le signal entoure son D20 s’il gagne. Si vous gagnez, **Premier jet** apparaît en haut du plateau. |
| Égalité, deux échecs, annulation, jet privé ou aveugle | Aucun signal de victoire. |

![Sonar portant la mention Premier jet](docs/captures/1.7.0/premier-jet.webp)

*Dés 1.7.0 · Calque capturé sous Foundry 14.371 et Polaris 0.88.0. Dans cet essai, le premier joueur obtient 8 et son adversaire répond avec 4. Le sonar indique que le premier joueur a gagné.*

**Pourquoi le sonar apparaît-il en haut de l’écran ?** Au moment de la réponse, le premier D20 peut déjà avoir disparu. Le libellé **Premier jet** désigne alors le joueur qui avait lancé l’invitation. Sur une carte commune, cherchez plutôt le signal autour du dé gagnant.

**Exemple.** Un éclaireur obtient 8 en Perception et un garde 4 en Discrétion. Les deux tests réussissent. Si Polaris donne la victoire à l’éclaireur, seul son succès est signalé. Le même principe vaut pour une négociation face à une intimidation ou une opposition de pilotage publique.

**MJ** — Gardez un MJ connecté pour les réponses entre joueurs. Les choix d’image et de son habituels s’appliquent. Les effets ne changent ni les marges ni les résultats. Les attaques et les défenses suivent leurs propres règles ci-dessous.

**Joueurs** — Attendez la résolution avant de relancer. Si un autre jet intervient, si le dé disparaît ou si la confirmation arrive plus de trois secondes après son arrêt, l’effet peut être absent. Le délai se mesure sur chaque écran après l’arrêt local du dé. Les effets peuvent donc différer entre joueurs. Le tchat fait foi.

#### Défense au contact

L’effet se déclenche quand **la défense arrête l’attaque**. Par exemple, avec une attaque à 4 sur 16 et une défense à 8 sur 10, le sonar apparaît autour du 8. Face à une attaque à 9 sur 16, ce même 8 réussit son test mais perd l’opposition. Il n’y a alors aucun sonar de victoire.

- **Défense demandée à un joueur** — Le module attend la confirmation du système et l’arrêt du D20. Le MJ doit être connecté pour résoudre l’opposition. Après l’arrêt du dé sur votre écran, le module attend jusqu’à trois secondes si le D20 reste visible. À la limite de ce délai, deux joueurs peuvent voir des effets différents. Le verdict du tchat reste le même. Un autre jet public interrompt cette attente.
- **Attaque et défense sur une même carte** — Le second D20 reçoit l’effet en cas de victoire. Une égalité ou une attaque simultanée ne suffit pas.
- **Sonar absent** — Vérifiez la fréquence **Complet**, les deux autorisations visuelles du MJ et du joueur, la finition Polaris du D20 et le caractère public du jet. Le réglage des sons seuls ne coupe pas l’image.

#### Jouer en vocal

1. Dans **Paramètres de la partie → Polaris-Dices-Bubu**, cochez les deux cases d’effets.
2. Choisissez **Fréquence des effets → Complet** pour garder les cinq animations.
3. Réglez **Bruitages Polaris → Critiques et catastrophes seulement** puis cliquez sur **Sauvegarder**. Le changement s’applique à tous les participants sans rechargement.

| Test public | Animation | Bruitage en vocal |
| --- | --- | --- |
| Réussite | Balayage sonar | Silence |
| Réussite critique | Léviathan | Chant de baleine |
| Échec | Panne | Silence |
| Échec critique | Éclairs | Décharge électrique |
| Catastrophe | Tempête du flux | Déferlement |

Pour revenir au fonctionnement précédent, choisissez **Suivre la fréquence des effets** (valeur par défaut). Le mode **Discret** filtre aussi les images ordinaires. Aucun choix de bruitage ne réactive les effets désactivés par le MJ ou par un joueur. Les dés, le tchat, les ambiances et les sons de roulement restent inchangés.

<details>
<summary>Repère pour la mise à jour depuis la 1.3.1</summary>

![Anciennes cases du MJ et journal dans la 1.3.1](docs/captures/1.3.1/reglages-mj.jpg)

*Les cases de la 1.3.1 conservent leur valeur en 1.4.0. Le choix de fréquence vient s’y ajouter.*

</details>

### Mes préférences

Dans le même menu, MJ et joueurs disposent chacun de six réglages personnels. Ils sont mémorisés pour votre compte dans ce monde. Aucun ne peut réactiver un effet interdit par le MJ.

| Réglage | Utilisation |
| --- | --- |
| **Afficher les effets visuels** | Décochez pour ne garder que les dés. Coché par défaut. |
| **Écouter les bruitages** | Coché par défaut. Décochez pour couper les effets Polaris. Les sons de roulement se règlent toujours dans Dice So Nice! |
| **Volume des bruitages (%)** | De 0 à 100 %, en complément du volume de l’interface de Foundry. 100 % correspond au volume de la 1.3.1. |
| **Intensité visuelle** | Choisissez **Atténuée** pour réduire la lumière et les particules. **Normale** par défaut. |
| **Réduire les flashs** | Remplace le mouvement par une image fixe en fondu doux. Désactivé par défaut. En cas de sensibilité, vous pouvez couper entièrement les effets visuels. |
| **Raccourcir les animations** | Réduit la durée visuelle de 40 %. Les bruitages gardent leur durée. Désactivé par défaut. |

[![Préférences du joueur avec volume à 40 %, intensité atténuée et animations courtes en fondu](docs/captures/1.4.0/joueur.jpg)](docs/captures/1.4.0/joueur.jpg)

*Vue du joueur en 1.4.0. Dans cet exemple, seul ce compte utilise un volume de 40 % et des animations plus courtes.*

### Tester les effets Polaris

1. Cliquez sur **Sauvegarder**, puis rouvrez **Paramètres de la partie → Polaris-Dices-Bubu**.
2. Cliquez sur **Tester les effets Polaris**. Le bandeau indique le mode du monde et vos réglages actifs. Choisissez un résultat disponible pour l’essayer autour du symbole Ω.
3. Cliquez sur **Arrêter l’aperçu** ou fermez la fenêtre. Vous êtes seul à voir et à entendre l’essai. Il ne crée ni jet ni message.

#### Diagnostic du D20

Dans **Tester les effets Polaris**, dépliez **Diagnostic du D20**. Pour une défense gagnée sans effet, commencez par **Mon D20**, puis comparez **Monde** et **Mes choix**. Après avoir sauvegardé un changement, cliquez sur **Actualiser le diagnostic**.

![Exemple de diagnostic avec un D20 standard prioritaire sur la finition globale Polaris](docs/captures/1.6.2/diagnostic.svg)

*Exemple illustré du diagnostic.* Vous avez choisi **Réacteur** pour l’ensemble des dés, mais **Mon D20** indique un autre préréglage. Dans **Modifier mes dés**, cliquez sur le D20, choisissez une finition Polaris pour ce dé et sauvegardez.

| Ce que vous constatez | Que vérifier |
| --- | --- |
| L’aperçu fonctionne, le dé en jeu reste silencieux | Vérifiez la visibilité des dés 3D et le préréglage du D20 dans Dice So Nice! Un réglage propre au dé est prioritaire sur le réglage global. |
| Le sonar manque, le léviathan apparaît | Le mode **Discret** écarte les réussites ordinaires. Pour les voir, le MJ peut choisir **Complet** et autoriser les images. |
| Vous voyez l’image sans entendre le son | Vérifiez les bruitages du monde, votre case d’écoute, votre volume et celui de l’interface Foundry. |
| Votre défense a réussi sans arrêter l’attaque | Seul le verdict de l’opposition détermine la victoire. Une égalité ne déclenche aucun effet de défense. |

Le diagnostic lit votre profil de base. Un personnage ou un autre lanceur peut avoir ses propres dés. Aucun historique de jets n’est enregistré par le diagnostic. Les jets privés restent sans effet Polaris.

Chaque bouton indique **Image**, **Son** ou les deux. Si le son est absent, vérifiez l’indication sur le bouton. Le MJ peut l’avoir coupé ou réservé aux critiques et catastrophes. Vos préférences peuvent aussi le couper, y compris avec un volume à zéro.

Si tous les boutons sont grisés, vérifiez la fréquence, les deux cases du MJ et vos préférences. En mode Discret, la réussite et l’échec ordinaires restent grisés.

| Mode Complet | Mode Discret |
| :---: | :---: |
| [![Aperçu du léviathan avec les cinq résultats disponibles](docs/captures/1.4.0/leviathan.jpg)](docs/captures/1.4.0/leviathan.jpg) | [![Aperçu du flux avec les deux résultats ordinaires grisés](docs/captures/1.4.0/discret.jpg)](docs/captures/1.4.0/discret.jpg) |

*Captures de la 1.4.0 dans Foundry. Cliquez sur un aperçu pour l’agrandir.*

**Pour tester en partie**

1. Le MJ active au moins une des deux options. Le lanceur choisit une finition Polaris pour son D20.
2. Depuis une fiche du système Polaris 3.1, lancez un **test simple en mode public**. Gardez la partie au premier plan jusqu’à l’arrêt des dés.
3. Comparez le résultat du tchat au tableau. Le module attend le second D20 si le système en demande un. Les jets privés ou aveugles, les commandes comme `/roll 1d20` et les résultats non reconnus ne déclenchent aucun effet Polaris.

| Aperçu | Résultat et durée |
| :---: | --- |
| <img src="docs/captures/1.3.1/sonar.jpg" width="116" alt="Balayage sonar autour du D20"> | **Réussite** · 0,9 s<br>Balayage sonar<br>Son · écho sonar |
| <img src="docs/captures/1.3.1/leviathan.jpg" width="116" alt="Apparition du léviathan autour du D20"> | **Réussite critique** · 2,8 s<br>Apparition du léviathan<br>Son · chant de baleine |
| <img src="docs/captures/1.3.1/panne.jpg" width="116" alt="Fermeture du diaphragme autour du D20"> | **Échec** · 0,8 s<br>Fermeture du diaphragme<br>Son · perte de puissance |
| <img src="docs/captures/1.3.1/eclairs.jpg" width="116" alt="Éclairs bleus autour du D20"> | **Échec critique** · 1,8 s<br>Éclairs bleus<br>Son · tonnerre |
| <img src="docs/captures/1.3.1/flux.jpg" width="116" alt="Tempête du flux autour du D20"> | **Catastrophe** · 3,2 s<br>Tempête du flux<br>Son · grondement et bulles |

*Captures de la 1.3.1 recadrées autour du dé principal. Les durées indiquées correspondent aux animations normales. Cliquez sur une image pour l’agrandir.*

**Pourquoi le même Ω peut-il produire deux effets différents ?** Dans la partie de démonstration, avec une chance de 12, un 20 suivi d’un 3 a donné un échec critique avec des éclairs. Un 20 suivi d’un 9 a déclenché la tempête du flux. C’est le résultat du test Polaris qui détermine l’effet.

Le décor s’adapte à la place disponible et laisse les faces dégagées. Il peut être réduit ou omis sur un plateau trop petit. Les cinq sons se terminent en fondu.

**Quand les jets se suivent** — Si deux tests s’affichent l’un après l’autre, chacun peut jouer son effet. S’ils se chevauchent, le plus récent prend le relais. Par exemple, si un D6 arrive pendant l’apparition du léviathan, le décor s’efface et le chant s’arrête en douceur. Un chant encore en chargement est annulé. Le résultat des deux jets reste dans le tchat. Les jets privés n’interrompent pas les effets publics.

**En cours de partie** — Si le MJ change la difficulté pendant le lancer, les effets gardent le seuil du test initial. Un seuil incertain laisse le résultat dans le tchat sans effet. Un changement de scène ou de pont interrompt le son et l’animation sur les écrans concernés.

Si vous changez d’onglet, les effets en attente sont annulés. En revenant à la partie, vous pouvez lire les résultats dans le tchat.

### Journal du MJ

Chaque MJ voit le journal une fois par version dans chaque monde. Si plusieurs modules ont été mis à jour, fermez chaque journal pour découvrir le suivant. Cette coordination couvre les Dés, Calendaria, la Station et Le Septième Bol. Vous pouvez jouer pendant la lecture. À la première consultation, les deux dernières versions sont dépliées. Ensuite, seules les versions manquées le sont. Les joueurs ne reçoivent aucune fenêtre automatique.

Pour relire les notes dans le monde, même sans accès à GitHub, ouvrez **Paramètres → Paramètres de la partie → Polaris-Dices-Bubu → Journal des modifications** et cliquez sur le numéro souhaité. Les notes sont incluses dans le module.

![Fenêtre du MJ avec le diagnostic du D20 et la correction des défenses au contact](docs/captures/1.6.2/journal-mj.jpg)

*Foundry VTT 14.371 · Dés 1.6.2. Le MJ peut relire les changements pendant la partie. Fermez la fenêtre pour passer au journal suivant.*

<details>
<summary>Anciennes présentations du journal en 1.4.0 et 1.3.1</summary>

![Journal intégré avec la 1.4.0 dépliée](docs/captures/1.4.0/journal.jpg)

*En 1.4.0, après la lecture de la 1.3.1, seule la nouvelle version se déplie.*

**Ancienne présentation en 1.3.1**

![Journal intégré avec la version 1.3.1 dépliée et le lien vers les notes GitHub](docs/captures/1.3.1/journal-mj.jpg)

</details>

### Dépannage

| Problème | À vérifier |
| --- | --- |
| Mise à jour indisponible | À l’accueil, faites un clic droit sur le module et choisissez **Déverrouiller** s’il est verrouillé. |
| Finitions ou thème absents | Contrôlez les versions et l’activation des deux modules dans ce monde, puis rechargez la partie. |
| Résultat visible uniquement dans le tchat | Dans les réglages de Dice So Nice!, vérifiez la visibilité des dés. Sélectionnez **Afficher tous les dés** ou **Afficher seulement les miens**. |
| Un dé garde une autre couleur | Vérifiez les réglages propres au dé, le profil chargé et les couleurs sauvegardées. L’éclairage influe aussi sur le métal et le relief simulé des plaques. |
| L’invitation reste silencieuse | Attendez le verdict dans le chat. Une égalité ou deux échecs restent silencieux. En mode **Discret**, seule une victoire critique déclenche un effet d’opposition. |
| Les dés roulent sans animation ni son Polaris | Vérifiez la fréquence, les cases du MJ, vos [préférences](#mes-préférences), la finition et le type de jet. Le **Jet de test** de Dice So Nice! et `/selfroll` contrôlent l’apparence uniquement. |

[Signaler un problème](https://github.com/lbuisson/Polaris-Dices-Bubu/issues) en indiquant les versions de Foundry, Dice So Nice!, du module et, si nécessaire, du système Polaris. Précisez le type de jet et joignez une capture sans données privées.

[Procédure de maintenance](MAINTENANCE.md) · [Guide de contribution](.github/CONTRIBUTING.md)

## Journal des modifications

Les versions publiées figurent ici de la plus récente à la plus ancienne. Les fiches GitHub de 1.0.1 et 1.0.0 ont été retirées. Pour ces deux versions, la date indiquée est celle du dépôt public dans Git. La date exacte de publication n’est plus vérifiable. Les essais et versions candidates sont exclus.

### 1.7.0 — 31 décembre 2026

**🆕 Nouveautés**

- Un seul effet signale la victoire dans une opposition publique de compétences. Le sonar accompagne une réussite ordinaire et le léviathan une réussite critique.
- Sur une carte commune, le signal entoure le D20 gagnant. Lorsqu’un autre joueur répond, la mention « Premier jet » en haut du plateau indique que le demandeur a gagné.

**🎲 Pour le MJ**

- Les réglages actuels d’image, de son et de fréquence s’appliquent. En mode Discret, seule une victoire critique est signalée. Gardez un MJ connecté pour confirmer les réponses entre joueurs.

**👤 Pour les joueurs**

- Attendez la réponse et la fin des jets. Les égalités, doubles échecs, annulations, jets privés ou aveugles restent sans effet de victoire.

**🔄 Migration et mise à jour**

- Aucune migration nécessaire. Les préférences, les huit finitions et les résultats des jets sont conservés.

**⚙️ Compatibilité**

- Foundry VTT 14 et Dice So Nice! 6.4.6 minimum. Tests en partie avec Foundry 14.371, Dice So Nice! 7.1.0 et Polaris 0.85.0 et 0.88.0. Contrôles automatisés avec Dice So Nice! 6.4.6, 7.0.0 et 7.0.1. Les dés restent utilisables sans ce système.

**⚠️ Problèmes connus**

- Si le verdict arrive plus de trois secondes après l’arrêt du dé, si un nouveau lancer intervient ou si la carte ne permet pas de confirmer la victoire, consultez le tchat.

### 1.6.2 — 30 décembre 2026

**🆕 Nouveautés**

- Ouvrez Diagnostic du D20 dans Tester les effets Polaris. Vous voyez la finition de votre D20, l’état de Dice So Nice!, les choix du MJ et vos réglages d’image et de son.

**🐛 Corrections**

- Une défense victorieuse au contact peut encore déclencher son effet si le MJ confirme le résultat moins de trois secondes après l’arrêt du D20. Le délai précédent était d’une seconde et demie.
- Un nouveau jet public interrompt l’attente. Une confirmation répétée ne rejoue ni le sonar ni le léviathan.

**🎲 Pour le MJ**

- En mode Complet, une défense ordinaire gagnée peut déclencher le sonar. En mode Discret, seule une défense critique gagnée déclenche un effet de défense.

**👤 Pour les joueurs**

- Si le D20 a son propre préréglage, vérifiez-le même si votre choix global est Polaris. Sauvegardez vos réglages puis actualisez le diagnostic. Ce contrôle reste personnel et ne lance aucun dé.

**🔄 Migration et mise à jour**

- Aucune migration nécessaire. Sauvegardez le monde, mettez le module à jour par le manifeste puis relancez le monde. Vos finitions et préférences sont conservées.

**⚙️ Compatibilité**

- Foundry VTT 14 et Dice So Nice! 6.4.6 minimum. Tests multijoueurs isolés avec Foundry 14.371, Dice So Nice! 7.1.0 et Polaris 0.85.0 et 0.88.0. Contrôles automatisés supplémentaires avec Dice So Nice! 6.4.6, 7.0.0 et 7.0.1.

**⚠️ Problèmes connus**

- Si le dé a disparu ou si la confirmation arrive trop tard, consultez le tchat. Un personnage peut utiliser une apparence différente du profil personnel affiché.

### 1.6.1 — 30 décembre 2026

**🐛 Corrections**

- En combat au contact, une défense qui arrête l’attaque déclenche le sonar. Une défense critique victorieuse fait apparaître le léviathan. L’effet suit le D20 du défenseur, y compris si les deux dés sont lancés ensemble.
- Une réussite qui perd l’opposition, une égalité et un jet privé restent sans effet de victoire.

**🎲 Pour le MJ**

- Choisissez la fréquence Complet et activez les effets visuels pour voir les défenses ordinaires. En mode Discret, seules les défenses critiques victorieuses sont signalées.

**👤 Pour les joueurs**

- Gardez une finition Polaris pour le D20 et activez Afficher les effets visuels. Vous pouvez couper les bruitages indépendamment.

**🔄 Migration et mise à jour**

- Aucune migration nécessaire. Sauvegardez le monde, mettez le module à jour par le manifeste puis relancez la partie. Les finitions et les préférences sont conservées.

**⚙️ Compatibilité**

- Foundry VTT 14 et Dice So Nice! 6.4.6 minimum. Essais en monde isolé avec Foundry 14.371, Dice So Nice! 7.1.0 et Polaris 0.88.0. Contrôles automatisés avec Dice So Nice! 6.4.6, 7.0.0, 7.0.1 et 7.1.0.

**⚠️ Problèmes connus**

- Si le verdict du MJ arrive plus de 1,5 seconde après l’arrêt du dé, le tchat reste la référence. Les autres oppositions et les attaques simultanées ne déclenchent pas cet effet de défense.

### 1.6.0 — 30 décembre 2026

**🔧 Améliorations**

- Sur le D4, le D7, les D14, D16, D24 et D30, les chiffres argentés se détachent davantage du métal. Le trait sous le 6 et le 9 reste visible.
- Sur les D100, D1000 et D10000, un contour plus sombre sépare les longues séries de zéros du fond. Ω garde sa valeur habituelle.

**⚡ Performances**

- Les 880 plaques des huit finitions passent au format WebP sans perte. La patine, les coraux et les inserts cyan conservent leurs détails. Le téléchargement est plus léger.

**👤 Pour les joueurs**

- Gardez votre finition et vos réglages sonores. Les inscriptions sont mises à jour dès la reconnexion.

**🔄 Migration et mise à jour**

- Aucune migration nécessaire. Sauvegardez le monde, mettez le module à jour dans Foundry et relancez la partie. En installation manuelle, extrayez le ZIP dans un dossier vide pour éviter de conserver les anciennes plaques PNG.

**⚙️ Compatibilité**

- Foundry VTT 14 et Dice So Nice! 6.4.6 minimum. Contrôles sous Foundry 14.371 avec Dice So Nice! 6.4.6, 7.0.0, 7.0.1 et 7.1.0. Les effets des tests publics nécessitent Polaris 3.1.

### 1.5.0 — 30 décembre 2026

**🆕 Nouveautés**

- Le MJ peut garder les cinq animations et réserver les bruitages aux réussites critiques, aux échecs critiques et aux catastrophes.
- L’aperçu personnel indique pour chaque résultat si l’image et le son sont actifs. Il précise pourquoi le son est coupé.

**🎲 Pour le MJ**

- Dans Paramètres de la partie → Polaris-Dices-Bubu, activez les deux cases, choisissez Complet puis Bruitages Polaris → Critiques et catastrophes seulement. Sauvegardez. La réussite et l’échec ordinaires gardent leur animation sans couvrir les voix.

**👤 Pour les joueurs**

- Vos préférences et votre volume restent prioritaires pour réduire les effets. Utilisez Tester les effets Polaris pour vérifier votre écoute en privé. Les sons de roulement restent réglables dans Dice So Nice!

**🔄 Migration et mise à jour**

- Aucune migration nécessaire. Sauvegardez le monde, mettez le module à jour et relancez la partie. Le choix par défaut « Suivre la fréquence des effets » conserve le comportement précédent, les finitions et les volumes existants.

**⚙️ Compatibilité**

- Foundry VTT 14, Dice So Nice! 6.4.6 minimum. Les animations et bruitages des tests publics nécessitent Polaris 3.1.
- Recette isolée sous Foundry 14.371 avec Dice So Nice! 7.1.0 et Polaris 0.88.0. Contrôles automatisés avec Dice So Nice! 6.4.6, 7.0.0, 7.0.1 et 7.1.0.

### 1.4.2 — 30 décembre 2026

**🆕 Nouveautés**

- Les D3, D5, D7, D14, D16, D24, D30, D1000 et D10000 adoptent les huit finitions. Les dix dés déjà disponibles gardent leurs marquages.

**👤 Pour les joueurs**

- Pour voir les 19 types, cochez « Activer la personnalisation des dés supplémentaires » dans Apparence de Dice So Nice! Sur les grands dés décimaux, Ω vaut zéro dans sa colonne. Si toutes les colonnes affichent Ω, vous avez obtenu le maximum.

**🐛 Corrections**

- Changer la difficulté pendant que le D20 roule ne change plus le bruitage ou l’animation du test en cours. Si les informations du jet ne suffisent pas, le tchat reste la référence et les effets se taisent.
- Quand vous quittez une scène, le décor et le bruitage du jet s’arrêtent sur votre écran. Un effet en attente ne réapparaît pas sur le pont suivant.

**🎲 Pour le MJ**

- Au lancement du monde, les journaux des Dés, de Calendaria, de la Station et du Septième Bol se présentent à tour de rôle. Chaque MJ peut relire les nouveautés des Dés depuis les paramètres. Les joueurs ne reçoivent aucune fenêtre automatique.

**🔄 Migration et mise à jour**

- Aucune migration nécessaire depuis la 1.4.1. Sauvegardez le monde, mettez les Dés à jour depuis Foundry et relancez la partie. Les finitions et les préférences restent inchangées.

**⚙️ Compatibilité**

- Foundry VTT 14 et Dice So Nice! 6.4.6 minimum. Le système Polaris 3.1 est requis uniquement pour les effets des tests.
- Essais en monde isolé avec deux MJ et deux joueurs sous Foundry 14.371, Dice So Nice! 7.1.0 et Polaris 3.1 en version 0.88.0. Contrôles automatisés supplémentaires avec Dice So Nice! 6.4.6, 7.0.0 et 7.0.1.

**⚠️ Problèmes connus**

- Si le système ne fournit aucun seuil final ni difficulté individuelle, les Dés utilisent la difficulté à la création du message. Pendant cinq secondes après un changement observé, si l’ancienne et la nouvelle difficulté donnent des effets différents, le jet reste silencieux et sans animation. Un changement passé inaperçu ou un message retardé au-delà de ce délai peut encore fausser l’effet. Le résultat du tchat fait foi.

### 1.4.1 — 29 décembre 2026

**🐛 Corrections**

- Quand plusieurs personnes lancent leurs dés à la suite, le décor du jet précédent s’efface dès que les dés suivants apparaissent. Un son encore en chargement ne démarre plus pendant le lancer suivant.
- Si deux jets se chevauchent, le premier ne reprend plus la place du second. Les jets affichés l’un après l’autre gardent chacun leur effet. Le passage à un autre onglet annule les effets en attente.

**🎲 Pour le MJ**

- Vous pouvez garder les réglages actuels. Pour vérifier le changement, faites suivre un test simple public par un lancer public de D6 pendant que le D20 roule. Le D6 doit rester dégagé et silencieux côté effets Polaris.

**👤 Pour les joueurs**

- Un bruitage interrompu s’éteint en fondu bref. Les sons de roulement restent gérés par Dice So Nice! Les jets privés, personnels et aveugles restent sans effet Polaris.

**🔄 Migration et mise à jour**

- Aucune migration depuis la 1.4.0. Sauvegardez le monde, mettez le module à jour par le manifeste et rechargez la partie. Les finitions, les préférences et les résultats des jets sont conservés.

**⚙️ Compatibilité**

- Foundry VTT 14 et Dice So Nice! 6.4.6 minimum. Les effets des tests nécessitent le système Polaris 3.1. Les dix dés restent utilisables sans ce système.
- Recette multijoueur sous Foundry 14.371 avec Dice So Nice! 7.0.1 et Polaris 3.1 en versions 0.85.0 et 0.87.0. Contrôles supplémentaires hors serveur avec Dice So Nice! 6.4.6 et 7.0.0.

### 1.4.0 — 29 décembre 2026

**🆕 Nouveautés**

- Le MJ choisit la fréquence des effets. Le mode Complet conserve les cinq résultats. Le mode Discret garde les réussites critiques, les échecs critiques et les catastrophes. Le mode Désactivé suspend les effets sans effacer les réglages.
- Le bouton **Tester les effets Polaris** ouvre un aperçu personnel sans lancer de dés, sans message dans le tchat et sans diffusion aux autres joueurs.

**🎲 Pour le MJ**

- Dans **Paramètres de la partie → Polaris-Dices-Bubu**, choisissez les effets visuels et sonores autorisés et leur fréquence. Sauvegardez avant d’ouvrir l’aperçu. Les deux cases du monde restent décochées par défaut.

**👤 Pour les joueurs**

- Vous pouvez couper séparément les animations et les bruitages pour votre compte, régler le volume de 0 à 100 %, atténuer la lumière ou raccourcir les animations de 40 %. Le son garde sa durée normale.
- **Réduire les flashs** remplace les mouvements par une image fixe en fondu. Pour supprimer toute animation du module, décochez **Afficher les effets visuels**. Les restrictions du MJ restent prioritaires.

**🔄 Migration et mise à jour**

- Aucune migration depuis la 1.3.1. Sauvegardez votre monde avant la mise à jour par manifeste, puis rechargez la partie. Le mode Complet respecte les deux cases existantes du MJ. Les finitions et les résultats des jets sont conservés.

**⚙️ Compatibilité**

- Foundry VTT 14 et Dice So Nice! 6.4.6 minimum. Les effets en jeu accompagnent les tests simples publics du système Polaris 3.1. Les dix dés restent utilisables sans ce système.
- Contrôles automatisés avec Foundry 14.371 et Dice So Nice! 6.4.6, 7.0.0 et 7.0.1. Recette en monde isolé avec Dice So Nice! 7.0.1 et Polaris 3.1 en version 0.85.0.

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
