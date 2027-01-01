"""Extrae de los archivos IGRA v2 completos los sondeos del 26/09 al 04/10/2019."""
import zipfile
from pathlib import Path
P=Path.home()/'historia_fisica_E01_20261231/datos'; O=Path(__file__).resolve().parents[1]/'datos/igra'
for z in sorted(P.glob('*M000*.zip')):
    k=False; n=0; f=zipfile.ZipFile(z)
    with f.open(f.namelist()[0]) as e, open(O/f'{z.stem}.txt','w') as s:
        for l in e:
            if l[:1]==b'#': 
                date = int(l[13:17]+l[18:20]+l[21:23])
                k = 20190926 <= date <= 20191004
                n += k
                if date > 20191004: break
            if k: s.write(l.decode())
    print(z.stem,n)
