"""Retrotrayectorias HYSPLIT 5.4.2 con GDAS1, 72 h, llegada a Asuncion a 100, 500, 1000 y 1500 m."""
import subprocess,shutil
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
R=Path(__file__).resolve().parents[1]; X=Path.home()/'simulations/engines/hysplit.v5.4.2_x86_64_public'; G=Path.home()/'tesis/data/gdas1/raw'
T={'max_22ago_11h':'19 08 22 15','max_23ago_03h':'19 08 23 07','max_23ago_06h_Cerrito':'19 08 23 10','max_23ago_20h':'19 08 24 00','max_26ago_08h':'19 08 26 12','max_26ago_11h':'19 08 26 15','max_27ago_04h_Cerrito':'19 08 27 08','min_25ago_04h':'19 08 25 08','min_26ago_03h':'19 08 26 07','min_27ago_14h':'19 08 27 18'}
def c(kv):
    n,t=kv; d=R/'hysplit'/n; d.mkdir(parents=True,exist_ok=True)
    for a in ('ASCDATA.CFG',):
        o=next(X.rglob(a),None)
        if o: shutil.copy(o,d/a)
    b=X/'bdyfiles'; s=(d/'ASCDATA.CFG').read_text().split('\n') if (d/'ASCDATA.CFG').exists() else None
    if s: s[-2 if s[-1]=='' else -1]=f"'{b}/'"; (d/'ASCDATA.CFG').write_text('\n'.join(s))
    H=[100,500,1000,1500]; met=['gdas1.aug19.w3','gdas1.aug19.w4']
    (d/'CONTROL').write_text('\n'.join([t,'4']+[f'-25.29 -57.63 {h}.0' for h in H]+['-72','0','10000.0',str(len(met))]+sum([[f'{G}/',m] for m in met],[])+[f'{d}/','tdump'])+'\n')
    r=subprocess.run([X/'exec/hyts_std'],cwd=d,capture_output=True,text=True); (d/'hyts_std.log').write_text(r.stdout+r.stderr); return n,r.returncode,(d/'tdump').exists()
with ThreadPoolExecutor(7) as e:
    for r in e.map(c,T.items()): print(r)
