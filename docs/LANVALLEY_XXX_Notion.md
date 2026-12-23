# Operation LANVALLEY – Court · VI$$LAN XXX

**Version finale du 23 décembre 2026**

Carte communautaire de **Wolfenstein: Enemy Territory**, située à Court dans le Jura bernois. La partie dure **30 minutes** en mode Objective ou Stopwatch. La carte est conçue pour **12 à 32 joueurs**.

[Reconstituer le PK3](https://github.com/Bikepapa/operation-lanvalley/blob/main/dist/README.md) · [Dépôt du projet](https://github.com/Bikepapa/operation-lanvalley)

## Installation

Fermer le jeu et sortir les anciennes versions de LANVALLEY du dossier `etmain`. Depuis le dépôt GitHub, extraire le ZIP complet et lancer `dist/Assembler.cmd` sous Windows ou `python3 dist/assembler.py` sous Linux et macOS. Copier ensuite le même fichier `lanvalley_xxx.pk3` intact sur le serveur et les postes. Conserver les fichiers d’origine du jeu.

- Visite en solo avec `/devmap lanvalley_xxx`.
- Serveur avec `/map lanvalley_xxx`. Choisir `g_gametype 2` pour Objective ou `g_gametype 3` pour Stopwatch.

## Déroulement de la manche

1. **Barrage.** Les Alliés posent la dynamite sur la face ouest. La destruction du barrage ouvre le passage B et transfère le centre aux Alliés. L’Axe se replie dans la cour du char.
2. **VI$$LAN.** Les Alliés ouvrent la porte renforcée et volent le routeur. L’Axe se replie dans l’annexe sud-est au vol.
3. **Quai 1.** Le porteur passe par le service ou les jardins et dépose le routeur devant le train. Le balcon du bâtiment 4 donne sur le quai. La voie reste fermée.

## Renforts et défense

Les Alliés partent à l’ouest, puis au centre. L’Axe passe du centre à la cour du char, puis à l’annexe. Si le routeur tombe, l’Axe conserve l’annexe. Si le routeur revient à la salle, l’Axe retrouve la cour du char. Les deux équipes peuvent emprunter l’entrée est de la ferme et les deux entrées du bâtiment 4.

## Édition XXX

L’enseigne de la salle a été corrigée. La géométrie occupée et le script de mission restent identiques à la P04H. Le PK3 inclut les sources et les journaux.

- BSP, VIS et LIGHT terminés sans erreur ni avertissement.
- 40 itinéraires et 80 positions de départ vérifiés. Déroulement de manche simulé.
- À confirmer en match sur les deux modes, notamment la défense du barrage, les tirs depuis le balcon et les performances.

[Rapport technique](https://github.com/Bikepapa/operation-lanvalley/blob/main/docs/CONTROLES.txt) · [Guide d’installation](https://github.com/Bikepapa/operation-lanvalley/blob/main/INSTALLATION.md)

**SHA-256 du PK3**

`879124a2a4cb6fae11c54335bd1c2c56973818d22dbc31a436c57319cb2cdcfa`
