"""Selecciona las páginas de U03 y reutiliza el renderizador de U01."""
import csv
import re
import runpy
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

WORK = Path(__file__).resolve().parent
TOOLS = runpy.run_path(str(WORK.parent / 'unidad01' / 'reproducir_cotejo.py'))
render = TOOLS['render']
g = render.__globals__
library = TOOLS['LIB'] / 'inteligencia_artificial'
g['WORK'] = WORK
g['CARBON_TEXT'] = set()
g['CARBON_IMAGES'] = {
    **{('Williams1991', n): f'Williams1991_ch8_10-{n:03d}.png' for n in (98,99,102,107)},
    **{('Brockwell1987', n): f'Brockwell1987_s2_7-{n:03d}.png' for n in (73,74,75,76)},
}
BOOKS = {
    'Durrett2019': ('01_probabilidad_estadistica', (213,214,215,218,219,220,221,222,223)),
    'Williams1991': ('01_probabilidad_estadistica', (98,99,102,107)),
    'Brockwell1987': ('02_series_temporales', (73,74,75,76)),
    'Brockwell2016': ('02_series_temporales', (54,)),
    'Grimmett2001': ('01_probabilidad_estadistica', (115,116)),
    'Shumway2011': ('02_series_temporales', (538,539)),
    'Boyd2004': ('04_optimizacion_deep_learning', (663,)),
}


def render_and_compare(job):
    book, page, source, _ = job
    row = render(job)
    match = row[-1]
    path = TOOLS['TEXTS'] / f'{book}_pasajes.txt'
    if path.is_file():
        text = path.read_text()
        if re.search(rf'^=== PDF PAGE {page} \| HEAD:', text, re.M):
            if TOOLS['page_text'](source, page).split() != TOOLS['carbon_page'](text, page).split():
                raise ValueError(f'Extracción de Carbon distinta: {book} / PDF {page}')
            match = 'texto de Carbon idéntico al ignorar espacios'
    return (*row[:-1], match)


def main():
    (WORK / 'evidencia').mkdir(exist_ok=True)
    jobs = []
    for book, (folder, pages) in BOOKS.items():
        pdf = library / folder / f'{book}.pdf'
        sha256 = TOOLS['file_sha'](pdf)
        jobs.extend((book, page, pdf, sha256) for page in pages)
    with ThreadPoolExecutor(max_workers=4) as pool:
        rows = list(pool.map(render_and_compare, jobs))
    with (WORK / 'manifest_cotejo.tsv').open('w', newline='', encoding='utf-8') as stream:
        writer = csv.writer(stream, delimiter='\t', lineterminator='\n')
        writer.writerow(('fuente','pagina_pdf','ruta_original','sha256_pdf','imagen',
                         'sha256_imagen','correspondencia_carbon'))
        writer.writerows(rows)
    for program in ('pdftotext','pdftoppm'):
        print(TOOLS['command']([program, '-v']).stderr.decode().splitlines()[0])
    print(f'{len(rows)} páginas; {sum(row[-1] != "—" for row in rows)} contrastes con Carbon')


if __name__ == '__main__':
    main()
