![Opération LANVALLEY – Façade de la salle VI$$LAN XXX à Court](images/banniere.jpg)

# Opération LANVALLEY – Court · VI$$LAN XXX

Carte pour **Wolfenstein: Enemy Territory** et **ET: Legacy**. Objective et Stopwatch · 12 à 32 joueurs · 30 minutes.

## [Télécharger la carte prête à jouer · 11,2 Mo](https://github.com/Bikepapa/operation-lanvalley/raw/refs/heads/main/lanvalley_xxx.pk3)

1. Ferme le jeu et déplace les anciennes versions de LANVALLEY hors du dossier `etmain`.
2. Copie **lanvalley_xxx.pk3** tel quel dans `etmain`. Garde les fichiers d’origine du jeu en place.
3. Lance le jeu et ouvre la console avec la touche sous Échap. Pour visiter la carte en solo, tape `/devmap lanvalley_xxx`.

En LAN, copie le même PK3 sur le serveur et sur chaque poste. Si le serveur tourne déjà, tape `map lanvalley_xxx` dans sa console.

## Mission

### La Connexion éternelle

Après avoir vaincu le Minotaure et franchi l'Horizon de la Visse Cosmique, les Adorateurs de la Visse se fixèrent un nouvel objectif : coloniser leur Terre promise, **Court, un paisible village du Jura bernois**, et y établir le premier sanctuaire permanent de la Visse.

À l'occasion de la **VI$$LAN XXX**, les Visseurs proclamèrent leur indépendance et jurèrent de ne plus jamais quitter la LAN. Affranchis des contraintes du monde extérieur, ils entendaient bâtir une nouvelle civilisation fondée sur la Foi, la Fraternité et la Connexion éternelle.

Inquiètes de cette sécession, les autorités ordonnèrent aux forces alliées de reprendre le contrôle de Court. Leur mission : dérober le Routeur sacré, couper la Connexion et contraindre les Visseurs à retourner à la vie civile.

Les forces de l'Axe, ayant rallié la cause des Visseurs, prêtèrent serment de protéger leur sanctuaire et leur droit inaliénable de jouer pour l'éternité.

Pour réussir l'invasion de Court, les Alliés devront impérativement compter sur leurs ingénieurs. Ils devront détruire le barrage à l'ouest du village, faire sauter la porte renforcée de la salle VI$$LAN, dérober le Routeur sacré et l'évacuer par le train stationné sur le quai n°1.

Les gardiens de la Visse disposent de trente minutes pour repousser l'envahisseur et préserver leur utopie.

Quant à Baboulinet, son allégeance demeure incertaine. Il aurait été aperçu aux abords du village, au volant d'une Dodge Charger bleu anthracite, réclamant des cigarettes aux soldats des deux camps.

> **LET THE WORLD BURN.**
>
> **THE LAN MUST GO ON.**

## Map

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

## Sources et recompilation

[Télécharger lanvalley_xxx_source.zip](https://github.com/Bikepapa/operation-lanvalley/raw/refs/heads/main/lanvalley_xxx_source.zip) · 8,7 Mo

Le ZIP contient la carte éditable `lanvalley_xxx.map`, le script de mission, les ressources personnalisées et le guide `RECOMPILER.md` avec les commandes manuelles BSP, VIS et LIGHT pour Q3Map2 sous Windows et Linux. Il nécessite les trois PK3 de base du jeu et un compilateur Q3Map2 compatible ET.
