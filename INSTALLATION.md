# Installer Operation LANVALLEY – Court

Utilise une installation fonctionnelle de Wolfenstein: Enemy Territory ou d’ET: Legacy. Les essais en jeu documentés pour R23 ont été réalisés avec **ET: Legacy**.

## Test local

1. Télécharge le PK3 correspondant à la version à tester dans le [dossier Google Drive du projet](https://drive.google.com/drive/folders/1FTKq5tFzRJ4jf2GKox2U3QU_PjyUZFxt?usp=sharing).
2. Ferme le jeu et copie le **PK3 entier** dans le dossier `etmain` utilisé par le jeu. Si le téléchargement contient des parties `.001` et `.002`, place-les dans le même dossier et reconstitue le PK3 avant de le copier. Dans 7-Zip File Manager, sélectionne la partie `.001` et choisis **Fichier → Combiner les fichiers**.
3. Ouvre le jeu, puis sa console. Lance la commande correspondant au BSP contenu dans le PK3.

| PK3 | Commande |
| --- | --- |
| `lanvalley_r23.pk3` | `/map lanvalley_r23` |
| `lanvalley_r24b12_test.pk3` | `/map lanvalley_r24b12` |

Pour éviter qu’un ancien build charge des ressources communes, déplace ses PK3 LANVALLEY hors de `etmain` le temps du test. Garde les PK3 d’origine du jeu en place.

Si la console affiche `Can't find map maps/…`, vérifie le dossier `etmain` réellement utilisé, l’extension `.pk3` et le nom de la carte dans le tableau. Le suffixe `_test` appartient au nom du fichier R24B12. La commande utilise `lanvalley_r24b12`.

## Serveur dédié

Copie le même PK3 dans le dossier `etmain` du serveur. Pour un essai Objective en R23, utilise ces lignes dans la configuration serveur.

```cfg
set g_gametype 2
map lanvalley_r23
```

Utilise `set g_gametype 3` pour Stopwatch et remplace le nom après `map` par `lanvalley_r24b12` pour essayer R24B12. Si le téléchargement automatique de cartes est indisponible sur ton serveur, installe le même PK3 sur chaque client avant la connexion.

## Intégrité des fichiers

| Fichier | Octets | SHA-256 |
| --- | ---: | --- |
| `lanvalley_r23.pk3` | 48 578 126 | `d53a6cde67918b3174b2a9427781d47df6ae5d2394943647ce0cb316bf83482f` |
| `lanvalley_r24b12_test.pk3` | 47 703 883 | `cdf519a79bc1633f37e053247dc5f90af0d8d1b9854a4b8b42833caae0461d36` |
