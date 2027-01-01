"""Extrae de los archivos IGRA v2 completos los sondeos del 03 al 14/09/2019."""
import zipfile
from pathlib import Path
P=Path.home()/'historia_fisica_E01_20261231/datos'; O=Path(__file__).resolve().parents[1]/'datos/igra'
for z in sorted(P.glob('*M000*.zip')):
    k=False; n=0; f=zipfile.ZipFile(z)
    with f.open(f.namelist()[0]) as e, open(O/f'{z.stem}.txt','w') as s:
        for l in e:
            if l[:1]==b'#': k=l[13:20]==b'2019 09' and 3<=int(l[21:23])<=14; n+=k
            if k: s.write(l.decode())
    print(z.stem,n)
