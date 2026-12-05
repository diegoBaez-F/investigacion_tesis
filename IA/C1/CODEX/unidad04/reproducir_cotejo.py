"""Reúne las páginas de la Unidad 04 y verifica reutilizaciones de Carbon."""
import csv
import re
import runpy
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

WORK = Path(__file__).resolve().parent
tools = runpy.run_path(str(WORK.parent / "unidad01" / "reproducir_cotejo.py"))
render = tools["render"]
render.__globals__.update(
    WORK=WORK,
    CARBON_TEXT=set(),
    CARBON_IMAGES={
        ("Hamilton1994", 60): "Hamilton1994_s3_1-060.png",
        ("Hamilton1994", 61): "Hamilton1994_s3_1-061.png",
        ("Hamilton1994", 293): "Hamilton1994_s10_5-293.png",
    },
)
BOOKS = {
    "Durrett2019": ("01_probabilidad_estadistica", (339, 340, 341, 342, 343, 344, 345, 347)),
    "Hamilton1994": ("02_series_temporales", (60, 61, 293)),
    "Shumway2011": ("02_series_temporales", (41, 42, 43)),
    "Wilks2006": ("08_evaluacion_y_calidad_aire", (382, 383)),
}


def render_and_compare(job):
    book, page, source, _ = job
    row = render(job)
    file = tools["TEXTS"] / f"{book}_pasajes.txt"
    if not file.is_file():
        return row
    extraction = file.read_text()
    if not re.search(rf"^=== PDF PAGE {page} \| HEAD:", extraction, re.M):
        return row
    if tools["page_text"](source, page).split() != tools["carbon_page"](extraction, page).split():
        raise ValueError(f"Extracción de Carbon distinta: {book} / PDF {page}")
    return (*row[:-1], "texto de Carbon idéntico al ignorar espacios")


def main():
    (WORK / "evidencia").mkdir(exist_ok=True)
    library = tools["LIB"] / "inteligencia_artificial"
    jobs = []
    for book, (folder, pages) in BOOKS.items():
        pdf = library / folder / f"{book}.pdf"
        sha256 = tools["file_sha"](pdf)
        jobs.extend((book, page, pdf, sha256) for page in pages)
    with ThreadPoolExecutor(max_workers=4) as pool:
        rows = list(pool.map(render_and_compare, jobs))
    columns = ("fuente", "pagina_pdf", "ruta_original", "sha256_pdf", "imagen",
               "sha256_imagen", "correspondencia_carbon")
    with (WORK / "manifest_cotejo.tsv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(columns)
        writer.writerows(rows)
    for program in ("pdftotext", "pdftoppm"):
        print(tools["command"]([program, "-v"]).stderr.decode().splitlines()[0])
    print(f"{len(rows)} páginas; {sum(row[-1] != '—' for row in rows)} contrastes con Carbon")


if __name__ == "__main__":
    main()
