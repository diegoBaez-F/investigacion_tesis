"""Comprobación independiente de localizadores impreso/PDF citados por Codex en C3.

Para cada par (obra, página impresa, página PDF) extrae la página PDF con pdftotext y
busca el número impreso en el encabezado o pie. Escribe volcados en /tmp/c3_val/.
"""
import re
import subprocess
from pathlib import Path

B = Path('/home/dbaez/biblioteca_tesis')
OBRAS = {
    'Hastie': B / 'inteligencia_artificial/03_aprendizaje_estadistico/Hastie2009.pdf',
    'Shumway': B / 'inteligencia_artificial/02_series_temporales/Shumway2011.pdf',
    'Brockwell': B / 'inteligencia_artificial/02_series_temporales/Brockwell2016.pdf',
    'Wilks': B / 'inteligencia_artificial/08_evaluacion_y_calidad_aire/Wilks2006.pdf',
    'Seinfeld': B / 'ciencias_atmosfericas/Seinfeld_Pandis_Atmospheric_Chemistry_and_Physics.pdf',
}
CITAS = [
    ('Hastie', 219, 238), ('Hastie', 228, 247), ('Hastie', 229, 248), ('Hastie', 63, 82), ('Hastie', 66, 85),
    ('Hastie', 232, 251), ('Hastie', 254, 273), ('Hastie', 255, 274), ('Hastie', 18, 37), ('Hastie', 28, 47),
    ('Shumway', 28, 41), ('Shumway', 319, 330), ('Shumway', 320, 331), ('Shumway', 355, 366),
    ('Brockwell', 23, 38), ('Brockwell', 93, 106), ('Brockwell', 94, 107), ('Brockwell', 184, 195),
    ('Brockwell', 185, 196), ('Brockwell', 314, 322), ('Brockwell', 260, 269),
    ('Wilks', 144, 163), ('Wilks', 259, 278), ('Wilks', 352, 371), ('Wilks', 363, 382), ('Wilks', 364, 383),
    ('Seinfeld', 1016, 1044), ('Seinfeld', 1017, 1045),
]
OUT = Path('/tmp/c3_val')
OUT.mkdir(exist_ok=True)
for obra, imp, pdf in CITAS:
    txt = OUT / f'{obra}_{pdf}.txt'
    subprocess.run(['pdftotext', '-layout', '-f', str(pdf), '-l', str(pdf), str(OBRAS[obra]), str(txt)], check=True)
    t = txt.read_text(errors='ignore')
    lines = [l.strip() for l in t.splitlines() if l.strip()]
    cabeza = ' | '.join(lines[:2])[:90]
    pie = lines[-1][:40] if lines else ''
    found = bool(re.search(r'(^|\s)%d(\s|$)' % imp, '\n'.join(lines[:3] + lines[-3:])))
    print(f'{obra:9} imp {imp:5} PDF {pdf:5} numero visible en encabezado/pie: {found!s:5} | {cabeza} || {pie}')
