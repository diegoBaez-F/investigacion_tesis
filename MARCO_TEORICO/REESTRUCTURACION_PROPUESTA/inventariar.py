#!/usr/bin/env python3
"""Lea una copia restaurada y compilada. Genere inventarios junto a este script."""
import argparse
from collections import Counter, defaultdict
import csv
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("restauracion", type=Path)
args = parser.parse_args()
source = args.restauracion.resolve()
chapter = source / "capitulos"

def read_rows(name):
    with (ROOT / name).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))

def write_rows(name, header, rows):
    with (ROOT / name).open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(header)
        writer.writerows(rows)

def line_of(content, offset):
    return content.count("\n", 0, offset) + 1

def range_text(values):
    values = sorted(set(values))
    if not values:
        return "—"
    return str(values[0]) if len(values) == 1 else f"{values[0]}–{values[-1]}"

blocks = read_rows("destinos_base.tsv")
by_file_line = {}
for row in blocks:
    for number in range(int(row["desde"]), int(row["hasta"]) + 1):
        position = (row["archivo"], number)
        assert position not in by_file_line, position
        by_file_line[position] = row["bloque"]

files = {path.name: path.read_text(encoding="utf-8") for path in chapter.glob("02*.tex")}
positions = {
    (name, line)
    for name, content in files.items()
    for line in range(1, len(content.splitlines()) + 1)
}
assert positions == set(by_file_line), positions.symmetric_difference(by_file_line)

aux = (chapter / "02_marco_teorico.aux").read_text(encoding="utf-8")
aux_labels = {
    key: (number, int(page))
    for key, number, page in re.findall(r"\\newlabel\{([^}]+)\}\{\{([^{}]+)\}\{(\d+)\}", aux)
}
definition = re.compile(r"\\label\{([^}]+)\}")
xref = re.compile(r"\\(?:eqref|ref|autoref|pageref|cref|Cref|nameref)\*?\{([^{}]+)\}")
number_ref = re.compile(r"(?<![\d.])\(2\.(\d{1,3})\)(?![0-9])")
asset = re.compile(r"\\(includegraphics|input|include)\*?(?:\s*\[[^\]]*\])?\s*\{([^{}]+)\}")
cite = re.compile(
    r"\\((?:paren|text)?cites?|autocite|footcite|citeauthor|citeyear)\*?"
    r"((?:\s*(?:\[[^\]]*\]\s*){0,2}\{[^{}]+\})+)"
)
argument = re.compile(r"(?:\s*(\[[^\]]*\])){0,2}\s*\{([^{}]+)\}")
bib = source / "bibliografia" / "referencias.bib"
bibtext = bib.read_text(encoding="utf-8")
entries = {
    match[1]: line_of(bibtext, match.start())
    for match in re.finditer(r"^\s*@[A-Za-z]+\s*\{\s*([^,\s]+),", bibtext, re.MULTILINE)
}
element_rows, citation_rows, asset_rows, xref_rows = [], [], [], []
pages = defaultdict(list)
counts = defaultdict(Counter)
bib_used = defaultdict(set)
labels_seen = set()

for name, content in sorted(files.items()):
    for match in definition.finditer(content):
        key = match[1]
        number, page = aux_labels[key]
        line = line_of(content, match.start())
        block = by_file_line[name, line]
        kind = key.split(":", 1)[0]
        element_rows.append((block, f"capitulos/{name}", line, kind, key, number, page, page + 1))
        pages[block].append(page)
        counts[block][kind] += 1
        labels_seen.add(key)

    for match in cite.finditer(content):
        for citation in argument.finditer(match[2]):
            line = line_of(content, match.start(2) + citation.start())
            block = by_file_line[name, line]
            qualifiers = " ".join(re.findall(r"\[[^\]]+\]", citation[0])).replace("\n", " ")
            for key in map(str.strip, citation[2].split(",")):
                citation_rows.append((block, f"capitulos/{name}", line, match[1], key, qualifiers, entries[key]))
                bib_used[block].add(key)

    for match in asset.finditer(content):
        line = line_of(content, match.start())
        block = by_file_line[name, line]
        target = source / match[2]
        if not target.exists() and match[1] in {"input", "include"}:
            target = target.with_suffix(".tex")
        assert target.is_file(), (name, line, target)
        asset_rows.append((block, f"capitulos/{name}", line, match[1], target.relative_to(source)))

assert labels_seen == set(aux_labels), set(aux_labels).symmetric_difference(labels_seen)
main_aux = (source / "main.aux").read_text(encoding="utf-8")
chapter_cites = main_aux.split(r"\@input{capitulos/02_marco_teorico.aux}", 1)[1]
chapter_cites = chapter_cites.split(r"\@input{", 1)[0]
cited_in_compile = set(re.findall(r"\\abx@aux@cite\{\d+\}\{([^}]+)\}", chapter_cites))
cited_in_source = {row[4] for row in citation_rows}
assert cited_in_compile == cited_in_source, cited_in_compile.symmetric_difference(cited_in_source)
eq_labels = {number: key for key, (number, _) in aux_labels.items() if key.startswith("eq:")}

for path in sorted(source.rglob("*.tex")):
    content = path.read_text(encoding="utf-8")
    for match in xref.finditer(content):
        for key in map(str.strip, match[1].split(",")):
            if key in aux_labels:
                line = line_of(content, match.start())
                xref_rows.append((
                    path.relative_to(source), line, by_file_line.get((path.name, line), "externa"),
                    "etiqueta", key, *aux_labels[key],
                ))
    for match in number_ref.finditer(content):
        key = eq_labels.get(f"2.{match[1]}")
        if key:
            line = line_of(content, match.start())
            xref_rows.append((
                path.relative_to(source), line, by_file_line.get((path.name, line), "externa"),
                "número literal, verificar contexto", key, *aux_labels[key],
            ))

write_rows("inventario_elementos.tsv",
    ("bloque", "archivo", "línea", "tipo", "etiqueta", "número_impreso", "página_impresa", "página_pdf"),
    element_rows)
write_rows("inventario_citas.tsv",
    ("bloque", "archivo", "línea", "comando", "clave_bib", "localizador_original", "línea_referencias_bib"),
    citation_rows)
write_rows("inventario_dependencias.tsv", ("bloque", "archivo", "línea", "comando", "recurso"), asset_rows)
write_rows("inventario_referencias_cruzadas.tsv",
    ("archivo", "línea", "origen", "modalidad", "etiqueta_destino", "número_impreso", "página_impresa"),
    sorted(xref_rows, key=lambda row: (row[0], row[1], row[4])))
write_rows("inventario_bloques.tsv",
    (*blocks[0].keys(), "líneas", "anclas_página_impresa", "ecuaciones", "figuras", "tablas", "claves_citadas"),
    (
        (*row.values(), int(row["hasta"]) - int(row["desde"]) + 1, range_text(pages[row["bloque"]]),
         *(counts[row["bloque"]][kind] for kind in ("eq", "fig", "tab")), len(bib_used[row["bloque"]]))
        for row in blocks
    ))
total = Counter(row[3] for row in element_rows)
assert (total["eq"], total["fig"], total["tab"]) == (214, 27, 3), total
print(
    f"{len(blocks)} bloques, {len(positions)} líneas, {len(element_rows)} anclas, "
    f"{len(citation_rows)} citas de {len(cited_in_source)} claves, "
    f"{len(asset_rows)} dependencias directas, {len(xref_rows)} referencias cruzadas."
)
