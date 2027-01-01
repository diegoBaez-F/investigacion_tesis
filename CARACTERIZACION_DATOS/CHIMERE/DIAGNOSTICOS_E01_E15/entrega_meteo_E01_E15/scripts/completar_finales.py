import json,shlex,subprocess,sys,traceback
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np
import pandas as pd
from regionales import episodes,work,root,main,wrf_io,project,prefetch

def segment(ep,start,stop):
    target=work/f'{ep}_wrf_{start:%Y%m%d}.npz'
    if target.exists():return target
    stage=target.with_suffix('.part')
    arg=['wrf',ep,start.strftime('%Y-%m-%dT00:00:00Z'),stop.strftime('%Y-%m-%dT00:00:00Z'),project,'[]']
    errors=[]
    for remote in (False,True):
        if remote:
            cmd=['ssh','-o','BatchMode=yes','-o','ConnectTimeout=15','compute-0-0',
                 'PYTHONNOUSERSITE=1 '+shlex.join(['/home/dbaez/env/miniconda3/envs/chimere-analysis/bin/python','-B','-',*arg])]
        else:cmd=[sys.executable,'-B','-',*arg]
        try:
            with stage.open('wb') as f:
                p=subprocess.run(cmd,input=wrf_io.encode(),stdout=f,stderr=subprocess.PIPE,timeout=210)
            if p.returncode:raise RuntimeError(p.stderr.decode().strip())
            with np.load(stage) as d:
                assert len(d['t'])==24*(stop-start).days,(len(d['t']),p.stderr.decode())
            stage.replace(target)
            print('E13 RECUPERADO',start,stop,flush=True)
            return target
        except Exception as e:errors.append(repr(e))
    raise RuntimeError(f'{ep} {start} {stop}: {errors}')

def join_e13(paths):
    final=work/'E13_wrf.npz'
    if final.exists():return final
    keys=['t','mt','met','prof','maps']
    rows={k:[] for k in keys}
    for path in paths:
        with np.load(path) as a:
            lat,lon=a['lat'],a['lon']
            for key in keys:rows[key].append(a[key])
    arr={k:np.concatenate(v) for k,v in rows.items()}
    assert len(arr['t'])==792 and len(arr['mt'])==66
    np.savez_compressed(final,lat=lat,lon=lon,**arr)
    return final

with (work/'regionales_finales.tsv').open('w') as log,ThreadPoolExecutor(max_workers=2) as pool:
    log.write('episodio\tproducto\tmotivo\n')
    ep=episodes[12]
    left=pd.Timestamp(ep['inicio']);right=pd.Timestamp(ep['fin_exclusivo'])
    schedule=list(pd.date_range(left,right,freq='5D',inclusive='left'))+[right]
    tasks=[pool.submit(segment,'E13',a,b) for a,b in zip(schedule,schedule[1:])] if not (work/'E13_wrf.npz').exists() else []
    for e in [episodes[13],episodes[14],ep]:
        name=e['episodio']
        try:
            if name=='E13':
                p=(join_e13([f.result() for f in tasks]),None,None)
            else:p=prefetch(e)
            for row in main(e,p):log.write('\t'.join(map(str,row))+'\n')
        except Exception as e:
            traceback.print_exc()
            log.write(f'{name}\tpaquete local\t{e!s}\n')
        log.flush()
