"""Consolida huellas existentes y comprueba la deducción adicional de U04."""
import csv
import hashlib
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from pathlib import Path
from sys import argv

WORK = Path(__file__).resolve().parent
CODEX = WORK.parent
CARBON = CODEX.parent / "CARBON"
COLUMNS = ("tipo", "unidad", "fuente", "pagina_pdf", "ruta_original", "sha256_original",
           "ruta_evidencia", "sha256_evidencia", "correspondencia_carbon")


def file_sha(path):
    digest = hashlib.sha256()
    with path.open("rb") as source:
        for block in iter(lambda: source.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def inventory():
    result, source_hashes = [], {}
    for number in range(1, 5):
        root = CODEX / f"unidad{number:02}"
        manifest = root / "manifest_cotejo.tsv"
        with manifest.open() as stream:
            rows = list(csv.DictReader(stream, delimiter="\t"))
        for row in rows:
            pdf = Path(row["ruta_original"])
            image = root / "evidencia" / row["imagen"]
            if pdf not in source_hashes:
                source_hashes[pdf] = file_sha(pdf)
            assert source_hashes[pdf] == row["sha256_pdf"], pdf
            assert file_sha(image) == row["sha256_imagen"], image
            match = row["correspondencia_carbon"]
            if match.startswith("PNG idéntico a Carbon: "):
                filename = match.split(": ", 1)[1]
                carbon_image = CARBON / "extracciones/renders_visuales/interior" / filename
                assert file_sha(carbon_image) == row["sha256_imagen"], carbon_image
            result.append(("inspeccion", root.name, row["fuente"], row["pagina_pdf"],
                           str(pdf), row["sha256_pdf"], str(image), row["sha256_imagen"], match))
        for path in sorted(root.iterdir()):
            if path.is_file():
                result.append(("artefacto", root.name, path.name, "", str(path),
                               file_sha(path), "", "", ""))
    inputs = sorted([*CODEX.glob("*.md"), *(CODEX / "cotejo").glob("*"),
                     CARBON / "PROPUESTA_INVESTIGACION_C1.md",
                     CARBON / "comprobaciones/comprobacion_identidades_c1.txt",
                     CARBON / "scripts/03_comprobaciones_cuantitativas_c1.py",
                     *CARBON.glob("extracciones/pasajes_buscables/*_pasajes.txt"),
                     Path("/tmp/PROPUESTA_CARBON_FUNDAMENTOS_IA.md"),
                     Path("/tmp/AUDITORIA_CODEX_FUNDAMENTOS_IA.md")])
    for path in inputs:
        if path.is_file():
            result.append(("insumo", "", path.name, "", str(path), file_sha(path), "", "", ""))
    inventory_path = WORK / "INVENTARIO_DOCUMENTAL_C1.tsv"
    if "--crear-inventario" in argv:
        with inventory_path.open("x", encoding="utf-8", newline="") as stream:
            writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
            writer.writerow(COLUMNS)
            writer.writerows(result)
    else:
        with inventory_path.open() as stream:
            header, *saved = csv.reader(stream, delimiter="\t")
        assert tuple(header) == COLUMNS
        assert [tuple(row) for row in saved] == result, "Cambio detectado en los insumos"
    return result


def summarize(rows):
    by_source = defaultdict(list)
    inspections = [row for row in rows if row[0] == "inspeccion"]
    for row in inspections:
        by_source[row[2]].append(row)
    print("fuente\tinspecciones\tpaginas_unicas\tcorrespondencias\tpaginas_unicas_con_correspondencia")
    for book, group in sorted(by_source.items()):
        unique = {(row[5], row[3]) for row in group}
        matched = [row for row in group if row[-1] != "—"]
        print(book, len(group), len(unique), len(matched),
              len({(row[5], row[3]) for row in matched}), sep="\t")
    counts = Counter(row[-1].split(": ", 1)[0] for row in inspections)
    print("Total y métodos de comparación:", len(inspections), dict(counts))
    for group in (inspections, [row for row in inspections if row[2] != "Tesis"]):
        matched = [row for row in group if row[-1] != "—"]
        print("Inspecciones / ejemplares / páginas / páginas con Carbon:",
              len(group), len({row[5] for row in group}),
              len({(row[5], row[3]) for row in group}),
              len({(row[5], row[3]) for row in matched}))
    print("Filas totales por tipo:", dict(Counter(row[0] for row in rows)))


def estimate(values, lag, divisor, centered):
    count = len(values)
    center = Fraction(sum(values), count) if centered else 0
    pair_sum = sum((values[t+lag] - center) * (values[t] - center)
                   for t in range(count-lag))
    return Fraction(pair_sum) / divisor


def check_quotient():
    n = 6
    paths = list(product((-1, 1), repeat=n+1))
    for h in range(n):
        target = 2 if h == 0 else int(h == 1)
        exact_population = Fraction(5 * target, 2)
        total = 0
        for eps in paths:
            baseline = tuple(eps[t] + eps[t+1] for t in range(n))
            case = {a: tuple(a * item for item in baseline) for a in (1, 2)}
            total += sum(estimate(values, h, n-h, False) for values in case.values())
            for center in (False, True):
                g0 = {a: estimate(values, 0, n, center) for a, values in case.items()}
                assert g0[2] == 4 * g0[1]
                for den in (n, n-h):
                    gh = {a: estimate(values, h, den, center) for a, values in case.items()}
                    assert gh[2] == 4 * gh[1]
                    if g0[1]:
                        r = gh[1] / g0[1]
                        assert gh[2] / g0[2] == r
                        assert abs(r) <= Fraction(n, den)
        assert total / (2*len(paths)) == exact_population
    print("U04 adicional | 128 secuencias de signos; N=6, h=0,…,5.")
    print(" γ(0)=5, γ(1)=5/2 y γ(h)=0 para h=2,…,5, por enumeración exacta.")
    print(" Factor A² idéntico en todas las estimaciones de covarianza.")
    print(" Cociente independiente de A para cada muestra válida, con ambos centrados y divisores.")
    print(" Cotas 1 y N/(N−h) verificadas. La demostración asintótica está en el informe.")


if __name__ == "__main__":
    summarize(inventory())
    check_quotient()
