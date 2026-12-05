#!/usr/bin/env python3
"""Comprobar la continuidad de una compilación temporal de C4."""
import argparse
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory


def run(*args):
    return subprocess.check_output(args)


def pages(pdf):
    return run("pdftotext", "-layout", str(pdf), "-").decode().split("\f")[:-1]


def labels(aux):
    pattern = r"^\\newlabel\{([^}]+)\}\{\{([^}]+)\}\{([^}]+)\}"
    matches = re.findall(pattern, aux.read_text(), re.M)
    return {key: (number, page) for key, number, page in matches}


def verify(base_pdf, base_aux, work):
    draft_pdf = work / "main.pdf"
    original, proposed = pages(base_pdf), pages(draft_pdf)
    assert len(original) == 135 and len(proposed) == 141
    assert [i for i, (a, b) in enumerate(zip(original[:128], proposed[:128]), 1) if a != b] == [2]
    print("135 → 141 páginas. En PDF 1–128 sólo cambia el índice (PDF 2).")

    with TemporaryDirectory(prefix="c4-comparar-") as root:
        old_prefix = Path(root) / "base"
        new_prefix = Path(root) / "c4"
        for pdf, prefix in ((base_pdf, old_prefix), (draft_pdf, new_prefix)):
            run("pdftoppm", "-r", "96", "-f", "3", "-l", "128", str(pdf), str(prefix))
        for page in range(3, 129):
            assert old_prefix.with_name(f"base-{page:03}.ppm").read_bytes() == (
                new_prefix.with_name(f"c4-{page:03}.ppm").read_bytes()
            ), f"Discrepancia visual en PDF {page}"
    print("Identidad de raster PDF 3–128 a 96 ppp.")

    old = labels(base_aux)
    new = labels(work / "capitulos" / "02_marco_teorico.aux")
    assert all(new[key] == value for key, value in old.items())
    assert set(new) - set(old) == {
        "sec:aprendizaje_series_temporales", "subsec:aprendizaje_supervisado_ensambles",
        "eq:c4_representacion_medible", "eq:c4_arbol_riesgo_hoja", "eq:c4_ganancia_cuadratica",
        "eq:c4_varianza_arboles", "eq:c4_varianza_condicional_bosque", "eq:c4_boosting_funcional",
        "eq:c4_xgboost_segundo_orden", "fig:c4_arbol_potenciacion",
    }
    assert sorted(int(number.removeprefix("2.")) for key, (number, _) in new.items()
                  if key.startswith("eq:")) == list(range(1, 188))
    assert sorted(int(number.removeprefix("2.")) for key, (number, _) in new.items()
                  if key.startswith("fig:")) == list(range(1, 25))
    print(f"{len(old)} etiquetas previas conservan número y página.")
    for key, (number, page) in new.items():
        if key not in old:
            print(f"{key}: {number}, impresa {page}, PDF {int(page) + 1}.")

    old_refs = re.findall(r"^\s*\[(\d+)\]", "".join(original[132:]), re.M)
    new_refs = re.findall(r"^\s*\[(\d+)\]", "".join(proposed[138:]), re.M)
    assert old_refs == [str(i) for i in range(1, 32)]
    assert new_refs == [str(i) for i in range(1, 35)]
    for index, author in [(31, "Hastie"), (32, "Breiman"), (33, "Friedman"), (34, "Chen")]:
        assert re.search(rf"^\s*\[{index}\][^\n]+{author}", "".join(proposed[138:]), re.M)
    final_log = (work / "main.log").read_text(errors="replace")
    biber_log = (work / "main.blg").read_text(errors="replace")
    assert not re.search(r"undefined|(?:Overfull|Underfull) \\[hv]box|(?:LaTeX|Package \S+) Warning|^!", final_log, re.M)
    assert not re.search(r" - (?:WARN|ERROR)\b", biber_log)
    print("Referencias [1]–[34] consecutivas. Sin avisos de LaTeX o del log de Biber.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("base_pdf", "base_aux", "workspace"):
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    verify(args.base_pdf.resolve(), args.base_aux.resolve(), args.workspace.resolve())
