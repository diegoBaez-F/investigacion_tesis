#!/usr/bin/env python3
"""Cotejar una compilación temporal de C4 con el manuscrito aprobado."""
import argparse
import csv
import hashlib
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory


EXPECTED_NEW_EQUATIONS = {
    "eq:c4_representacion_medible", "eq:c4_arbol_riesgo_hoja",
    "eq:c4_ganancia_cuadratica", "eq:c4_varianza_arboles",
    "eq:c4_varianza_condicional_bosque", "eq:c4_riesgo_bosque_finito",
    "eq:c4_boosting_funcional", "eq:c4_xgboost_segundo_orden",
}


def run(*args):
    return subprocess.check_output(args)


def read_labels(path):
    pattern = r"^\\newlabel\{([^}]+)\}\{\{([^}]+)\}\{([^}]+)\}"
    return {key: (number, page) for key, number, page in re.findall(pattern, path.read_text(), re.M)}


def read_pages(pdf):
    return run("pdftotext", "-layout", str(pdf), "-").decode().split("\f")[:-1]


def verify_sources(approved, trial, dossier, original):
    chapter = Path("capitulos/02_marco_teorico.tex")
    bibliography = Path("bibliografia/referencias.bib")
    figure = Path("figuras/fig_c4_arbol_potenciacion.pdf")
    tracked = run("git", "-C", approved, "ls-files", "-z").decode().split("\0")[:-1]
    for name in tracked:
        if name.startswith("figuras/") or name.endswith((".tex", ".bib")):
            if Path(name) not in {chapter, bibliography}:
                assert (trial / name).read_bytes() == (approved / name).read_bytes(), name
    assert (trial / chapter).read_bytes() == (
        (approved / chapter).read_bytes() + b"\\input{capitulos/02_aprendizaje_supervisado_ensambles}\n"
    )
    assert (trial / bibliography).read_bytes() == (
        (approved / bibliography).read_bytes() + (dossier / "REFERENCIAS_C4_FINAL.bib").read_bytes()
    )
    assert (trial / "capitulos/02_aprendizaje_supervisado_ensambles.tex").read_bytes() == (
        dossier / "COMPOSICION_C4_FINAL.tex"
    ).read_bytes()
    assert (trial / figure).read_bytes() == (original / figure).read_bytes()
    print("Fuentes y figuras aprobadas idénticas. La copia añade la entrada modular y tres referencias.")
    print("Figura 2.24:", hashlib.sha256((trial / figure).read_bytes()).hexdigest())


def verify_pdf(approved, trial):
    ref_pdf, proof = approved / "main.pdf", trial / "main.pdf"
    ref, sample = read_pages(ref_pdf), read_pages(proof)
    assert len(ref) == 135 and len(sample) == 142
    assert [i for i, (a, b) in enumerate(zip(ref[:128], sample[:128]), 1) if a != b] == [2]
    with TemporaryDirectory(prefix="c4-raster-") as directory:
        root = Path(directory)
        for pdf, prefix in ((ref_pdf, root / "aprobado"), (proof, root / "prueba")):
            run("pdftoppm", "-r", "96", "-f", "3", "-l", "128", str(pdf), str(prefix))
        for page in range(3, 129):
            assert (root / f"aprobado-{page:03}.ppm").read_bytes() == (
                root / f"prueba-{page:03}.ppm"
            ).read_bytes(), page
    print("135 → 142 páginas. Texto hasta PDF 128 idéntico salvo el índice (PDF 2).")
    print("Identidad de raster en PDF 3–128 a 96 ppp.")
    assert re.findall(r"^\s*\[(\d+)\]", "".join(sample[139:]), re.M) == [str(i) for i in range(1, 35)]
    for index, author in [(27, "Lim"), (31, "Hastie"), (32, "Breiman"), (33, "Friedman"), (34, "Chen")]:
        assert re.search(rf"^\s*\[{index}\][^\n]+{author}", "".join(sample[139:]), re.M)
    entry = r"\\entry\{([^}]+)\}[\s\S]*?\\endentry"
    old_entries = re.findall(entry, (approved / "main.bbl").read_text())
    new_entries = re.findall(entry, (trial / "main.bbl").read_text())
    assert len(old_entries) == 31
    assert new_entries == old_entries + ["breiman2001rf", "friedman2001gbm", "chen2016xgboost"]
    print("Citas consecutivas [1]–[34]. Se conserva el orden de las primeras 31.")


def verify_labels(approved, trial):
    aux = "capitulos/02_marco_teorico.aux"
    old, new = read_labels(approved / aux), read_labels(trial / aux)
    added = set(new) - set(old)
    assert len(old) == 213 and all(new.get(k) == v for k, v in old.items())
    assert added == EXPECTED_NEW_EQUATIONS | {
        "sec:aprendizaje_series_temporales", "subsec:aprendizaje_supervisado_ensambles",
        "fig:c4_arbol_potenciacion",
    }
    for prefix, last in (("eq:", 188), ("fig:", 24)):
        assert sorted(int(num.removeprefix("2.")) for k, (num, _) in new.items()
                      if k.startswith(prefix)) == list(range(1, last + 1))
    print("213 etiquetas previas conservan numeración y página.")
    for key, (number, page) in new.items():
        if key in added:
            print(f"{key}: {number}, impresa {page}, PDF {int(page) + 1}.")


def verify_logs(trial, base_log, build_log):
    log = (trial / "main.log").read_text(errors="replace")
    biber = (trial / "main.blg").read_text(errors="replace")
    assert not re.search(r"undefined|(?:Overfull|Underfull) \\[hv]box|(?:LaTeX|Package \S+) Warning|^!", log, re.M)
    assert not re.search(r" - (?:WARN|ERROR)\b", biber)
    technical = r"^.*(?:Use of uninitialized|xdvipdfmx:warning:).*$"
    base_messages = re.findall(technical, base_log.read_text(errors="replace"), re.M)
    trial_messages = re.findall(technical, build_log.read_text(errors="replace"), re.M)
    assert base_messages == trial_messages and len(trial_messages) == 3
    for warning in trial_messages:
        print("Preexistente:", warning.strip())
    print("Últimos logs de XeLaTeX y Biber sin avisos ni desbordamientos.")


def verify_register(dossier, original):
    def keys(path):
        with path.open() as source:
            return [row["ID"] for row in csv.DictReader(source, delimiter="\t")]

    name = "REGISTRO_AFIRMACIONES_C4.tsv"
    current = keys(dossier / name)
    assert len(current) == 15 and current == keys(original / name)
    tex = (dossier / "COMPOSICION_C4_FINAL.tex").read_text()
    assert set(re.findall(r"C4-U[1-4]-\d\d", tex)) == set(current)
    with (dossier / "RESOLUCION_HALLAZGOS_C4.tsv").open() as source:
        findings = [row["Hallazgo"] for row in csv.DictReader(source, delimiter="\t")]
    assert findings == [f"H-{i:02}" for i in range(1, 7)]
    assert all(heading in tex for heading in findings)
    print("Las 15 afirmaciones y los seis hallazgos tienen rastro en la composición.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("approved", "trial", "dossier", "original", "base_log", "build_log"):
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    verify_sources(args.approved, args.trial, args.dossier, args.original)
    verify_register(args.dossier, args.original)
    verify_labels(args.approved, args.trial)
    verify_logs(args.trial, args.base_log, args.build_log)
    verify_pdf(args.approved, args.trial)
