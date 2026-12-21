# Consolidación del expediente de caracterización estadística y espaciotemporal de FIUNA (§4.3.6, desarrollo 2A)

21 de diciembre de 2026. Registra el estado del expediente [CARACTERIZACION_HORARIA_DESARROLLO_2A](../CARACTERIZACION_DATOS/FIUNA/CARACTERIZACION_HORARIA_DESARROLLO_2A/README.md), preserva los documentos metodológicos que lo originaron y enlaza las dos propuestas de redacción para revisión editorial. No se modificó el manuscrito, no se entrenaron modelos y no se ejecutaron análisis nuevos.

## 1. Estado del expediente

- **Aceptación preliminar del investigador:** el investigador aprobó preliminarmente los cuatro diagnósticos, las siete tablas y las cuatro figuras principales del expediente, ejecutados exclusivamente sobre `desarrollo_completo` de la alternativa 2A (`2019-04-01` a `2020-05-01`, UTC). La aceptación no es definitiva y no constituye aprobación del texto del manuscrito.
- **Validación independiente:** **pendiente**. Solo se dispone del verificador interno `verificar_caracterizacion_2a.py`, escrito por el mismo agente que el generador, que comprueba cotas matemáticas, recálculo de ACF y PACF en una estación, identidades algebraicas, geometría de los 55 pares y reproducción determinista de las tablas y del manifiesto. No sustituye una auditoría científica independiente.
- **Reserva experimental:** el filtro temporal se aplicó en la lectura de los Parquet. No se cargó ninguna concentración de `prueba_principal` (`2020-05-01..2021-01-01`) ni de 2021. La coincidencia con [MANIFIESTO_PARTICIONES_2A.json](PARTICIONES_TEMPORALES_FIUNA_2A/MANIFIESTO_PARTICIONES_2A.json) se verificó estación por estación (96.423 horas `cubre_6`, 96.080 orígenes `comun_5h`).

## 2. Contenido preservado

| Componente | Archivos |
|---|---|
| Programas | `caracterizar_horaria_2a.py` (generador determinista), `verificar_caracterizacion_2a.py` (verificador independiente del cálculo, no de la autoría) |
| Tablas (7) | `ciclo_diurno_semestral`, `acf_niveles_y_anomalias`, `pacf_ols_48h`, `incrementos_multihorizonte`, `umbrales_y_rachas_excedencia`, `correlacion_espacial_pares`, `ccf_anomalias_pares` |
| Figuras (4) | `01_estructura_temporal_ciclos_memoria`, `02_incrementos_multihorizonte`, `03_persistencia_rachas_excedencia`, `04_dependencia_espacial_red` |
| Manifiestos y huellas | `MANIFIESTO.json` (soporte, procedencia por estación, varianza por fase, estabilidad de umbrales por pliegue, SHA-256 de los 11 Parquet de entrada), `SHA256SUMS.txt` |
| Informes | `INFORME.md`, `README.md` |
| Metodología | [PROPUESTA_4_3_6.md](PROPUESTA_4_3_6.md) (propuesta original), [DICTAMEN_4_3_6.md](DICTAMEN_4_3_6.md) (dictamen independiente de la propuesta), [CONSOLIDACION_METODOLOGICA_4_3_6.md](CONSOLIDACION_METODOLOGICA_4_3_6.md) (protocolo corregido) |
| Redacción para revisión | [PROPUESTA_REDACCION_4_3_5.md](PROPUESTA_REDACCION_4_3_5.md), [PROPUESTA_REDACCION_4_3_6.md](PROPUESTA_REDACCION_4_3_6.md) |

Los productos horarios (`horario/*.parquet`) permanecen fuera de Git, en `/home/dbaez/pm25_ml_experiment/02_data_intermediate/sensores_bajo_costo/fiuna_horario_exploratorio_v1/`. El expediente pesa menos de 2 MB.

## 3. Correcciones aplicadas durante la consolidación

La revisión de las cifras del informe frente a las tablas y el manifiesto produjo las siguientes correcciones, ya incorporadas:

1. `INFORME.md` §1: lecturas subhorarias, horas completas y horas parciales de `cubre_6` (1.153.588; 94.798; 1.625).
2. `INFORME.md` §2.1: rangos horarios de los perfiles urbanos y de Cerrito, soporte de ventanas contiguas del PACF y precisión del umbral de 0,015 (aplica a anomalías; en niveles es 0,033).
3. `INFORME.md` §2.2: cociente RMSE/MAE por estación y colas de Cerrito.
4. `INFORME.md` §2.3: tasas de excedencia del corte fijo de 25 µg/m³ (11,7 % en `Estacion3`, 15,7 % en `Estacion1`, 10,1 % en `Estacion11`, 2,1 % en `Estacion7`) y rangos de duración con \(\tau_{\mathrm{sep}}=0\) y 6 h.
5. `INFORME.md` §2.4: medianas de la CCF metropolitana (0,700 en \(\ell=0\); 0,655 y 0,623 en \(\ell=\mp1\); 0,216 y 0,226 en \(\ell=\mp6\)).
6. `caracterizar_horaria_2a.py`: la tabla `incrementos_multihorizonte.tsv` duplicaba las cinco filas de `Estacion1` (70 filas). Se eliminó la duplicación (65 filas = 13 entidades × 5 horizontes). Los valores no cambiaron. El verificador incorpora ahora la comprobación de unicidad de claves.

La etiqueta `hora_utc` designa la hora de inicio del intervalo `[inicio_utc, fin_utc)`. Se declara en el README.

## 4. Decisiones pendientes que se conservan abiertas

- Ventanas de entrada, retardos y resúmenes, referencias predictivas por horizonte, formulación de la variable objetivo y pérdida, uso de información espacial y meteorológica, y definición de umbrales de transición dentro de cada pliegue (detalle en [PROPUESTA_REDACCION_4_3_6.md](PROPUESTA_REDACCION_4_3_6.md), §6).
- Política de admisibilidad física, tratamiento de PM₁₀ en `Estacion2` y `Estacion4`, disponibilidad al emitir y uso de 2021 (detalle en [PROPUESTA_REDACCION_4_3_5.md](PROPUESTA_REDACCION_4_3_5.md), §5).
- Momento de la caracterización descriptiva de mayo a diciembre de 2020 (después de registrar las decisiones de §4.6 en el control de versiones).
- Validación independiente del expediente y de ambas redacciones, aprobación editorial de las dos subsecciones, incorporación al manuscrito, referencias y localizadores.

Las particiones 2A permanecen adoptadas de forma preliminar.
