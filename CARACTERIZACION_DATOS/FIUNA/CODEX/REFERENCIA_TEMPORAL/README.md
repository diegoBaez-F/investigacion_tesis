# Referencia Temporal Efectiva de las Observaciones Originales de FIUNA (2019–2021)

Investigación exploratoria y reproducible sobre la referencia temporal de los 32 CSV crudos de la red FIUNA durante 2019–2021, ejecutada en `cluster` con el entorno `env_asu` en modo estrictamente de solo lectura sobre los datos originales. El detalle documental de fuentes, códigos de adquisición y huellas SHA-256 se presenta en [INVENTARIO_Y_PROCEDENCIA.md](INVENTARIO_Y_PROCEDENCIA.md) y en `tablas/insumos_fuentes.tsv`.

---

## 1. Hallazgos estructurales en los CSV originales de FIUNA

La auditoría conjunta de marcas temporales (`d_min`) e incrementos del identificador secuencial (`d_id`, discrepancia `d_min − 5·d_id`) en los 32 archivos crudos permitió reconstruir íntegramente la historia operativa de los relojes de las once estaciones sin recurrir a variables meteorológicas:

1. **Pérdidas inducidas por `America/Asuncion` (`tablas/perdidas_localizacion_asuncion.tsv`)**: localizar directamente las marcas crudas con las reglas oficiales de `America/Asuncion` descarta exactamente **627 registros** válidos (`120` el `06/10/2019`, `132` el `21/03/2020`, `111` el `04/10/2020`, `132` el `27/03/2021` y `132` el `03/10/2021`), porque los relojes físicos de la red no cambiaron en la medianoche oficial de esos domingos.
2. **Veintidós bloques compensatorios de 24 registros (`tablas/bloques_compensatorios_22.tsv`)**: el segundo domingo de marzo de 2020 (`08/03/2020`) y de 2021 (`14/03/2021`) —fechas coincidentes con la regla norteamericana de horario de verano (`M3.2.0/02:00`)— las **11 estaciones** saltan simultáneamente de `01:55` a `03:00` (`+65 min`, `ΔID = +1`) y, tras exactamente **24 registros consecutivos** (`03:00` a `04:55`, dos horas), retroceden de `04:55` a `04:00` (`−55 min`, `ΔID = +1`), totalizando **528 registros** (`480` en `Estacion1`–`Estacion10`). Restar `60 minutos` exclusivamente a esos 528 registros restituye la biyección temporal sin huecos ni colisiones.
3. **Identificación del retroceso estacional de otoño de 2020 (`tablas/ajustes_estacionales_red.tsv`)**: el retroceso estacional que no aparecía como `d_min < 0` ocurrió efectivamente el **lunes 23/03/2020 entre las 11:50 y las 13:40** (un día después del cambio oficial paraguayo del domingo `22/03/2020`) en **las 11 estaciones**. En cada estación aparece un único paso nominal de `+5 min` acompañado de un salto exacto **`ΔID = +13`** (`d_min − 5·ΔID = −60,0 min`, equivalente a 12 registros intermedios omitidos o sobrescritos al retrasar el reloj 1 hora) y de una variación física simultánea de una hora completa en presión (`−1,0` a `−1,3 hPa`, caída barométrica meridiana) y temperatura (`+0,7` a `+1,8 °C`).
4. **Cinco ajustes estacionales efectivos de toda la red (`tablas/ajustes_estacionales_red.tsv`)**:
   - **Primavera 2019 (`08/10/2019`)**: adelanto `+1 h` (`+65 min`, `ΔID = 1`) entre `21:00` y `21:30` en `Estacion2`–`Estacion10` y a las `10:45→11:50` en `Estacion11` (~69 h después del cambio oficial del `06/10/2019`).
   - **Otoño 2020 (`23/03/2020`)**: retroceso enmascarado `−1 h` (`+5 min`, `ΔID = 13`) entre `11:50` y `13:40` en las 11 estaciones (~37–38 h después del cambio oficial del `22/03/2020`).
   - **Primavera 2020 (`02/10/2020` a `06/10/2020`)**: adelanto `+1 h` (`+65 min`, `ΔID = 1`) escalonado durante cuatro días: `Estacion9` (`02/10 05:45`), `Estacion8` (`02/10 23:00`), `Estacion3, 5, 6, 4, 1, 10, 7, 2` (`04/10` entre `02:50` y `19:55`) y `Estacion11` (`06/10 09:45`).
   - **Otoño 2021 (`29/03/2021`)**: retroceso `−1 h` (`−55 min`, `ΔID = 1`) entre `18:30` y `20:00` en las 11 estaciones (~44 h después del cambio oficial del `28/03/2021`).
   - **Primavera 2021 (`04/10/2021`)**: adelanto `+1 h` (`+65 min`, `ΔID = 1`) entre `18:20` y `18:55` en las 11 estaciones (~42–43 h después del cambio oficial del `03/10/2021`).

---

## 2. Metodología del contraste temporal exploratorio

- **Hipótesis evaluadas**: `H_UTC+2`, `H_UTC+3`, `H_UTC+4`, `H_UTC+5` (desplazamientos constantes `UTC = marca + k h`), `H_Asuncion` (reglas históricas oficiales de `America/Asuncion`) y `H_Efectiva` (definida exclusivamente a partir de las líneas de corte estructurales de los 22 bloques compensatorios y los 5 ajustes estacionales por estación, alternando `+4 h` en invierno y `+3 h` en verano sin ajuste empírico a la meteorología).
- **Criterios de soporte común, agregación, duplicados y exclusiones**:
  - **Criterio primario sin sesgo de fase**: comparación directa en las marcas exactas de hora en punto (`:00` UTC), sin interpolación temporal de ninguna serie. Se verificó analítica y empíricamente (`tablas/sensibilidad_agregacion_duplicados.tsv`, Figura 2f) que promediar con `resample('1h')` etiquetado a la izquierda (`[00m, +55m]`, centro físico en `+27,5 min`) desplaza artificialmente el óptimo aparente casi media hora hacia `+4 h`/`+5 h` (por ejemplo, en invierno de 2019 cambia el máximo de correlación de $\Delta P$ de `+4 h` [`r = 0,833` con media centrada] a `+5 h` [`r = 0,815` con media izquierda]).
  - **Soporte común estricto**: una observación horaria de FIUNA entra en la muestra común solo si posee marca UTC válida y retenida bajo **las seis hipótesis simultáneamente** y existe dato finito de referencia en los seis instantes UTC candidatos (`N = 218.712` estación-horas en niveles y `211.160` en diferencias frente a DINAC 2019–2021; `N = 131.172` en niveles y `123.718` en diferencias frente a ERA5 2019–2020).
  - **Duplicados y exclusiones**: ante marcas idénticas se retiene la primera aparición en el orden del archivo; la sensibilidad a promediar duplicados en `Estacion4` produce diferencias $\le 0,0001$ en RMSE y $r$ (`tablas/sensibilidad_agregacion_duplicados.tsv`). En los `2,61` millones de registros meteorológicos de `Estacion1`–`Estacion10` solo se detectó **un valor físicamente imposible**: `pres = 52.382,8 hPa` en `Estacion3` (`2019-05-05 10:50:00`, línea `8095`, `ID 8096`), documentado y excluido de los cálculos de presión.
  - **Magnitudes físicas**: para niveles de presión y temperatura se evalúan anomalías centradas por estación-bloque ($\text{RMSE}_{\text{anom}}$), eliminando el escalón barométrico medio por altitud y reducción al nivel del mar (`−10,4` a `−16,6 hPa` frente a DINAC SLP; `−4,7` a `+1,5 hPa` frente a ERA5 `sp`) y el sesgo medio urbano de temperatura (`+1,36 °C` frente a DINAC; `+1,77 °C` frente a ERA5), junto con diferencias horarias puras ($\Delta P_{1\text{h}}$, $\Delta T_{1\text{h}}$) e intervalos de confianza bootstrap por bloques diarios (`1.000` réplicas).

---

## 3. Resultados principales y capacidad de discriminación

### 3.1 Contraste global en soporte común (`tablas/contraste_global_hipotesis.tsv`)

| Referencia y período | Variable | `N` común | `H_UTC+2` | `H_UTC+3` | `H_UTC+4` | `H_UTC+5` | `H_Asuncion` | `H_Efectiva` |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| **ERA5 2019–2020** (celda cercana) | `pres` $\text{RMSE}_{\text{anom}}$ (hPa) | 131.172 | 1,0978 | 0,7422 | 0,6012 | 0,8173 | 0,5659 | **0,5643** |
| **ERA5 2019–2020** (celda cercana) | `dpres` RMSE (hPa/h) / $r$ | 123.718 | 0,5932 / 0,485 | 0,4679 / 0,681 | 0,4350 / 0,725 | 0,5182 / 0,608 | 0,4136 / 0,752 | **0,4130 / 0,752** |
| **ERA5 2019–2020** (celda cercana) | `temp` $\text{RMSE}_{\text{anom}}$ (°C) | 131.172 | 2,7407 | 2,1330 | 1,9061 | 2,1710 | 1,8520 | **1,8493** |
| **ERA5 2019–2020** (celda cercana) | `dtemp` RMSE (°C/h) / $r$ | 123.718 | 1,5222 / 0,418 | 1,3978 / 0,509 | 1,4178 / 0,495 | 1,4632 / 0,461 | 1,3346 / 0,552 | **1,3342 / 0,552** |
| **DINAC 2019–2020** (CSV original) | `temp` $\text{RMSE}_{\text{anom}}$ (°C) | 131.172 | 2,6721 | 1,9253 | 1,6105 | 2,0513 | 1,5927 | **1,5875** |
| **DINAC 2019–2020** (CSV original) | `dpres` RMSE (hPa/h) / $r$ | 123.718 | 1,0376 / 0,216 | 0,9251 / 0,397 | 0,8694 / 0,479 | 0,9614 / 0,339 | 0,8640 / 0,487 | **0,8636 / 0,487** |
| **DINAC 2019–2021** (completo) | `dpres` RMSE (hPa/h) / $r$ | 211.160 | 1,2576 / 0,177 | 1,1714 / 0,318 | 1,1314 / 0,380 | 1,1932 / 0,282 | 1,1235 / 0,392 | **1,1235 / 0,392** |
| **DINAC 2019–2021** (completo) | `pres` $\text{RMSE}_{\text{anom}}$ (hPa) | 218.712 | 1,3941 | 1,0786 | **0,9227** | 1,0486 | 0,9289 | 0,9272 |
| **DINAC 2019–2021** (completo) | `temp` $\text{RMSE}_{\text{anom}}$ (°C) | 218.712 | 2,7507 | 2,0048 | **1,6580** | 2,0509 | 1,6653 | 1,6614 |

La interpolación espacial bilineal de ERA5 (`ERA5_2019_2020_bilineal_espacial`) y la serie observacional pura de DINAC sin relleno de modelo (`DINAC_2019_2020_sin_modelo`) reproducen exactamente el mismo ordenamiento de hipótesis (`tablas/contraste_global_hipotesis.tsv`).

### 3.2 Foco en marzo–abril de 2020, octubre de 2020 y ventanas de divergencia (`tablas/contraste_ventanas_cambio.tsv`)

- **Bloques compensatorios (`08/03/2020` y `14/03/2021`, `03:00–04:55`)**: sin restar 60 minutos (`H_Asuncion` / `H_UTC+3`), la correlación con DINAC se invierte de signo (`r = −0,527` en presión y `−0,825` en temperatura el `08/03/2020`; `r = −0,978` en presión y `−0,926` en temperatura el `14/03/2021`). Al aplicar `-60 min` (`H_Efectiva`), la correlación pasa a `+0,527`/`+0,825` en 2020 y `+0,978`/`+0,926` en 2021, reduciendo el RMSE de $\Delta T$ de `1,36` a `0,51 °C/h` (Figura 4a y Figura 5a).
- **Marzo–abril de 2020 (`2020-03-09..04-30`)**:
  - En los 14 días previos al `22/03/2020` domina `+3 h`.
  - Durante las **37 horas de divergencia** entre la medianoche oficial (`22/03 00:00`) y el salto enmascarado real (`23/03 ~13:00`), la red permanece en **`+3 h`**: frente a ERA5, `H_Efectiva` obtiene `RMSE_pres = 0,2475 hPa` (`r = 0,985`) y `RMSE_dpres = 0,2110 hPa/h` (`r = 0,893`), frente a `0,4121 hPa` y `0,3107 hPa/h` (`r = 0,770`) de `H_Asuncion` (Figura 4b).
  - Inmediatamente después del salto `ΔID = 13` del `23/03/2020` (`23/03 14:00` a `06/04` y todo abril de 2020), las 10 estaciones pasan de modo unánime a **`+4 h`** (`RMSE_pres` ERA5 en abril: `+3 h = 0,736 hPa` vs. `+4 h = 0,429 hPa`, `r = 0,993`).
- **Octubre de 2020 (`02/10` a `06/10`)**: el día `03/10/2020`, `Estacion8` y `Estacion9` (que adelantaron su reloj el `02/10`) ya operan en **`+3 h`** (`RMSE_dtemp = 0,681 °C/h`, `r = 0,844` con `H_Efectiva` vs. `0,843 °C/h`, `r = 0,748` con `H_Asuncion`; ERA5 `RMSE_dtemp = 1,089` vs. `1,215 °C/h`), mientras que `Estacion1`–`Estacion7` y `Estacion10` permanecen en **`+4 h`** hasta sus respectivos saltos del `04/10` (Figura 4c).
- **Ventanas de primavera 2019 (`69 h`, `06–08/10/2019`) y primavera 2021 (`42 h`, `03–04/10/2021`)**: `H_Efectiva` reduce el error respecto de `H_Asuncion` de `0,588` a `0,333 hPa` (ERA5 `pres`) y de `2,455` a `1,738 °C` (DINAC `temp`) en octubre de 2019, y de `1,585` a `0,997 °C` en octubre de 2021 (Figura 5).

### 3.3 Descubrimiento clave sobre discriminabilidad: deriva progresiva de los relojes RTC autónomos (`tablas/deriva_subhoraria_5min.tsv`)

Aprovechando la cadencia de 5 minutos de FIUNA sin interpolación, el barrido exacto cada `5 min` entre estaciones (correlaciones barométricas internas $r = 0,93\text{–}0,97$) y frente a ERA5/DINAC demuestra que, además de los escalones discretos de `±60 min`, **los relojes de tiempo real (RTC) de las estaciones acumularon un atraso continuo y diferencial a lo largo de 2019–2021** porque los ajustes estacionales modificaron la hora entera sin resincronizar el minutero:

- `Estacion10` (Botánico) mantuvo el cristal más estable (`~3–4 min/año` de atraso: `+10 min` sobre el huso nominal en 2019 a `+20 min` a fines de 2021).
- `Estacion1`, `Estacion2`, `Estacion7` y `Estacion8` acumularon derivas intermedias (`~10–12 min/año`, alcanzando `+30` a `+40 min` de atraso adicional a fines de 2021).
- `Estacion4` y `Estacion5` acumularon la mayor deriva (`~18 min/año`), pasando de `+15 min` sobre el huso nominal frente a ERA5 en 2019 a **`+45–55 min` de atraso sobre el huso nominal en el segundo semestre de 2021** (Figura 3b).

**Implicación directa sobre la discriminabilidad de desplazamientos de 1 hora**:
1. Cuando el atraso acumulado del RTC supera `+30 minutos` (como ocurre en varias estaciones durante 2021), el instante físico de una marca de verano nominalmente en `UTC−3` (`+3 h + 45 min = +3 h 45 min`) queda aritméticamente más próximo a `+4 h` que a `+3 h`. Esto explica por qué en el agregado 2019–2021 frente a DINAC el desplazamiento constante `H_UTC+4` iguala o mejora levemente por unos milésimos a `H_Efectiva` en niveles de 2021, **sin que ello signifique que la red haya permanecido en `UTC−4`** (pues los saltos de `+65 min` y `−55 min` existen físicamente en los CSV y `Estacion10` permanece en `+3 h 20 min`).
2. Este resultado demuestra empíricamente por qué **maximizar ciegamente la correlación o minimizar el RMSE entre husos horarios enteros no identifica por sí solo el régimen del reloj** si coexisten deriva de cuarzo subhoraria, serrucho `QFF/QNH` en la referencia (`~0,8 hPa` cada 3 h en DINAC) o desfases térmicos radiativos/urbanos entre garita meteorológica de aeropuerto y carcasa plástica IP65 urbana.

---

## 4. Síntesis de evidencia favorable y contraria por hipótesis

| Hipótesis | Evidencia favorable | Evidencia contraria decisiva |
|---|---|---|
| **`H_UTC+2`** | Alinea exclusivamente los `528` registros dentro de los 22 bloques compensatorios (`08/03/2020` y `14/03/2021`, `03:00–04:55`), donde el reloj estaba adelantado `+1 h` adicional sobre `UTC−3`. | Desfasada entre `1` y `2,8 horas` en el `99,98 %` restante de la serie (`RMSE_temp = 2,74 °C` vs. `1,85 °C` en ERA5; `RMSE_pres = 1,10 hPa` vs. `0,56 hPa`). |
| **`H_UTC+3`** | Captura adecuadamente los semestres estivales (`oct–mar`) en 2019–2020 (`RMSE_pres` ERA5 `= 0,56 hPa` tras octubre 2019) y las ventanas previas a los retrocesos diferidos de marzo. | Falla sistemáticamente en los tres inviernos (`abr–sep` 2019, 2020 y 2021), con degradación de `+0,30` a `+0,45 hPa` en presión y `+0,6` a `+0,9 °C` en temperatura, e ignora los 22 bloques compensatorios. |
| **`H_UTC+4`** | Captura los tres semestres invernales (`abr–sep`) y, en el verano de 2021, se beneficia accidentalmente del atraso acumulado (`+35` a `+55 min`) de los relojes RTC más lentos (`Estacion3–6, 9`). | Falla en los veranos de 2019–2020 y 2020–2021 antes de que la deriva supere 30 min (`p < 0,001` frente a `H_Efectiva` en ERA5 y DINAC 2019–2020), contradice los tres adelantos explícitos de octubre (`+65 min`, `ΔID = 1`) y falla en `Estacion10` (reloj estable). |
| **`H_UTC+5`** | En estaciones con fuerte atraso RTC acumulado en invierno de 2021 (`Estacion4, 5`, en torno a `+4 h 45 min`), reduce localmente el error respecto de `+4 h`. | Incompatible con toda la serie 2019–2020 y con todos los semestres estivales (`RMSE_pres` ERA5 `= 0,82 hPa`, `RMSE_temp = 2,17 °C`); carece de sustento civil o instrumental como huso base. |
| **`H_Asuncion`** | Captura la alternancia estacional general `UTC−4` / `UTC−3` fuera de las semanas de transición (`r = 0,994` con ERA5 `pres`). | 1) Descarta **627 registros** válidos en horas inexistentes/ambiguas artificiales; 2) aplica los 5 cambios estacionales entre **37 y 69 horas antes** de que ocurrieran realmente en los nodos (y sin respetar el escalonamiento del `02–06/10/2020`); 3) deja invertidos en fase los **528 registros** de los 22 bloques compensatorios (`08/03/2020` y `14/03/2021`); 4) descarta por falsa colisión la hora repetida del retroceso real del `29/03/2021`. |
| **`H_Efectiva`** | 1) Determinada exclusivamente por discontinuidades estructurales internas (`d_min`, `ΔID`) verificables línea por línea; 2) **cero pérdidas artificiales** de localización y preservación biyectiva del retroceso del `29/03/2021` y de los `528` registros compensatorios; 3) mejor desempeño global en **las cuatro métricas frente a ERA5 (2019–2020)** y en **2019–2020 frente a DINAC**, así como en las ventanas de divergencia estacional. | Como corrige únicamente escalones enteros de `±60 min`, **no corrige la deriva continua subhoraria de los cristales RTC** (`+15` a `+55 min` hacia fines de 2021), por lo que en la segunda mitad de 2021 persiste un desfase subhorario residual heterogéneo entre estaciones. |

---

## 5. Incertidumbres que permanecen sin resolver

1. **Deriva subhoraria exacta de cada RTC y de `Estacion11`**: aunque la comparación barométrica interna a 5 minutos fija con alta precisión ($\pm 5\text{ min}$) el desfase relativo entre `Estacion1`–`Estacion10`, el atraso absoluto respecto de UTC tiene una incertidumbre de `~5–10 min` debido a la resolución horaria de ERA5/DINAC y a la heterogeneidad `SYNOP/METAR`. En **`Estacion11` (Chaco'i)**, la ausencia total de canales crudos de temperatura y presión impide medir directamente la deriva continua de su cristal RTC entre los saltos enteros de hora.
2. **Mecanismo interno de los 12 `ID` ausentes el `23/03/2020`**: la evidencia empírica demuestra que entre `marca_previa` y `marca_nueva` transcurrieron `65 minutos` físicos (`ΔID = 13`, cambio barométrico y térmico de 1 hora y transición `+3 h → +4 h` en las 11 estaciones), pero los CSV por sí solos no permiten distinguir si las 12 lecturas intermedias fueron sobrescritas en la base de datos al retrasar el reloj o no llegaron a almacenarse durante una intervención en la pasarela/servidor.
3. **Instante exacto de muestreo frente a estampado dentro del ciclo de 5 minutos**: no existe reloj de recepción independiente en los CSV crudos ni bitácora de firmware que documente si los ajustes estacionales diferidos (`lunes/martes` posteriores al cambio oficial) se aplicaron manualmente nodo por nodo o mediante sincronización remota por lotes.
4. **Composición exacta de banderas de Meteostat en 2021**: el archivo de banderas `2021` de la estación `86218` no se encuentra en la caché local `/home/dbaez/.meteostat/cache`; su proporción de relleno por modelo (`flag E`) se infiere baja (`~1–2 %`) por continuidad con 2019–2020, pero no está verificada fila por fila sin realizar descargas externas.

---

## 6. Reproducción y estructura del expediente

Ejecutar en `cluster` con `/home/dbaez/env/miniconda3/envs/env_asu/bin/python`:

```bash
cd /home/dbaez/investigacion_tesis/CARACTERIZACION_DATOS/FIUNA/CODEX/REFERENCIA_TEMPORAL
/home/dbaez/env/miniconda3/envs/env_asu/bin/python -B auditar_procedencia_y_relojes.py
/home/dbaez/env/miniconda3/envs/env_asu/bin/python -B evaluar_hipotesis_temporales.py
/home/dbaez/env/miniconda3/envs/env_asu/bin/python -B graficar_referencia_temporal.py
/home/dbaez/env/miniconda3/envs/env_asu/bin/python -B verificar_referencia_temporal.py
sha256sum -c SHA256SUMS.txt
```

- **Código**: `auditar_procedencia_y_relojes.py`, `evaluar_hipotesis_temporales.py`, `graficar_referencia_temporal.py`, `verificar_referencia_temporal.py`.
- **Tablas (`tablas/`, 15 archivos TSV)**: `insumos_fuentes.tsv`, `procedencia_meteostat.tsv`, `meteostat_banderas_fuente.tsv`, `meteostat_estructura_horaria.tsv`, `bloques_compensatorios_22.tsv`, `ajustes_estacionales_red.tsv`, `perdidas_localizacion_asuncion.tsv`, `altitud_barometrica_estaciones.tsv`, `contraste_global_hipotesis.tsv`, `contraste_por_estacion_regimen.tsv`, `contraste_mensual_red.tsv`, `contraste_ventanas_cambio.tsv`, `deriva_subhoraria_5min.tsv`, `sensibilidad_agregacion_duplicados.tsv`, `series_ejemplos_alineadas.tsv`.
- **Figuras (`figuras/`, 5 PDF vectoriales)**: `01_procedencia_y_serrucho_dinac.pdf` a `05_ventanas_divergencia_asuncion_vs_efectiva.pdf`.
- **Verificación**: `VERIFICACION.txt` y `SHA256SUMS.txt`. Ningún dato original ni producto publicado fue modificado.
