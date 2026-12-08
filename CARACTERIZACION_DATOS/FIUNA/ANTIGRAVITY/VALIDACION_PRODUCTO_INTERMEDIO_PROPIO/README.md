# Validación independiente del producto intermedio propio FIUNA v1

Validación dirigida e independiente sobre los 32 CSV originales de FIUNA (2019–2021) y el producto generado en `/home/dbaez/pm25_ml_experiment/02_data_intermediate/sensores_bajo_costo/fiuna_intermedio_propio_v1/`, frente al expediente de Codex en `CODEX/PRODUCTO_INTERMEDIO_PROPIO/`.

**Dictamen:** **APROBADA** (cero errores reales detectados en los datos generados ni en la implementación de las reglas acordadas).

## 1. Evidencia reproducible ejecutada

- Script independiente: [validar_independiente.py](validar_independiente.py) (ejecutado con `/home/dbaez/env/miniconda3/envs/env_asu/bin/python`, salida archivada en [VERIFICACION_INDEPENDIENTE.json](VERIFICACION_INDEPENDIENTE.json)).
- Integridad en disco del producto: `sha256sum -c SHA256SUMS_DATOS.txt` en `fiuna_intermedio_propio_v1/` finalizó con código `0` (todos los archivos con suma coincidente).

## 2. Resultados por punto de validación

1. **Correspondencia especificación–constructor:** `construir_producto.py` implementa fielmente `ESPECIFICACION_METODOLOGICA.md`, `ESQUEMA_DATOS.md` y `REGISTRO_DECISIONES.tsv`. Se verificaron los esquemas reales (`decimal128(18, 6)` para las 7 mediciones, `uint8` para `mascara_disponibilidad`, `timestamp[ns]` para `marca_original`, `timestamp[ns, tz=UTC]` para `utc_*` y `D.utc`), la unicidad de `(fila_uid, decision)` en `E/operaciones.parquet` y la correspondencia de forma y columnas de las 5 tablas rectoras en `E/` con los TSV originales.
2. **Balance de las 2.901.003 filas físicas:** Verificado directamente desde los 32 CSV originales (SHA-256 y tamaño concordantes) y `BALANCE_REGISTROS.tsv`: `72` vacías (`;;;;;;;;;`) + `2.897.064` en `B` + `1.620` en `B_vinculada` + `2.247` en `C` = `2.901.003` filas físicas.
3. **Trazabilidad efectiva hasta los CSV originales:** Para las `2.901.003` filas de `A/filas_01..32.parquet`, la concatenación exacta de los tramos `[byte_inicio : byte_inicio + longitud_bytes]` reconstruye byte a byte los 32 CSV originales, y `fila_uid = fuente_id * 1_000_000 + linea` enlaza unívocamente cada observación de `B`, `B_vinculada`, `C` y `D` con su línea física original.
4. **Normalizaciones, reconstrucciones temporales y consolidaciones:**
   - **PM₁₀:** Exactamente `94` filas con `pm10_normalizado == True`, concordantes con `REGISTROS_AMBIGUOS.tsv` (`texto_posterior = token.replace(".", "", 1)`), sin alteraciones numéricas en el resto de tokens.
   - **Tiempo:** Reconstrucción independiente de `utc_candidata` y `utc_menos_reloj_min` desde `(fecha, hora)` del CSV + `ajustes_estacionales_red.tsv` + `bloques_compensatorios_22.tsv` + `E052` (`534` filas compensadas), sin importar `auditar_estructura.py`. Las 4 rachas autorizadas (`M021`, `M023`, `M028`, `M030`, `33` filas) coinciden en ambas anclas sin colisiones.
   - **Consolidación y máscara:** Todas las `1.620` copias vinculadas (`1.432` completas + `188` parciales) coinciden en estación, `utc_asignada`, `mascara_disponibilidad` y valores decimales exactos con su representante en `B`. La máscara `uint8` coincide bit a bit con la validez de los 7 campos en `B` (`813.816` celdas nulas).
5. **Preservación de las 2.247 filas indeterminadas (`C`):** `C/indeterminadas.parquet` conserva las `2.247` filas de las 36 rachas no asignables con `utc_asignada` nula, mediciones idénticas a los CSV y `2.244` representantes numéricos únicos (incluidos los 3 pares parciales de `M032`, ausentes de `D`).
6. **Retícula regular (`D`):** Para las 11 estaciones, `D` cubre exactamente `[min(B.utc_asignada), max(B.utc_asignada)]` con paso constante de `300 s` (`hay_observacion[0]` y `hay_observacion[-1]` verdaderos). Totales concordantes con `LIMITES_RETICULA.tsv`: `3.090.138` posiciones (`2.897.064` observadas idénticas a `B`, `193.074` vacías con los 9 campos de observación nulos, `271.272` observadas con algún campo nulo). Sin interpolación, agregación ni cambio de escala en `pres`.
7. **Suficiencia e independencia de `verificar_producto.py`:** `verificar_producto.py` realiza comprobaciones reales de bytes, longitudes, `B`/`B_vinculada`/`C` contra CSV y `D` contra `B`, pero presenta brechas de independencia y cobertura:
   - No recalcula `marca_original`, `utc_candidata`, `utc_menos_reloj_min` ni `utc_asignada` desde `(fecha, hora)` y las tablas rectoras (solo coteja `B.utc_asignada == A.utc_asignada`).
   - No verifica `mascara_disponibilidad` bit a bit contra los 7 campos.
   - No verifica la igualdad numérica entre los 3 pares de `M032` en `C`.
   - No verifica explícitamente que `D.hay_observacion[0]` y `D.hay_observacion[-1]` sean verdaderos.
   - No verifica `E/{bloques,eventos,e052,rachas,m032}.parquet`, `BALANCE_REGISTROS.tsv`, `LIMITES_RETICULA.tsv` ni `SHA256SUMS_DATOS.txt`.

## 3. Clasificación de hallazgos

- **Errores reales:** Ninguno.
- **Limitaciones conocidas (del alcance acordado):** Escala de `pres` conservada pendiente de conciliación documental; ajustes subhorarios fuera de `v1`; `2.247` filas de `C` sin `utc_asignada` y excluidas de `D`; brechas de independencia de `verificar_producto.py` detalladas arriba (subsanadas por `validar_independiente.py`).
- **Mejoras no esenciales:** (i) En `ESQUEMA_DATOS.md` se cita `mtime` en lugar de `mtime_iso` (y otro orden de columnas) para `A/fuentes.parquet`; (ii) en `construir_producto.py` (`add_clock`, líneas 120, 124, 131), la variable local `original` se calcula sin usarse; (iii) en `construir_producto.py` (`consolidate`, línea 183), el prefiltro `f.utc_candidata.duplicated(keep=False)` asume ausencia de colisiones externas en las 4 rachas asignadas (garantizada por `apply_runs` y `b.utc_asignada.is_unique`).
