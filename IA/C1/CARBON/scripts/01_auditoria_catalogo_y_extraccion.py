#!/usr/bin/env python3
"""
Auditoría de solo lectura del catálogo de 67 documentos de IA y extracción
de sumarios y pasajes candidatos para la planificación del Bloque C1.

Directorio de salida exclusivo: /home/dbaez/investigacion_tesis/IA/C1/CARBON/
Recursos de entrada (solo lectura): /home/dbaez/biblioteca_tesis/inteligencia_artificial/
"""

import csv
import os
import subprocess
from pathlib import Path

LIB_DIR = Path("/home/dbaez/biblioteca_tesis/inteligencia_artificial")
OUT_DIR = Path("/home/dbaez/investigacion_tesis/IA/C1/CARBON")
TOC_DIR = OUT_DIR / "extracciones" / "tocs_buscables"
PAS_DIR = OUT_DIR / "extracciones" / "pasajes_buscables"
COMP_DIR = OUT_DIR / "comprobaciones"

for d in (TOC_DIR, PAS_DIR, COMP_DIR):
    d.mkdir(parents=True, exist_ok=True)


def pdf_pages(pdf_path: Path) -> int:
    res = subprocess.run(
        ["pdfinfo", str(pdf_path)],
        capture_output=True,
        text=True,
        check=False,
    )
    for line in res.stdout.splitlines():
        if line.startswith("Pages:"):
            return int(line.split(":", 1)[1].strip())
    return -1


def extract_range(pdf_path: Path, first_page: int, last_page: int) -> str:
    chunks = []
    for pg in range(first_page, last_page + 1):
        res = subprocess.run(
            ["pdftotext", "-f", str(pg), "-l", str(pg), str(pdf_path), "-"],
            capture_output=True,
            text=True,
            errors="replace",
            check=False,
        )
        head = " | ".join(x.strip() for x in res.stdout.splitlines()[:6] if x.strip())[:110]
        chunks.append(f"=== PDF PAGE {pg} | HEAD: {head} ===\n{res.stdout}\n")
    return "\n".join(chunks)


# 1. Clasificación sistemática de los 67 documentos respecto de C1
ROLE_MAP = {
    "Durrett2019.pdf": ("C1_RECTORA_R1_R3", "Probabilidad en medida, E[Y|G], regularidad condicional, Birkhoff y Kolmogorov"),
    "Williams1991.pdf": ("C1_COMPLEMENTARIA_R1", "Construcción geométrica L2 de E[Y|G], propiedades y filtraciones discretas"),
    "Grimmett2001.pdf": ("C1_RESPALDO_R1_R3", "Proyección en L2, procesos estacionarios y teorema ergódico débil/fuerte"),
    "Wasserman2004.pdf": ("DESCARTADA_C1", "Condicionamiento elemental por densidades sin sigma-álgebras ni ergodicidad"),
    "Cover2006.pdf": ("FRONTERA_OPCIONAL", "Teoría de la información y tasa de entropía; no requerida como base primaria de C1"),
    "Brockwell1987.pdf": ("C1_RECTORA_R2_COMP_R1", "Procesos estacionarios, caracterización ACVF, E[Y|G] vs predicción lineal en L2 y series multivariadas"),
    "Hamilton1994.pdf": ("C1_RECTORA_R3_COMP_R2", "Ergodicidad de media vs segundos momentos, VAR estacionarios y cadenas de Markov con cambios de régimen"),
    "Fan2005.pdf": ("C1_COMPLEMENTARIA_R3", "Series no lineales ergódicas y coeficientes de mezcla alpha/beta/rho/phi/psi"),
    "Shumway2011.pdf": ("C1_CONTRASTE_R2", "Exposición aplicada limpia de CCF, series vectoriales y apéndices asintóticos (3.ª ed.)"),
    "Brockwell2016.pdf": ("DESCARTADA_POR_REDUNDANCIA", "Versión introductoria superada en rigor para C1 por Brockwell1987"),
    "Wilks2006.pdf": ("C1_RECTORA_R4", "Distribuciones positivas asimétricas, cadenas de Markov, varianza finita de media temporal y ciclos armónicos"),
    "VonStorch1999.pdf": ("C1_COMPLEMENTARIA_R4", "Inhomogeneidades observacionales, asimetría física de CCF, cicloestacionariedad y tiempo de decorrelación"),
    "Hsieh2023.pdf": ("C1_COMPLEMENTARIA_R4", "Filtrado de señales periódicas y efectos del promediado temporal por ventanas móviles"),
    "Hsieh2009.pdf": ("ILEGIBLE_DANADO", "Archivo con errores de flujos comprimidos; suplido por Hsieh2023"),
    "Sherman2011.pdf": ("FRONTERA_C6", "Covarianza espaciotemporal continua; delimita frontera entre vector nodal (C1) y campo espacial (C6)"),
    "Kuznetsov2016.pdf": ("FRONTERA_C3_C7", "Aprendizaje bajo procesos no estacionarios y no mezclantes; delimita frontera con C3 y C7"),
    "Gneiting2011.pdf": ("FRONTERA_C2_C3", "Funcionales puntuales óptimos según regla de pérdida (media condicional en L2 vs cuantiles/mediana en C2/C3)"),
    "Bergmeir2018.pdf": ("FRONTERA_C3", "Validación cruzada en series autorregresivas; pertenece a C3"),
    "Tashman2000.pdf": ("FRONTERA_C3", "Esquemas de evaluación fuera de muestra rolling/expanding; pertenece a C3"),
    "Kim2022.pdf": ("FRONTERA_C2_C5", "Normalización reversible frente a desplazamiento de distribución; pertenece a C2/C5"),
}

tsv_in = LIB_DIR / "REGISTRO_NORMALIZACION_BIBLIOTECA_IA.tsv"
inv_out = COMP_DIR / "inventario_67_clasificacion_c1.tsv"

with tsv_in.open(encoding="utf-8") as fin, inv_out.open("w", encoding="utf-8", newline="") as fout:
    reader = csv.DictReader(fin, delimiter="\t")
    writer = csv.writer(fout, delimiter="\t")
    writer.writerow(["dir_relativo", "archivo_normalizado", "paginas_pdf", "rol_respecto_c1", "justificacion"])
    for row in reader:
        rel_dir = row["Directorio relativo"]
        norm_name = row["Nombre normalizado"]
        pdf_file = LIB_DIR / rel_dir / norm_name
        if not pdf_file.exists():
            pdf_file = LIB_DIR / rel_dir / row["Nombre anterior"]
        n_pages = pdf_pages(pdf_file) if pdf_file.exists() else -1
        role, reason = ROLE_MAP.get(
            norm_name,
            ("FUERA_DE_ALCANCE_C1", f"Asignado a bloques posteriores (C2–C7) dentro de {rel_dir}"),
        )
        writer.writerow([rel_dir, norm_name, n_pages, role, reason])

# 2. Extracción de sumarios de obras buscables candidatas y de frontera
SEARCHABLE_TOCS = {
    "Durrett2019": ("01_probabilidad_estadistica/Durrett2019.pdf", 1, 10),
    "Wasserman2004": ("01_probabilidad_estadistica/Wasserman2004.pdf", 1, 21),
    "Cover2006": ("01_probabilidad_estadistica/Cover2006.pdf", 5, 16),
    "Brockwell2016": ("02_series_temporales/Brockwell2016.pdf", 4, 17),
    "Shumway2011": ("02_series_temporales/Shumway2011.pdf", 4, 15),
    "Wilks2006": ("08_evaluacion_y_calidad_aire/Wilks2006.pdf", 4, 21),
    "VonStorch1999": ("08_evaluacion_y_calidad_aire/VonStorch1999.pdf", 4, 15),
    "Hsieh2023": ("08_evaluacion_y_calidad_aire/Hsieh2023.pdf", 4, 23),
    "Sherman2011": ("08_evaluacion_y_calidad_aire/Sherman2011.pdf", 6, 19),
    "Kuznetsov2016": ("08_evaluacion_y_calidad_aire/Kuznetsov2016.pdf", 1, 6),
    "Gneiting2011": ("08_evaluacion_y_calidad_aire/Gneiting2011.pdf", 1, 6),
}

for tag, (rel_path, p0, p1) in SEARCHABLE_TOCS.items():
    p = LIB_DIR / rel_path
    (TOC_DIR / f"{tag}_toc.txt").write_text(extract_range(p, p0, p1), encoding="utf-8")

# 3. Extracción de pasajes interiores verificados en obras buscables
SEARCHABLE_PASSAGES = {
    "Durrett2019": (
        "01_probabilidad_estadistica/Durrett2019.pdf",
        [(9, 26), (51, 57), (213, 224), (339, 347), (414, 418), (472, 474)],
    ),
    "Wasserman2004": (
        "01_probabilidad_estadistica/Wasserman2004.pdf",
        [(20, 23), (52, 56), (71, 73), (248, 253), (398, 405)],
    ),
    "Shumway2011": (
        "02_series_temporales/Shumway2011.pdf",
        [(14, 52), (530, 541)],
    ),
    "Brockwell2016": (
        "02_series_temporales/Brockwell2016.pdf",
        [(21, 41), (54, 68), (243, 252)],
    ),
    "Wilks2006": (
        "08_evaluacion_y_calidad_aire/Wilks2006.pdf",
        [(74, 79), (107, 129), (162, 165), (356, 398)],
    ),
    "VonStorch1999": (
        "08_evaluacion_y_calidad_aire/VonStorch1999.pdf",
        [(13, 26), (63, 79), (208, 245), (263, 266), (292, 293), (357, 361), (382, 385), (395, 400)],
    ),
    "Hsieh2023": (
        "08_evaluacion_y_calidad_aire/Hsieh2023.pdf",
        [(50, 58), (110, 116), (128, 130), (416, 426)],
    ),
    "Sherman2011": (
        "08_evaluacion_y_calidad_aire/Sherman2011.pdf",
        [(17, 22), (80, 86), (95, 99)],
    ),
}

for tag, (rel_path, ranges) in SEARCHABLE_PASSAGES.items():
    p = LIB_DIR / rel_path
    parts = [extract_range(p, a, b) for (a, b) in ranges]
    (PAS_DIR / f"{tag}_pasajes.txt").write_text("\n".join(parts), encoding="utf-8")

print("Extracción de catálogo, sumarios y pasajes buscables completada en:", OUT_DIR)
