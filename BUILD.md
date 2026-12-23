# Recompiler LANVALLEY XXX

La référence de cette édition est le PK3 décrit dans [INSTALLATION.md](INSTALLATION.md). Il contient les textures, les modèles du projet et les fichiers MAP et SCRIPT. Le dépôt fournit aussi la [source MAP compressée](maps/lanvalley_xxx.map.gz) et le [script](maps/lanvalley_xxx.script).

## Préparation

Utiliser un répertoire de travail vide, distinct du jeu. La compilation du 23 décembre 2026 a utilisé Q3Map2 2.5.17n-git-82161339 avec le profil `et`. Les archives de base viennent de l’installation locale du jeu et ne sont pas distribuées.

Depuis la racine du dépôt, sous Linux, définir `ETMAIN` comme chemin absolu du répertoire etmain du jeu et `Q3MAP2` comme chemin absolu du compilateur. La commande suivante extrait les ressources dans un répertoire temporaire. Elle corrige deux directives de marquage mal orthographiées dans une copie privée de `scripts/lights.shader`. Le paquet d’origine reste intact.

```bash
set -euo pipefail
python3 dist/assembler.py
WORK=$(mktemp -d)
mkdir -p "$WORK/etmain" "$WORK/home"
unzip -q dist/lanvalley_xxx.pk3 -d "$WORK/etmain"
python3 tools/prepare_pak.py "$ETMAIN/pak0.pk3" "$WORK/etmain/pak0.pk3"
cp "$ETMAIN"/pak{1,2}.pk3 "$WORK/etmain/"
gzip -dc maps/lanvalley_xxx.map.gz > "$WORK/etmain/maps/lanvalley_xxx.map"
cp maps/lanvalley_xxx.script "$WORK/etmain/maps/"
export HOME="$WORK/home"
MAP="$WORK/etmain/maps/lanvalley_xxx.map"
BASE=(-game et -fs_basepath "$WORK" -threads 6 "$MAP")
"$Q3MAP2" -meta "${BASE[@]}" 2>&1 | tee "$WORK/BSP.log"
"$Q3MAP2" -vis -merge "${BASE[@]}" 2>&1 | tee "$WORK/VIS.log"
"$Q3MAP2" -light -fast -filter -samples 2 -patchshadows -dirty -dirtdepth 96 -dirtscale 1.45 "${BASE[@]}" 2>&1 | tee "$WORK/LIGHT.log"
if grep -Ei 'warning|error|leaked' "$WORK"/*.log; then exit 1; fi
test -s "$WORK/etmain/maps/lanvalley_xxx.bsp"
echo "$WORK"
```

Ne jamais empaqueter les fichiers pak0, pak1 ou pak2. Le résultat est un BSP de travail. Toute modification de la géométrie exige une nouvelle vérification des collisions et de la carte de hauteur avant diffusion. Les journaux de la version livrée sont dans [STATUS.md](STATUS.md).
