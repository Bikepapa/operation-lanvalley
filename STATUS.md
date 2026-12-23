# État du projet au 23 décembre 2026

**VI$$LAN XXX** est la version finalisée. Le tracé validé en P04G et la passe graphique P04H sont conservés. L’enseigne porte désormais « COURT / XXX ».

## Compilation et vérifications

| Contrôle | Résultat |
| --- | --- |
| [BSP](docs/BSP.log) · [VIS](docs/VIS.log) · [LIGHT](docs/LIGHT.log) | 0 avertissement, 0 erreur |
| Géométrie | Trois chevauchements supprimés. Même volume occupé que dans la P04H. |
| Déplacements | 40 itinéraires testés avec deux marges, 80 positions de départ vérifiées. |
| Objectifs | Script inchangé. Vol, perte, restitution, dépôt et remise à zéro simulés. |
| Bâtiment 4 | Entrées ouest et nord accessibles. Trois lignes de vue vérifiées depuis le balcon vers le quai 1. |
| Distribution | 419 fichiers vérifiés dans le PK3. Empreinte dans le [guide](INSTALLATION.md). |

[Rapport détaillé des contrôles](docs/CONTROLES.txt)

## Validation en jeu encore à faire

Aucun essai en moteur de cette édition. Tester une manche complète dans les deux modes sur Enemy Territory puis ET: Legacy. Contrôler le désamorçage depuis la face ouest, les renforts à chaque transition, les tirs du balcon, les effets animés et les performances à 12, 24 et 32 joueurs.

## Historique de R23 et R24B12

Les PK3 et les sources de R23 et R24B12 sont disponibles dans le [dossier Google Drive du projet](https://drive.google.com/drive/folders/1FTKq5tFzRJ4jf2GKox2U3QU_PjyUZFxt?usp=sharing).

### Progression de la carte

- Le barrage de Court conditionne l’ouverture du parcours et le passage du spawn central aux Alliés.
- Le milieu de R23 alterne couloirs et zones de combat. Deux approches mènent au parvis de VI$$LAN, par la rue ou la ferme. Des volumes ferment le grand détour sud.
- Après la brèche et le vol du routeur, les Alliés peuvent rejoindre le quai par le service ou les jardins. L’annexe fournit à l’Axe un point de réapparition avancé à la vague suivante, avec un repli disponible.

### Tests et constats

| Contrôle | R23 | R24B12 |
| --- | --- | --- |
| Intégrité PK3 | Contrôlée. BSP, MAP, script et fichier de mode présents. | Contrôlée. BSP, MAP, script et fichier de mode présents. |
| Compilation Q3Map2 | BSP, VIS et LIGHT terminés. Trois avertissements de triangulation. | BSP, VIS rapide et LIGHT terminés. Trois avertissements de triangulation et directive shader `q3map_surfacesurfaceparm` inconnue. |
| Entités et collisions | 80 positions de spawn et passages documentés. | 80 entités de spawn présentes dans le BSP et script de mission identique à R23. Analyse de collision sur grille pour les volumes statiques `solid` et `playerclip`. Les collisions des volumes dynamiques, les surfaces courbes ou maillées et les sauts restent à contrôler. |
| Objective et Stopwatch | Progression du barrage à l’extraction et réinitialisation testées avec un client, avec repositionnements entre certains tronçons. Réapparition Axe confirmée à l’annexe. | Essais en jeu à faire. |
| Opposition réelle à 12–32 joueurs | À tester. | À tester. |

Le titre interne du BSP R24B12 affiche encore `Prototype R24-B.8` et son PK3 embarque un ancien rapport R22. Pour identifier le build testé, relève le nom du BSP `lanvalley_r24b12` et l’empreinte du PK3 dans le [guide d’installation](INSTALLATION.md).
