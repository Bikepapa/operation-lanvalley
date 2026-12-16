# État du projet

Actualisé le **16 décembre 2026**. **R23** sert de référence pour les essais en jeu. **R24B12** est le dernier candidat de test identifié.

Les PK3 et les sources de R23 et R24B12 sont disponibles dans le [dossier Google Drive du projet](https://drive.google.com/drive/folders/1FTKq5tFzRJ4jf2GKox2U3QU_PjyUZFxt?usp=sharing).

## Progression de la carte

- Le barrage de Court conditionne l’ouverture du parcours et le passage du spawn central aux Alliés.
- Le milieu de R23 alterne couloirs et zones de combat. Deux approches mènent au parvis de VI$$LAN, par la rue ou la ferme. Des volumes ferment le grand détour sud.
- Après la brèche et le vol du routeur, les Alliés peuvent rejoindre le quai par le service ou les jardins. L’annexe fournit à l’Axe un point de réapparition avancé à la vague suivante, avec un repli disponible.

## Tests et constats

| Contrôle | R23 | R24B12 |
| --- | --- | --- |
| Intégrité PK3 | Contrôlée. BSP, MAP, script et fichier de mode présents. | Contrôlée. BSP, MAP, script et fichier de mode présents. |
| Compilation Q3Map2 | BSP, VIS et LIGHT terminés. Trois avertissements de triangulation. | BSP, VIS rapide et LIGHT terminés. Trois avertissements de triangulation et directive shader `q3map_surfacesurfaceparm` inconnue. |
| Entités et collisions | 80 positions de spawn et passages documentés. | 80 entités de spawn présentes dans le BSP et script de mission identique à R23. Analyse de collision sur grille pour les volumes statiques `solid` et `playerclip`. Les collisions des volumes dynamiques, les surfaces courbes ou maillées et les sauts restent à contrôler. |
| Objective et Stopwatch | Progression du barrage à l’extraction et réinitialisation testées avec un client, avec repositionnements entre certains tronçons. Réapparition Axe confirmée à l’annexe. | Essais en jeu à faire. |
| Opposition réelle à 12–32 joueurs | À tester. | À tester. |

Le titre interne du BSP R24B12 affiche encore `Prototype R24-B.8` et son PK3 embarque un ancien rapport R22. Pour identifier le build testé, relève le nom du BSP `lanvalley_r24b12` et l’empreinte du PK3 dans le [guide d’installation](INSTALLATION.md).

## Suite du projet

- **R24-A** poursuit le travail sur la géométrie de R23 et l’architecture du village.
- **R24-B** travaille l’ambiance de VI$$LAN et de la gare. Le prochain contrôle en jeu doit couvrir le barrage, la bascule des spawns, la brèche, le routeur, le renfort Axe, les deux sorties et la réinitialisation. Les passages doivent être parcourus avec les deux équipes pour vérifier les contournements et les lignes de vue.
- **R24-C** est consacrée à l’équilibrage. Le test à 12–32 joueurs doit mesurer le temps de réaction de l’Axe après le vol, la viabilité des deux sorties et les possibilités de bloquer les spawns, en Objective et en Stopwatch.
