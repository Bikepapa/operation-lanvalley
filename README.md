# Operation LANVALLEY – Court · VI$$LAN XXX

Carte communautaire de **Wolfenstein: Enemy Territory**, située à Court dans le Jura bernois. La partie dure **30 minutes** en mode Objective ou Stopwatch. La carte est conçue pour **12 à 32 joueurs**.

**Édition XXX · 23 décembre 2026**  
[Télécharger le ZIP](https://github.com/Bikepapa/operation-lanvalley/archive/refs/heads/main.zip) · [Reconstituer le PK3](dist/README.md) · [Installation](INSTALLATION.md) · [Contrôles](STATUS.md) · [Recompiler la carte](BUILD.md)

![Façade de la salle communale à Court](docs/court.jpg)

*Vue calculée depuis le BSP. Éclairage et ciel simplifiés.*

## Déroulement de la manche

1. **Barrage.** Les Alliés posent la dynamite sur la face ouest. La destruction du barrage ouvre le passage B et transfère le centre aux Alliés. L’Axe se replie dans la cour du char.
2. **VI$$LAN.** Les Alliés ouvrent la porte renforcée et volent le routeur. L’Axe se replie dans l’annexe sud-est au vol.
3. **Quai 1.** Le porteur passe par le service ou les jardins et dépose le routeur devant le train. Le balcon du bâtiment 4 donne sur le quai. La voie reste fermée.

## Sources et versions précédentes

Le PK3 contient les sources MAP et SCRIPT, les ressources de la carte, les crédits et les journaux. Le [script de mission](maps/lanvalley_xxx.script) est aussi consultable séparément.

| Version | Fichier | Utilisation |
| --- | --- | --- |
| **R24B12** | `lanvalley_r24b12_test.pk3` | Ancienne version de développement. Compilation et contrôle de collision statique documentés. Validation en jeu à faire. |
| **R23** | `lanvalley_r23.pk3` | Référence de comparaison. Progression et réinitialisation testées sur un client ET: Legacy, en Objective et Stopwatch. |

[Télécharger les PK3 et les sources de R23 et R24B12 sur Google Drive](https://drive.google.com/drive/folders/1FTKq5tFzRJ4jf2GKox2U3QU_PjyUZFxt?usp=sharing).

## Développement

Le workflow manuel [Q3Map2 toolchain diagnostic](.github/workflows/toolchain.yml) compile et contrôle l’outil Q3Map2 sous Linux. Chaque PK3 de test embarque le BSP compilé, la source MAP et le script de mission correspondant.

Publier uniquement les ressources dont la redistribution est autorisée.
