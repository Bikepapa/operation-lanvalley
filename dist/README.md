# Obtenir la carte VI$$LAN XXX

Le dépôt contient le PK3 en douze blocs pour faciliter le transfert. Les blocs seuls ne sont pas lisibles par le jeu.

## Windows

1. [Télécharger le dépôt complet](https://github.com/Bikepapa/operation-lanvalley/archive/refs/heads/main.zip) et choisir **Extraire tout**.
2. Dans le dossier extrait, ouvrir `dist` et lancer `Assembler.cmd`. Le script fonctionne hors ligne. Il crée le PK3 à côté du script, vérifie sa taille et son empreinte SHA-256, puis affiche le résultat. Il laisse les fichiers existants intacts.
3. Copier uniquement **lanvalley_xxx.pk3** dans `etmain`. Déplacer les anciennes versions LANVALLEY en dehors du dossier. Démarrer le jeu et entrer `/devmap lanvalley_xxx` dans la console pour explorer la carte.

## Linux ou macOS

Depuis le dossier extrait, avec Python 3, lancer `python3 dist/assembler.py`. Le PK3 est créé dans `dist`. La vérification est automatique.

## Vérification manuelle

Le fichier doit peser 27 517 206 octets. Son empreinte SHA-256 est `879124a2a4cb6fae11c54335bd1c2c56973818d22dbc31a436c57319cb2cdcfa`.

Les sources du niveau, son script, les journaux et le rapport se trouvent aussi dans le PK3. Une copie du fichier peut s’ouvrir comme une archive ZIP.

[Installation en jeu](../INSTALLATION.md) · [État du projet](../STATUS.md)
