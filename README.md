# Polaris-Dices-Bubu

**Version 1.1.0** · [💗 Soutenir mon travail sur GitHub Sponsors](https://github.com/sponsors/lbuisson?utm_source=chatgpt.com)

Dix dés en acier marin patiné pour **Foundry Virtual Tabletop v14** et **Dice So Nice 6.4.6**. Chaque joueur choisit parmi huit finitions. **Abysses** conserve le bleu d’origine. Les autres finitions changent la teinte de l’acier et gardent les mêmes gravures, les mêmes coraux et les mêmes inserts cyan. Le D4 se lit au sommet, avec des chiffres et un Ω agrandis et mieux détachés du fond.

![Les huit finitions, simulation à partir des textures du module](Polaris-Dices-Bubu-finitions.jpg)

*Simulation des finitions. Dans Foundry, l’éclairage et les réglages graphiques influencent le rendu.*

## MJ · Installer le module sur le serveur

> **Depuis la 1.0.1**, utilisez la recherche de mises à jour de Foundry. Le préréglage existant conserve le bleu Abysses. Depuis la 1.0.0, suivez la procédure de réinstallation ci-dessous.

L’installation se fait une seule fois sur le serveur. L’activation se fait dans chaque monde concerné.

1. Installez [Dice So Nice](https://foundryvtt.com/packages/dice-so-nice/) **6.4.6**. Cette version précise est requise par Polaris-Dices-Bubu 1.1.0.
2. Sur l’écran de configuration du serveur Foundry v14, ouvrez **Modules additionnels → Installer un module**.
3. Copiez l’adresse ci-dessous dans le champ **URL du manifeste**, puis cliquez sur **Installer**.

```text
https://github.com/lbuisson/Polaris-Dices-Bubu/releases/latest/download/module.json
```

4. Ouvrez le monde et activez **Dice So Nice!** et **Polaris-Dices-Bubu** dans **Gestion des modules**. Enregistrez et rechargez la partie.
5. Partagez cette page avec les joueurs. Pour utiliser ces dés en tant que MJ, suivez vous aussi les étapes de la section Joueurs.

**Vous utilisez la 1.0.0 ?** La 1.0.1 a changé l’identifiant du module. Faites une sauvegarde et désactivez la 1.0.0 dans les mondes concernés. Depuis la configuration du serveur, désinstallez uniquement l’ancien module de dés Polaris. Conservez Dice So Nice. Réinstallez ensuite par le manifeste ci-dessus et réactivez le module dans chaque monde. Chaque joueur doit sélectionner à nouveau le préréglage et le thème. Pour les versions suivantes gardant le même identifiant, utilisez la recherche de mises à jour de Foundry.

**Installation manuelle** — télécharger le fichier `Polaris-Dices-Bubu-1.1.0.zip` joint à la [version 1.1.0](https://github.com/lbuisson/Polaris-Dices-Bubu/releases/tag/v1.1.0). Arrêter Foundry, sauvegarder l’ancienne installation hors de Data/modules, puis extraire le contenu dans `Data/modules/Polaris-Dices-Bubu/`. Vérifier le chemin `Data/modules/Polaris-Dices-Bubu/module.json`. Les archives « Source code » générées par GitHub contiennent uniquement la page de présentation, ses illustrations et le manifeste.

## Joueurs · Choisir vos dés

**Vous n’avez rien à télécharger.** Une fois les deux modules activés par le MJ, rejoignez la partie. Chaque joueur peut choisir son apparence sans modifier celle des autres.

1. Ouvrez les paramètres de Foundry avec la roue dentée, puis **Configurer les options → Modules → Dice So Nice!**.
2. Cliquez sur **Modifier mes dés**, puis ouvrez **Apparence**. Sélectionnez **Global** sous l’aperçu pour appliquer le thème à tous les dés.
3. Sous **Préréglages de dés (faces)**, ouvrez le groupe **Polaris-Dices-Bubu** et sélectionnez votre finition. Gardez le même thème pour les huit couleurs.

| Réglage | Valeur |
| --- | --- |
| Préréglages de dés (faces) | **Polaris-Dices-Bubu · Abysses** pour le bleu, ou l’une des sept autres finitions |
| Thème | **Polaris-Dices-Bubu** |

4. Laissez **Texture**, **Matériau** et **Police** sur **Auto**. Cliquez sur **Jet de test**, puis sur **Sauvegarder**.
5. Pour essayer les dés en privé, saisissez `/selfroll 1d20` dans le tchat. Pour voir la pièce au léviathan, essayez `/selfroll 4dc`.

| Finition | Couleur | Finition | Couleur |
| --- | --- | --- | --- |
| Abysses | Bleu nuit | Anomalie | Violet abyssal |
| Réacteur | Rouge industriel | Orichalque | Laiton ancien |
| Émeraude | Vert marin | Titane | Argent satiné |
| Cuivre | Cuivre oxydé | Obsidienne | Anthracite |

**Le thème est absent ?** Demandez au MJ de vérifier que les deux modules sont actifs, puis rechargez la partie. Si les jets apparaissent uniquement dans le tchat, vérifiez **Activer les dés 3D** dans Dice So Nice.

![Aperçu de la version précédente dans Foundry VTT](Polaris-Dices-Bubu-FoundryVTT.png)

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

## Crédits

### Univers de Polaris

**Polaris**, un jeu de rôle de Philippe TESSIER.<br>
© 2016 Black Book Editions - Tous droits réservés.

### Dés et module Foundry VTT

Création communautaire indépendante de Laurent Buisson (bubu). Visuels, développement et documentation réalisés avec l’aide de l’IA. Projet sans affiliation officielle avec les éditeurs de Polaris et de Foundry VTT ni avec les auteurs de [Dice So Nice](https://foundryvtt.com/packages/dice-so-nice/).

Ces dés vous plaisent ? Vous pouvez soutenir le travail de Laurent sur Polaris.

[💗 Soutenir mon travail sur GitHub Sponsors](https://github.com/sponsors/lbuisson?utm_source=chatgpt.com)
