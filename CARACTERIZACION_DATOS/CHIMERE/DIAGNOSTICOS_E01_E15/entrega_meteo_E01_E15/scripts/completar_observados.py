import sys
from time import sleep, monotonic
import traceback
import subprocess
from pathlib import Path

from regionales import episodes,root,work,main,prefetch

with (work/'observados_reintento.tsv').open('w') as log:
    log.write('episodio\tproducto\tmotivo\n')
    for e in episodes[:10]:
        ep=e['episodio']
        stop=monotonic()+550
        wrf=work/f'{ep}_wrf.npz'
        pm=work/f'{ep}_pm.npz'
        chart=root/ep/'mapas_wrf_isobaras_12h.pdf'
        while monotonic()<stop:
            if wrf.exists() and pm.exists() and chart.exists() and subprocess.run(['pdfinfo',str(chart)],capture_output=True).returncode==0:
                break
            sleep(4)
        try:
            prepared=(wrf,pm,None) if wrf.exists() and pm.exists() else prefetch(e)
            for row in main(e,prepared):
                log.write('\t'.join(map(str,row))+'\n')
        except Exception as exc:
            traceback.print_exc()
            log.write(f'{ep}\tpaquete local\t{exc!s}\n')
        log.flush()
