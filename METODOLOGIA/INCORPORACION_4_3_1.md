# Incorporación definitiva de §4.3.1. Ingestión y reconstrucción de la referencia temporal

19 de diciembre de 2026. El investigador aprueba científica, editorial y visualmente la consolidación de §4.3.1 («Ingestión y reconstrucción de la referencia temporal»), la Tabla 4.2 y la Figura 4.3, ya compiladas localmente en `tesis_maestria` sin modificaciones adicionales respecto de la consolidación.

## 1. Integridad documental verificada

Se preservaron íntegros todos los antecedentes documentales, los artefactos reproducibles de la Figura 4.3 y los PDF de la memoria, comprobados mediante SHA-256:

| Archivo | Repositorio / ubicación | SHA-256 |
|---|---|---|
| [PROPUESTA_4_3_1.md](PROPUESTA_4_3_1.md) | `investigacion_tesis/METODOLOGIA` | `bc287453898280653ef2a7c3d415564091fbd837a76814873c4314d9645d354d` |
| [DICTAMEN_4_3_1.md](DICTAMEN_4_3_1.md) | `investigacion_tesis/METODOLOGIA` | `327a41336ffa3c0bdf25d2780a35d0b0739b3e2c1c45b7500f4ba4b35b378757` |
| [CONSOLIDACION_4_3_1.md](CONSOLIDACION_4_3_1.md) | `investigacion_tesis/METODOLOGIA` | `2803d7c188a6096b60f50fa2b363c3517584e268839c74cef1511ddefce7a318` |
| `figuras/fig_04_reconstruccion_anclas.pdf` | `tesis_maestria` | `a1303ae9853c2101972f5720d91e3dc8fea9a11568ab43660dd32605956d6076` |
| `scripts/generar_fig_04_anclas.py` | `tesis_maestria` | `0d3d0cbe2a2347f3bbd195a7f233f1eed7b1459eb8d560211cc60812a920992b` |
| `scripts/datos_fig_04_anclas/casos.tsv` | `tesis_maestria` | `e62ec8b955ce12ae29a198ea350a8170d4d4dfde67f49d96d048aac2ec766a7a` |
| `main.pdf` (compilación final vigente, 209 pp., 129 ref.) | `tesis_maestria` (excluido de Git) | `5ad8932c081ac1eb0a13027ee5e19f39f68bdef2e83297450f88b717a4323fe9` |
| `main_anotado.pdf` | `tesis_maestria` (intacto, excluido de Git) | `369287ee80d4225c4e076e602bc2cc91d54c073895ed1c4b952631696218d398` |

## 2. Alcance del cierre

- Se incorpora definitivamente §4.3.1 bajo §4.3 («Tratamiento y caracterización de las observaciones») en `capitulos/03_metodologia.tex`, incluyendo las ecuaciones (4.1)–(4.4), la Tabla 4.2 y la Figura 4.3 (`figuras/fig_04_reconstruccion_anclas.pdf`), junto con su generador reproducible (`scripts/generar_fig_04_anclas.py` y `scripts/datos_fig_04_anclas/casos.tsv`).
- No se modificó el texto aprobado ni se recompiló `main.pdf`, pues ya refleja el estado final verificado en [CONSOLIDACION_4_3_1.md](CONSOLIDACION_4_3_1.md) (209 páginas, 129 referencias, `main.bbl` idéntico y avisos preexistentes sin incremento).
- Se conservan las cuestiones diferidas registradas en la consolidación (cotejo de localizadores pendientes, bitácoras instrumentales y segunda referencia absoluta de 2021).
- §4.2.2 (observaciones de MADES) permanece aplazada hasta recuperar el acceso a `cluster`.
- No se inicia todavía §4.3.2.
- La sincronización con `cluster` permanece pendiente; la rama `infraestructura-colab` del repositorio de investigación se preserva en `da5c499dbb466c878b0f24b85e57ca907241f27f`.
