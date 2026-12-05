"""Selecciona las páginas de U02 y reutiliza el renderizador de U01."""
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
    ('Hamilton1994', 60): 'Hamilton1994_s3_1-060.png',
    ('Hamilton1994', 61): 'Hamilton1994_s3_1-061.png',
    ('Hamilton1994', 293): 'Hamilton1994_s10_5-293.png',
}
BOOKS = {
    'Shumway2011': ('02_series_temporales', (*range(30,44),46,47,48,531,535,536)),
    'Brockwell2016': ('02_series_temporales', (29,55,56,242,243,244)),
    'Wilks2006': ('08_evaluacion_y_calidad_aire', (356,357)),
    'Hsieh2023': ('08_evaluacion_y_calidad_aire', (423,424)),
    'VonStorch1999': ('08_evaluacion_y_calidad_aire', (357,358)),
    'Hamilton1994': ('02_series_temporales', (60,61,293)),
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
