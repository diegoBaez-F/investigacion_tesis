# Dispersión retrospectiva HYSPLIT y procedencia del aire (2019–2020)

Este expediente versiona los guiones, reglas congeladas, informes, figuras y tablas resumidas de los tres bloques producidos entre el 27/12/2026 y el 01/01/2027:

- `paso3_piloto/`: piloto de septiembre de 2019 (copiado de `/home/dbaez/paso3_humo_20261227`).
- `paso4_serie_humo/`: serie horaria completa 2019–2020 de humo GFAS × HYSPLIT (`salidas/humo_horario.csv`, copiado de `/home/dbaez/paso4_humo_serie_20261227`).
- `procedencia_2019_2020/`: cruces estratificados de paso por fuegos y evaluación del índice de humo (`reglas.md`, `informe.md`, `para_la_memoria.md`, figuras y tablas incluida `salidas/base_horaria.csv`; copiado de `/home/dbaez/procedencia_aire_hysplit_2019_2020_20261231`).

## Archivos pesados o descargables conservados fuera de Git

| Producto excluido | Ubicación en disco local | Tamaño aprox. | Cómo se regenera |
|---|---|---:|---|
| Corridas HYSPLIT (`cdump`, 15.432 llegadas) y pruebas | `/home/dbaez/paso4_humo_serie_20261227/runs/` y `pruebas/` | 9,76 GiB | `python -B scripts/serie.py` en `/home/dbaez/paso4_humo_serie_20261227` (requiere `hycs_std` de HYSPLIT 5.4.2, GDAS1 en `/home/dbaez/tesis/data/gdas1/raw/` y GFAS v1.2 en `/home/dbaez/pm25_ml_experiment/01_data_raw/fire_external/gfas/`). |
| Corridas piloto septiembre 2019 (`cdump`) | `/home/dbaez/paso3_humo_20261227/runs/` y `pruebas/` | 427 MB | Guiones de `paso3_piloto/scripts/` en `/home/dbaez/paso3_humo_20261227`. |
| Descargas METAR auxiliares (`SGAS_a.csv`, `SGAS_b.csv`) | `/home/dbaez/procedencia_aire_hysplit_2019_2020_20261231/datos/` | 0,33 MB | Descarga IEM ASOS/METAR para `SGAS`; los cruces A y B se regeneran con `scripts/01_paso_fuegos.py`, `02_aod.py`, `03_comparar.py`, `04_figuras.py` y `07_cierre.sh` leyendo `runs/` de `paso4_humo_serie_20261227`. |

## Integridad

Las huellas SHA-256 de todos los archivos versionados en este expediente constan en `SHA256SUMS.txt` y se comprueban con `sha256sum -c SHA256SUMS.txt`.
