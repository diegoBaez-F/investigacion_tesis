"""Extrae de los archivos IGRA v2 completos los sondeos de E13 y días contiguos."""
import sys
sys.dont_write_bytecode = True
import zipfile
from pathlib import Path
from ventana import INICIO_UTC, FIN_UTC, H1

a = int((INICIO_UTC - 24 * H1).strftime('%Y%m%d'))
b = int((FIN_UTC + 24 * H1).strftime('%Y%m%d'))
P = Path.home() / 'historia_fisica_E01_20261231/datos'
O = Path(__file__).resolve().parents[1] / 'datos/igra'
O.mkdir(parents=True, exist_ok=True)

for z in sorted(P.glob('*M000*.zip')):
    k = False
    n = 0
    with zipfile.ZipFile(z) as f, f.open(f.namelist()[0]) as e, open(O / f'{z.stem}.txt', 'w') as s:
        for l in e:
            if l[:1] == b'#':
                date = int(l[13:17] + l[18:20] + l[21:23])
                k = a <= date <= b
                n += int(k)
                if date > b:
                    break
            if k:
                s.write(l.decode())
    print(z.stem, n)
