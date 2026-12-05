"""Renderiza solo las páginas seleccionadas y contrasta artefactos de Carbon."""
import csv
import hashlib
import re
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

WORK = Path(__file__).resolve().parent
LIB = Path('/home/dbaez/biblioteca_tesis')
REPO = Path('/home/dbaez/tesis_maestria')
CARBON = WORK.parent.parent / 'CARBON' / 'extracciones'
VISUALS = CARBON / 'renders_visuales' / 'interior'
TEXTS = CARBON / 'pasajes_buscables'
SOURCES = {
    'Tesis': (REPO / 'main.pdf', (12, 13, 34, 36, 37, 40, 41, 42, 43, 90)),
    'Vallero2008': (LIB / 'ciencias_atmosfericas/Vallero_Fundamentals_of_Air_Pollution.pdf',
                    (293, 294, 488, 489, 513, 514)),
    'Shumway2011': (LIB / 'inteligencia_artificial/02_series_temporales/Shumway2011.pdf',
                    (16, 17, 24, 25)),
    'Brockwell2016': (LIB / 'inteligencia_artificial/02_series_temporales/Brockwell2016.pdf',
                       (21, 22)),
    'Williams1991': (LIB / 'inteligencia_artificial/01_probabilidad_estadistica/Williams1991.pdf',
                     (107,)),
    'Grimmett2001': (LIB / 'inteligencia_artificial/01_probabilidad_estadistica/Grimmett2001.pdf',
                     (371,)),
    'Durrett2019': (LIB / 'inteligencia_artificial/01_probabilidad_estadistica/Durrett2019.pdf',
                    (472,)),
}
CARBON_IMAGES = {
    ('Williams1991', 107): 'Williams1991_ch8_10-107.png',
    ('Grimmett2001', 371): 'Grimmett2001_s8_1_2-371.png',
}
CARBON_TEXT = {'Shumway2011', 'Brockwell2016', 'Durrett2019'}


def command(args):
    return subprocess.run(args, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)


def file_sha(path):
    hasher = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            hasher.update(block)
    return hasher.hexdigest()


def page_text(source, page):
    return command(['pdftotext', '-f', str(page), '-l', str(page), str(source), '-']).stdout.decode()


def carbon_page(text, page):
    tag = re.search(
        rf'^=== PDF PAGE {page} \| HEAD:.*?===\n(.*?)(?=^=== PDF PAGE |\Z)', text, re.M | re.S
    )
    if tag is None:
        raise ValueError(f'Falta la página PDF {page} en la extracción de Carbon')
    return tag[1]


def render(item):
    label, page, source, fingerprint = item
    output = WORK / 'evidencia' / f'{label}_PDF{page:03d}.png'
    args = ['pdftoppm', '-png', '-f', str(page), '-l', str(page), '-singlefile']
    match = '—'
    origin = CARBON_IMAGES.get((label, page))
    if origin:
        image = command(args + ['-r', '150', str(source)]).stdout
        prior = (VISUALS / origin).read_bytes()
        if image != prior:
            raise ValueError(f'Renderizado de Carbon distinto del original: {label}, PDF {page}')
        output.write_bytes(prior)
        match = f'PNG idéntico a Carbon: {origin}'
    else:
        output.write_bytes(command(args + ['-scale-to', '1350', str(source)]).stdout)
    if label in CARBON_TEXT:
        current = page_text(source, page)
        prior = carbon_page((TEXTS / f'{label}_pasajes.txt').read_text(), page)
        if current.split() != prior.split():
            raise ValueError(f'Extracción de Carbon distinta del original: {label}, PDF {page}')
        match = 'texto de Carbon idéntico al ignorar espacios'
    return label, page, str(source), fingerprint, output.name, file_sha(output), match


def main():
    (WORK / 'evidencia').mkdir(exist_ok=True)
    jobs = [
        (label, page, source, fingerprint)
        for label, (source, pages) in SOURCES.items()
        for fingerprint in [file_sha(source)]
        for page in pages
    ]
    with ThreadPoolExecutor(max_workers=4) as pool:
        rows = list(pool.map(render, jobs))
    with (WORK / 'manifest_cotejo.tsv').open('w', encoding='utf-8', newline='') as stream:
        writer = csv.writer(stream, delimiter='\t', lineterminator='\n')
        writer.writerow(('fuente', 'pagina_pdf', 'ruta_original', 'sha256_pdf', 'imagen',
                         'sha256_imagen', 'correspondencia_carbon'))
        writer.writerows(rows)
    for tool in ('pdftoppm', 'pdftotext'):
        result = command([tool, '-v'])
        print(result.stderr.decode().splitlines()[0])
    print(f'{len(rows)} páginas, {sum(row[-1] != "—" for row in rows)} contrastes con Carbon')


if __name__ == '__main__':
    main()
