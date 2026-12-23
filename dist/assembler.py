"""Assemble and validate the archived map locally. Requires Python 3."""
from pathlib import Path
import hashlib, zipfile, io

root = Path(__file__).resolve().parent
output = root / "lanvalley_xxx.pk3"
parts = [root / ("part-%02d" % i) for i in range(1, 13)]
data = b"".join(part.read_bytes() for part in parts)
digest = "879124a2a4cb6fae11c54335bd1c2c56973818d22dbc31a436c57319cb2cdcfa"
if len(data) != 27517206 or hashlib.sha256(data).hexdigest() != digest:
    raise SystemExit("Blocs incomplets ou corrompus. Téléchargez à nouveau le dépôt.")
with zipfile.ZipFile(io.BytesIO(data)) as z:
    if z.testzip() is not None or "maps/lanvalley_xxx.bsp" not in z.namelist():
        raise SystemExit("Archive non valide.")
if output.exists():
    if output.read_bytes() != data:
        raise SystemExit("Un fichier différent existe déjà. Aucun remplacement.")
else:
    with output.open("xb") as f:
        f.write(data)
print("PK3 vérifié", output)
