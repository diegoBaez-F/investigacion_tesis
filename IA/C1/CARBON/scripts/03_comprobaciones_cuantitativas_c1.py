#!/usr/bin/env python3
"""
Comprobaciones cuantitativas y documentales para la propuesta de investigación
del Bloque C1:
1. Contabilidad exacta de páginas pertinentes frente a páginas totales por recorrido
   y global (sin doble conteo de volúmenes compartidos).
2. Verificación numérica/algebraica de las identidades de varianza en muestra finita
   de la media temporal, caso AR(1) y autocovarianza inducida por filtro de media móvil.
"""

import csv
from pathlib import Path

import numpy as np

COMP_DIR = Path("/home/dbaez/investigacion_tesis/IA/C1/CARBON/comprobaciones")
COMP_DIR.mkdir(parents=True, exist_ok=True)

# 1. Registro exacto de intervalos pertinentes por recorrido
DOC_TOTAL_PDF = {
    "Durrett2019.pdf": 490,
    "Williams1991.pdf": 265,
    "Grimmett2001.pdf": 608,
    "Brockwell1987.pdf": 530,
    "Hamilton1994.pdf": 813,
    "Fan2005.pdf": 565,
    "Shumway2011.pdf": 606,
    "Wilks2006.pdf": 649,
    "VonStorch1999.pdf": 495,
    "Hsieh2023.pdf": 649,
}

# Cada entrada: (recorrido, documento, rol, seccion, imp_ini, imp_fin, pdf_ini, pdf_fin)
SELECTIONS = [
    # R1
    ("R1", "Durrett2019.pdf", "Rectora", "§1.1–1.3 Espacios, distribuciones en R^d y v.a.", 1, 18, 9, 26),
    ("R1", "Durrett2019.pdf", "Rectora", "§4.1 Esperanza condicional y r.c.d.", 205, 216, 213, 224),
    ("R1", "Durrett2019.pdf", "Rectora", "Ap. A.3 Teorema de extensión de Kolmogorov", 464, 466, 472, 474),
    ("R1", "Williams1991.pdf", "Complementaria", "Cap. 9 Esperanza condicional (proyección L2 y propiedades)", 83, 92, 97, 106),
    ("R1", "Williams1991.pdf", "Complementaria", "§10.1–10.2 Espacios filtrados y procesos adaptados", 93, 95, 107, 109),
    ("R1", "Brockwell1987.pdf", "Complementaria", "§2.7 Esperanza condicional vs mejor predictor lineal en L2", 62, 65, 73, 76),
    # R2
    ("R2", "Brockwell1987.pdf", "Rectora", "§1.2–1.5 Procesos estocásticos, estacionariedad y ACVF", 8, 32, 19, 43),
    ("R2", "Brockwell1987.pdf", "Rectora", "§1.7* Teorema de existencia de Kolmogorov en series temporales", 37, 39, 48, 50),
    ("R2", "Brockwell1987.pdf", "Rectora", "§7.1–7.2 Estimación de la media y autocovarianza muestral", 211, 221, 222, 232),
    ("R2", "Brockwell1987.pdf", "Rectora", "§11.1–11.2 Series multivariadas estacionarias y estimación", 391, 406, 402, 417),
    ("R2", "Hamilton1994.pdf", "Complementaria", "§10.1–10.2 Procesos vectoriales estacionarios en covarianza", 257, 266, 271, 280),
    ("R2", "Hamilton1994.pdf", "Complementaria", "§10.5 Propiedades asintóticas de la media muestral vectorial", 279, 285, 293, 299),
    ("R2", "Shumway2011.pdf", "Contraste_opcional", "§1.4–1.7 Dependencia, estacionariedad, CCF y series vectoriales", 17, 38, 30, 51),
    # R3
    ("R3", "Hamilton1994.pdf", "Rectora", "§3.1 Esperanzas, estacionariedad y ergodicidad (media vs 2.º orden)", 43, 47, 57, 61),
    ("R3", "Hamilton1994.pdf", "Rectora", "§22.1–22.2 Cambios de régimen y cadenas de Markov ergódicas", 677, 685, 691, 699),
    ("R3", "Durrett2019.pdf", "Rectora", "§6.1–6.2 Sucesiones estacionarias y teorema ergódico de Birkhoff", 331, 339, 339, 347),
    ("R3", "Fan2005.pdf", "Complementaria", "§2.1.4 Modelos no lineales ergódicos", 33, 37, 50, 54),
    ("R3", "Fan2005.pdf", "Complementaria", "§2.6.1–2.6.2 Coeficientes de mixing (alpha, beta, rho, phi, psi)", 67, 73, 84, 90),
    ("R3", "Grimmett2001.pdf", "Contraste_opcional", "§9.5 Teorema ergódico para procesos débil/fuertemente estacionarios", 393, 399, 404, 410),
    # R4
    ("R4", "Wilks2006.pdf", "Rectora", "§4.4.2–4.4.6 Distribuciones continuas positivas, extremos y mezclas", 88, 110, 107, 129),
    ("R4", "Wilks2006.pdf", "Rectora", "§5.2.4 Correlación serial y tamaño muestral efectivo", 143, 146, 162, 165),
    ("R4", "Wilks2006.pdf", "Rectora", "§8.3.5 Varianza de un promedio temporal en muestra finita", 363, 366, 382, 385),
    ("R4", "Wilks2006.pdf", "Rectora", "§8.4 Análisis armónico de ciclos diurno y anual", 371, 379, 390, 398),
    ("R4", "VonStorch1999.pdf", "Complementaria", "§1.2 Ciclo anual, no estacionariedad e inhomogeneidades observacionales", 7, 14, 18, 25),
    ("R4", "VonStorch1999.pdf", "Complementaria", "§11.3 Interpretación física y direccional de la covarianza cruzada", 228, 234, 239, 245),
    ("R4", "VonStorch1999.pdf", "Complementaria", "§15.4 Cicloestacionariedad", 346, 350, 357, 361),
    ("R4", "VonStorch1999.pdf", "Complementaria", "§17.1 Tiempo de decorrelación y varianza de promedios temporales", 371, 374, 382, 385),
    ("R4", "Hsieh2023.pdf", "Complementaria", "§11.6 Promediado temporal por ventanas móviles y efectos inducidos", 401, 405, 422, 426),
]

pag_tsv = COMP_DIR / "verificacion_paginacion_candidatos.tsv"
with pag_tsv.open("w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, delimiter="\t")
    w.writerow(["recorrido", "documento", "rol", "seccion", "imp_ini", "imp_fin", "pdf_ini", "pdf_fin", "paginas_bloque", "offset_pdf_menos_imp"])
    for r, doc, rol, sec, i0, i1, p0, p1 in SELECTIONS:
        n_pg = p1 - p0 + 1
        assert n_pg == (i1 - i0 + 1), f"Desajuste de longitud en {doc} {sec}"
        w.writerow([r, doc, rol, sec, i0, i1, p0, p1, n_pg, p0 - i0])

# Resumen por recorrido
res_tsv = COMP_DIR / "resumen_volumenes_lectura.tsv"
tracks = ["R1", "R2", "R3", "R4"]
with res_tsv.open("w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, delimiter="\t")
    w.writerow(["recorrido", "paginas_nucleares", "paginas_contraste_opcional", "paginas_totales_recorrido", "documentos_nucleares", "suma_pdf_documentos_nucleares"])
    tot_nuc = 0
    tot_opt = 0
    nuc_docs_global = set()
    all_docs_global = set()
    for tr in tracks:
        rows = [x for x in SELECTIONS if x[0] == tr]
        nuc = sum((x[7] - x[6] + 1) for x in rows if x[2] != "Contraste_opcional")
        opt = sum((x[7] - x[6] + 1) for x in rows if x[2] == "Contraste_opcional")
        ndocs = sorted({x[1] for x in rows if x[2] != "Contraste_opcional"})
        adocs = sorted({x[1] for x in rows})
        nuc_docs_global.update(ndocs)
        all_docs_global.update(adocs)
        sum_pdf = sum(DOC_TOTAL_PDF[d] for d in ndocs)
        tot_nuc += nuc
        tot_opt += opt
        w.writerow([tr, nuc, opt, nuc + opt, ",".join(ndocs), sum_pdf])
    w.writerow([
        "GLOBAL_SIN_DUPLICAR_LIBROS",
        tot_nuc,
        tot_opt,
        tot_nuc + tot_opt,
        ",".join(sorted(nuc_docs_global)),
        sum(DOC_TOTAL_PDF[d] for d in nuc_docs_global),
    ])
    w.writerow([
        "GLOBAL_CON_CONTRASTE_SIN_DUPLICAR_LIBROS",
        tot_nuc,
        tot_opt,
        tot_nuc + tot_opt,
        ",".join(sorted(all_docs_global)),
        sum(DOC_TOTAL_PDF[d] for d in all_docs_global),
    ])

# 2. Comprobación algebraica/numérica exacta de identidades clave de V7
N = 24
phi = 0.85
sigma2 = 1.0
gamma0 = sigma2 / (1.0 - phi**2)
# Matriz de covarianza exacta de AR(1) estacionario de tamaño N
idx = np.arange(N)
Sigma = gamma0 * (phi ** np.abs(idx[:, None] - idx[None, :]))
ones = np.ones(N) / N
var_matrix = float(ones @ Sigma @ ones)

rho = phi ** np.arange(1, N)
B_N = 1.0 + 2.0 * float(np.sum((1.0 - np.arange(1, N) / N) * rho))
var_formula = (gamma0 / N) * B_N
B_inf = (1.0 + phi) / (1.0 - phi)
N_eff_exact = N / B_N
N_eff_asymp = N / B_inf

# Filtro de media móvil de longitud M sobre ruido blanco unitario
M = 24
# Covarianza exacta gamma_W(h) = (1/M^2) * max(0, M - |h|) * sigma^2
h_vals = np.arange(0, M + 2)
gamma_W_formula = np.maximum(0, M - h_vals) / (M**2)
# Contraste mediante convolución matricial exacta
T = 80
A = np.zeros((T - M + 1, T))
for i in range(T - M + 1):
    A[i, i : i + M] = 1.0 / M
Cov_W = A @ np.eye(T) @ A.T
gamma_W_matrix = np.array([Cov_W[0, h] for h in h_vals])

err_var = abs(var_matrix - var_formula)
err_ma = float(np.max(np.abs(gamma_W_formula - gamma_W_matrix)))
assert err_var < 1e-14, f"Error en identidad de varianza finita: {err_var}"
assert err_ma < 1e-15, f"Error en covarianza de media móvil: {err_ma}"

report_lines = [
    "=== COMPROBACIÓN CUANTITATIVA PRELIMINAR DE PUNTOS CRÍTICOS (C1) ===",
    f"1. Identidad exacta en muestra finita Var(X_bar_N) para AR(1) con N={N}, phi={phi}:",
    f"   Var matricial exacta       = {var_matrix:.12f}",
    f"   Var por doble suma plegada = {var_formula:.12f}",
    f"   Discrepancia absoluta      = {err_var:.3e}",
    f"   Factor exacto B_N          = {B_N:.6f}  -> N_ef exacto = {N_eff_exact:.3f}",
    f"   Factor asintótico B_inf    = {B_inf:.6f} -> N_ef asint. = {N_eff_asymp:.3f}",
    f"   Sesgo relativo al usar B_inf en N={N}: {(B_inf - B_N)/B_N * 100:.2f}% (justifica validar V7 en muestra finita).",
    "",
    f"2. Autocovarianza inducida por ventana móvil de M={M} pasos sobre ruido blanco:",
    f"   gamma_W(0) = {gamma_W_formula[0]:.6f}, rho_W(1) = {gamma_W_formula[1]/gamma_W_formula[0]:.6f}, "
    f"rho_W(12) = {gamma_W_formula[12]/gamma_W_formula[0]:.6f}, rho_W(24) = {gamma_W_formula[24]/gamma_W_formula[0]:.6f}",
    f"   Discrepancia máxima fórmula vs operador matricial = {err_ma:.3e}",
]
(COMP_DIR / "comprobacion_identidades_c1.txt").write_text("\n".join(report_lines) + "\n", encoding="utf-8")
print("\n".join(report_lines))
