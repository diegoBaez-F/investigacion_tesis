# Encargo: fichas de E01 a E04
Confirmado por el autor el 2027-01-01. Lo ejecuta Codex.

**Modelo a seguir:** `~/historia_fisica_E05_20261231/ficha.md`: mismas secciones, tablas y criterios de picos (prominencia ≥ 8 µg/m³, separación ≥ 12 h).

**Ventanas (hora local UTC−4, inicio de cada hora; las de `~/tabla_comparativa_E01_E15_20261231/`)**
| Episodio | Inicio | Fin |
|---|---|---|
| E01 | 18/07/2019 20:00 | 25/07/2019 19:00 |
| E02 | 18/08/2019 20:00 | 28/08/2019 19:00 |
| E03 | 05/09/2019 20:00 | 12/09/2019 19:00 |
| E04 | 11/09/2019 20:00 | 19/09/2019 19:00 |

Las series de `historia_fisica_E0N` empiezan y terminan antes y después: recortar. E03 y E04 comparten 24 horas: decirlo en ambas fichas.

**Insumos ya calculados**
- `~/historia_fisica_E0N_20261231/salidas/`: PM2,5, METAR, sondeos, lluvia, fuegos, retrotrayectorias, AOD.
- `~/procedencia_aire_hysplit_2019_2020_20261231/salidas/`: `paso_fuegos.csv` (llegada t ↔ hora de PM2,5 que empieza en t−1 h), `aod_2019.csv` (E01 no tiene `aod_50km.csv`), `base_horaria.csv`.
- `~/historia_humo_hysplit_E01_E04_20261231/salidas/humo_por_region.csv` y `~/historia_humo_indice_E01_E04_20261231/salidas/indice_humo.csv`.
- `~/entrega_meteo_E01_E15/E0N/`: WRF, ERA5 y CHIMERE archivados.

**Reglas**
1. Solo lo ya calculado. No recalcular HYSPLIT, no correr WRF ni CHIMERE, no descargar nada. Si falta un dato, escribirlo en «Lo no conseguido».
2. Describir lo observado y su orden en el tiempo. No atribuir causas ni fracciones de humo. El índice de humo solo indica orden, no concentración.
3. Distinguir siempre observación de modelo.
4. No cambiar entradas ni modelos de la predicción.
5. Figuras: no rehacerlas. Indicar en cada ficha cuáles existen y cuáles no están limpias para la memoria.
6. No modificar las carpetas de origen ni el repositorio de la tesis. Escribir solo en esta carpeta: `ficha_E01.md` a `ficha_E04.md` y un guion único si hace falta.
7. Comprobar cada número de la ficha contra su tabla antes de entregar.
8. Si algo tarda más de unos minutos, con nohup fuera de sesión.

**Entrega:** en orden E01, E02, E03, E04. Al final, un resumen de no más de 15 líneas: qué pasó en cada episodio, qué faltó y qué números no se pudieron comprobar. Después, detenerse; no empezar E06.
