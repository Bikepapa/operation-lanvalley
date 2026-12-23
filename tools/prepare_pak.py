"""Create a private compiler input. Do not replace or distribute the game archives."""
import sys,zipfile,re
from pathlib import Path
def prepare(source,target):
 source=Path(source).resolve()
 target=Path(target)
 assert not target.exists() and not target.is_symlink() and source!=target.resolve()
 with zipfile.ZipFile(source) as src,zipfile.ZipFile(target,'x',zipfile.ZIP_DEFLATED,compresslevel=1) as dst:
  for f in src.infolist():
   b=src.read(f)
   if f.filename.lower()=='scripts/lights.shader':
    b,n=re.subn(rb'(?im)^([ \t]*)q3map_surfacesurfaceparm([ \t]+nomarks)',rb'\1surfaceparm\2',b)
    print('lights.shader',n,'corrected in private compiler input')
    assert b'q3map_surfacesurfaceparm' not in b
   dst.writestr(f.filename,b)
if __name__=='__main__':prepare(sys.argv[1],sys.argv[2])
