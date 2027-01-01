"""Avance de la lectura de AOD: posicion en la lista de los archivos abiertos."""
import os,glob
from pathlib import Path
B=Path.home()/"tesis/data/modis/aod/raw"
for y in ("2019","2020"):
    fs=[str(f) for m,hh in(("MOD04_L2",("12","13","14","15")),("MYD04_L2",("16","17","18","19"))) for f in (B/m/y).glob("*/*.hdf") if f.name.split(".")[2][:2] in hh]
    pos={f:i for i,f in enumerate(fs)}; o=[]
    for d in glob.glob("/proc/[0-9]*/fd/*"):
        try: r=os.readlink(d)
        except OSError: continue
        if r in pos: o.append(pos[r])
    print(y,len(fs),"abiertos en",sorted(o))
