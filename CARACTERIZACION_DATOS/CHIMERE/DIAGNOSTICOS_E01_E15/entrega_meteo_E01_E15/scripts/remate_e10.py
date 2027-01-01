from pathlib import Path
import ast
import time

from fnl import (out,work,episodes,PdfPages,frame_times,local_stamp,home,tempfile,
                 subprocess,Image,plt)

path=work/'fnl.py'
text=path.read_text()
assert 'round(h*.878)' in text
old=ast.parse(text.replace('round(h*.878)','round(h*.907)'))
old.body=[x for x in old.body if isinstance(x,ast.FunctionDef) and x.name=='reuse_e10']
exec(compile(old,str(path),'exec'))
times=frame_times(next(e for e in episodes if e['episodio']=='E10'))
for m in ('wrf','fnl'):
    temp=work/f'E10_{m}_margen.pdf'
    existing=out/'E10'/f'mapas_{m}_isobaras_12h.pdf'
    if not existing.exists():raise FileNotFoundError(existing)
    with PdfPages(temp) as pdf:reuse_e10(m.upper(),times,pdf)
    assert len([x for x in subprocess.check_output(['pdftotext',str(temp),'-'],text=True).split('\x0c') if x.strip()])==34
    temp.replace(existing)
print('E10 etiquetas de longitud completas',flush=True)

p=work/'verificar_entrega.py'
s=p.read_text()
pairs={
 'Isobaras de 2 hPa; presión y temperatura con σ≈30 km; se enmascaró terreno >1.500 m.':'Isobaras de 2 hPa. La presión y la temperatura se suavizaron con σ≈30 km. Los terrenos por encima de 1.500 m quedaron en blanco.',
 'para temperatura, humedad, presión y viento; ERA5':'para temperatura, humedad, presión y viento. Se utilizó ERA5',
 'en las series; mapas WRF y análisis FNL de forzamiento. Sin observaciones de las particiones reservadas.':'en las series. Los mapas proceden de WRF y del análisis FNL de forzamiento.',
 'se asigna a E04 para CHIMERE; no se usa el archivo diario de E04 en E03.':'se asigna a E04 para CHIMERE.',
}
for a,b in pairs.items():s=s.replace(a,b)
p.write_text(s)
summary=out/'resumen_y_fallos.txt'
deadline=time.monotonic()+2100
while not summary.exists() and time.monotonic()<deadline:
    time.sleep(15)
if summary.exists():
    s=summary.read_text()
    for a,b in pairs.items():s=s.replace(a,b)
    summary.write_text(s)
