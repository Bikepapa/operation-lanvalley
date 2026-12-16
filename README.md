# Operation LANVALLEY – Court

Carte communautaire pour **Wolfenstein: Enemy Territory / ET: Legacy**, située à Court, dans le Jura bernois. Le projet vise des parties **Objective** et **Stopwatch** de **12 à 32 joueurs**. La durée configurée dans la carte est de **30 minutes**.

Les Alliés ouvrent le barrage de Court, forcent l’entrée de la salle VI$$LAN, puis transportent le routeur jusqu’au dépôt du quai 1. L’Axe défend la progression et peut se redéployer par l’annexe de la gare après le vol.

## Téléchargements

| Version | Fichier | Utilisation |
| --- | --- | --- |
| **R24B12** | `lanvalley_r24b12_test.pk3` | Dernier build de développement. Compilation et contrôle de collision statique documentés. Validation en jeu à faire. |
| **R23** | `lanvalley_r23.pk3` | Référence de comparaison. Progression et réinitialisation testées sur un client ET: Legacy, en Objective et Stopwatch. |

[Télécharger les PK3 et les sources de R23 et R24B12 sur Google Drive](https://drive.google.com/drive/folders/1FTKq5tFzRJ4jf2GKox2U3QU_PjyUZFxt?usp=sharing).

[Installation et commandes](INSTALLATION.md) · [État du projet et tests restants](STATUS.md)

## Développement

Le workflow manuel [Q3Map2 toolchain diagnostic](.github/workflows/toolchain.yml) compile et contrôle l’outil Q3Map2 sous Linux. Chaque PK3 de test embarque le BSP compilé, la source MAP et le script de mission correspondant.

Publier uniquement les ressources dont la redistribution est autorisée.
