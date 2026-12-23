![Opération LANVALLEY – Façade de la salle VI$$LAN XXX à Court](images/banniere.jpg)

# Opération LANVALLEY – Court · VI$$LAN XXX

Carte pour **Wolfenstein: Enemy Territory** et **ET: Legacy**. Objective et Stopwatch · 12 à 32 joueurs · 30 minutes.

## [Télécharger la carte prête à jouer · 11,2 Mo](https://github.com/Bikepapa/operation-lanvalley/raw/refs/heads/main/lanvalley_xxx.pk3)

1. Ferme le jeu et déplace les anciennes versions de LANVALLEY hors du dossier `etmain`.
2. Copie **lanvalley_xxx.pk3** tel quel dans `etmain`. Garde les fichiers d’origine du jeu en place.
3. Lance le jeu et ouvre la console avec la touche sous Échap. Pour visiter la carte en solo, tape `/devmap lanvalley_xxx`.

En LAN, copie le même PK3 sur le serveur et sur chaque poste. Si le serveur tourne déjà, tape `map lanvalley_xxx` dans sa console.

## Mission

Les Alliés font sauter le barrage à l’ouest, ouvrent la salle VI$$LAN et volent le routeur. Pour gagner, ils doivent le déposer sur le quai 1, devant le train. L’Axe doit empêcher le dépôt jusqu’à la fin du temps imparti.

[![Vue du dessus de toute la carte de Court, du barrage à l’ouest au quai 1 à l’est, en passant par la salle VI$$LAN](images/carte.jpg)](images/carte.jpg)

## Lancer un serveur dédié en LAN

Ouvre un terminal dans le dossier d’installation d’**ET: Legacy**, à côté du dossier `etmain`. La commande lance **LANVALLEY-XXX** en mode **Objective** pour **32 joueurs** sur le port **UDP 27960**.

**Windows · PowerShell**

```powershell
.\etlded.exe +set dedicated 1 +set fs_game legacy +set net_port 27960 +set sv_hostname LANVALLEY-XXX +set sv_maxclients 32 +set g_gametype 2 +map lanvalley_xxx
```

**Linux · x86-64**

```bash
./etlded.x86_64 +set dedicated 1 +set fs_game legacy +set net_port 27960 +set sv_hostname LANVALLEY-XXX +set sv_maxclients 32 +set g_gametype 2 +map lanvalley_xxx
```

Si le binaire Linux s’appelle `etlded`, utilise `./etlded` en début de commande. Pour jouer en **Stopwatch**, remplace `+set g_gametype 2` par `+set g_gametype 3` avant le lancement.

### Rejoindre la partie

Laisse la console du serveur ouverte. Dans la console du jeu, remplace `192.168.1.50` par l’adresse IP locale du serveur.

```text
/connect 192.168.1.50:27960
```

Si tu joues sur le PC qui héberge la partie, utilise `/connect 127.0.0.1:27960`.
