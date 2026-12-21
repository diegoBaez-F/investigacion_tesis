# Manifiesto reproducible de particiones temporales FIUNA (Alternativa 2A)

21 de diciembre de 2026. Implementación reproducible de la **Alternativa 2A** adoptada preliminarmente para la predicción horaria de $\text{PM}_{2{,}5}$ sobre `fiuna_horario_exploratorio_v1` ($\ge 6$ observaciones válidas por hora en UTC, sin extensión temporal mínima obligatoria). No se entrenan modelos ni se modifican los datos horarios de entrada.

## 1. Definición del esquema 2A y frontera causal exacta

Bajo la convención aprobada en §4.6.1 (ec. 4.13), $t_n$ designa el cierre (`fin_utc`) de la última hora de referencia y el soporte de la etiqueta futura para horizonte $h \in \{1, 3, 6, 12, 24\}\text{ h}$ es $I_{n,h} = [t_n + (h-1)\Delta t,\ t_n + h\Delta t)$, que cierra en $t_n + h\Delta t$.

Para todo bloque $[a, b)$:

- **Frontera causal de etiquetas (sin márgenes arbitrarios adicionales):** un origen $t_n$ es elegible en $[a, b)$ para el horizonte $h$ si y solo si:
  1. $t_n \ge a$,
  2. su etiqueta cierra dentro del bloque: $t_n + h\Delta t \le b$, y
  3. tanto la hora de referencia (que cierra en $t_n$) como la hora objetivo $I_{n,h}$ cumplen `pm25_cubre_6 == True`.
- **Bloques adoptados preliminarmente (UTC, extremo derecho exclusivo):**
  - `fold_1`: Entrenamiento `2019-04-01`..`2019-10-29` | Validación `2019-10-29`..`2020-01-01` *(corte ajustado al 29 de octubre de 2019 para preservar íntegro `E06` en validación)*.
  - `fold_2`: Entrenamiento `2019-04-01`..`2020-01-01` | Validación `2020-01-01`..`2020-03-01`.
  - `fold_3`: Entrenamiento `2019-04-01`..`2020-03-01` | Validación `2020-03-01`..`2020-05-01`.
  - `desarrollo_completo` (reajuste final con hiperparámetros congelados): `2019-04-01`..`2020-05-01`.
  - `prueba_principal` (reservada): `2020-05-01`..`2021-01-01` *(preserva íntegros `E11`–`E15`)*.
  - `reserva_complementaria_2021` (opcional, sin compromiso de uso): `2021-01-01`..`2022-01-01`.

## 2. Distinción entre historia causal legítima y contaminación

- **Uso legítimo de historia anterior al origen:** en un bloque de evaluación que inicia en el corte $a$ (p. ej., `2019-10-29 00:00Z` en `fold_1` o `2020-05-01 00:00Z` en `prueba_principal`), un origen $t_n \ge a$ puede consultar legítimamente observaciones pasadas ocurridas antes de $a$ (para formar su ventana de retardos históricos $\le t_n$), puesto que esos registros ya existían antes de emitir el pronóstico.
- **Contaminación prohibida:** existe fuga o contaminación si (a) una etiqueta de entrenamiento cierra después del corte ($t_i + h\Delta t > a$), invadiendo el bloque de evaluación; (b) parámetros de preprocesamiento global (escaladores, selección de covariables, imputadores o hiperparámetros) se ajustan usando observaciones posteriores al corte $a$; o (c) se utiliza `prueba_principal` para seleccionar modelos, ventanas o hiperparámetros. La condición $t_i + h\Delta t \le a$ elimina la fuga de etiquetas por horizonte sin introducir vacíos arbitrarios adicionales.

## 3. Tratamiento documentado de `Estacion1`

`Estacion1` (Campus UNA) carece de registros en 2019 y comienza el `2020-01-01 03:00:00Z` (primer origen nominal $t_n = \text{2020-01-01 04:00:00Z}$):

- **En `fold_1`:** 0 orígenes en entrenamiento y 0 en validación (10 estaciones activas).
- **En `fold_2`:** 0 orígenes en entrenamiento y 1.436 (`h=1`) a 1.413 (`h=24`) en validación. Por tanto, en **modelos independientes por estación**, `Estacion1` queda fuera de `fold_1` y `fold_2` y se incorpora a partir de `fold_3` (1.436–1.413 orígenes en ajuste ene–feb 2020; 1.462–1.439 en validación mar–abr 2020) y en `prueba_principal` (2.898–2.875 orígenes en `desarrollo_completo` ene–abr 2020; 5.876–5.853 en prueba may–dic 2020).
- **En modelos globales/compartidos:** `Estacion1` podría evaluarse en `fold_2` como transferencia espacial (*unseen station*). Para garantizar comparabilidad estricta entre enfoques locales y globales, todo informe experimental deberá reportar por separado **`nucleo_10_estaciones`** (`Estacion2`–`Estacion11`) y **`red_11_estaciones`**.

## 4. Archivos del expediente y reproducción

- [MANIFIESTO_PARTICIONES_2A.json](MANIFIESTO_PARTICIONES_2A.json): especificación legible por máquina, reglas causales, metadatos por estación y huellas SHA-256 de los 11 Parquet de entrada y de `01_episodios_2019_2020.csv`.
- [tamanos_muestrales_estacion_horizonte.tsv](tamanos_muestrales_estacion_horizonte.tsv): tamaños muestrales efectivos base por partición, rol, estación y horizonte ($h \in \{1, 3, 6, 12, 24\}$ y `n_comun_5h`).
- [resumen_particiones_por_horizonte.tsv](resumen_particiones_por_horizonte.tsv): totales agregados para `nucleo_10_estaciones`, `Estacion1`, `red_11_estaciones` y `grupo_I_6_estaciones`.
- [asignacion_episodios_2A.tsv](asignacion_episodios_2A.tsv): correspondencia exacta de `E01`–`E15` con los bloques de 2A (`E06` íntegro en `fold_1_validacion`; `E11`–`E15` íntegros en `prueba_principal`; `E08` de baja actividad ígnea cruza el límite de año entre `fold_1_validacion` y `fold_2_validacion`).
- [generar_manifiesto_particiones.py](generar_manifiesto_particiones.py): generador reproducible de solo lectura.
- [SHA256SUMS.txt](SHA256SUMS.txt): sumas de verificación del expediente.

Reproducción en Debian (entorno con `pandas` y `pyarrow`):

```bash
python generar_manifiesto_particiones.py --out-dir /tmp/verificacion_particiones_2A
```
