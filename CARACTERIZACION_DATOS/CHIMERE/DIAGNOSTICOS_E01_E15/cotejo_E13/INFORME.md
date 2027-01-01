# Cotejo de PM₂,₅ simulado (E13, 02/09–05/10/2020) con la red LME–FIUNA

Fecha: 28/12/2026. Solo lectura de las salidas de CHIMERE y WRF. No se corrió ninguna simulación ni se entrenó o ajustó ningún modelo.

E13 pertenece al período de prueba reservado de la partición 2A. Este cotejo abre las observaciones de PM₂,₅ de septiembre y comienzos de octubre de 2020, y conviene registrarlo si esas horas se usan luego como prueba del modelo predictivo.

## Resultado principal

- Núcleo urbano, episodio completo: medias de 12,6 (observada) y 11,8 µg/m³ (simulada), r = 0,17 y rho = 0,54. Sin el 02/10, r = 0,21 y el RMSE baja de 17,7 a 13,6.
- El máximo simulado del 02/10 (179 µg/m³ a las 16:00) no aparece en las estaciones, que a esa hora miden unos 17 µg/m³.
- Las estaciones sí tienen un máximo el 02/10, por la mañana (09:00–10:00), de 33 a 160 µg/m³ según la estación.
- El máximo observado del episodio en el núcleo es el 18/09 a las 05:00 (184 µg/m³, simulado 14).

## Operador y datos

- Celda más próxima (la distancia en grados y la geodésica dan la misma en las 11 estaciones), capa inferior.
- Valor horario simulado: media de los estados t y t+1 (ec. `eq:media_horaria_simulada`).
- Valor observado: media de la hora UTC con al menos 6 lecturas de 5 minutos.
- Núcleo urbano: mediana de las estaciones 2–10, con al menos 5, sobre pares observación–modelo.
- Primeras 24 h excluidas: horas del 03/09 00:00 al 04/10 23:00 UTC (768 h).
- Horas civiles en UTC−4. A partir del 04/10 04:00 UTC las columnas de hora local de las series pasan a UTC−3; las figuras de detalle usan UTC−4 en todo el intervalo.
- «Sin el 02/10» excluye el día civil. La variante que excluye el día UTC está en la tabla TSV.
- Las estaciones 2, 4, 5, 6 y 7 comparten celda, por lo que su serie simulada es idéntica.
- Control: el mismo código reproduce la fila publicada de E10 en el núcleo urbano (n = 384, sesgo −0,83, MAE 4,67, RMSE 7,51, r 0,5796, rho 0,2429).

## Cambio de régimen horario

En los archivos originales, cada estación pasa de UTC−4 a UTC−3 con un salto de +65 min en la marca escrita y la UTC continúa sin hueco:

- estación 9: 02/10 (05:45 → 06:50);
- estación 8: 02/10 (23:00 → 00:05 del 03/10);
- estaciones 1–7 y 10: 04/10, a distintas horas;
- Cerrito (11): 06/10, fuera de E13.

La comparación de temperatura con DINAC da, por estación, un desfase de 10–40 min antes y de 15–45 min después del cambio (la estación adelanta). La diferencia entre ambos es de unos 5 min, no de una hora, así que el cambio está bien aplicado. El desfase constante es menor que una hora y no se corrigió. En la ventana corta del 02 al 06/10 llega a 20–60 min, con pocos datos. Detalle en `salidas/control_reloj_temperatura.tsv`.

## 1. Estadísticos (µg/m³)

### Episodio completo
| Ámbito | n | Obs. | Sim. | Sesgo | MAE | RMSE | r | rho |
|---|---|---|---|---|---|---|---|---|
| nucleo_urbano | 768 | 12.6 | 11.8 | −0.8 | 8.1 | 17.7 | 0.17 | 0.54 |
| 1 Campus UNA | 768 | 23.3 | 10.4 | −12.9 | 16.3 | 33.1 | 0.14 | 0.58 |
| 2 Zona Multiplaza | 768 | 12.0 | 11.8 | −0.2 | 7.8 | 16.3 | 0.18 | 0.52 |
| 3 Acceso Sur | 768 | 15.9 | 9.4 | −6.5 | 10.2 | 18.7 | 0.12 | 0.37 |
| 4 Perón | 768 | 14.7 | 11.8 | −2.9 | 9.5 | 17.5 | 0.22 | 0.50 |
| 5 Villa Morra | 768 | 11.2 | 11.8 | 0.6 | 8.1 | 18.3 | 0.12 | 0.50 |
| 6 Barrio Jara | 768 | 24.3 | 11.8 | −12.6 | 16.3 | 32.9 | 0.18 | 0.51 |
| 7 San Roque | 768 | 12.6 | 11.8 | −0.9 | 8.8 | 20.0 | 0.17 | 0.54 |
| 8 Centro de Asunción | 768 | 17.8 | 10.8 | −7.0 | 12.6 | 25.7 | 0.10 | 0.42 |
| 9 Ñu Guasu | 768 | 6.5 | 10.2 | 3.8 | 6.5 | 14.7 | 0.19 | 0.64 |
| 10 Botánico | 768 | 9.1 | 11.2 | 2.1 | 7.6 | 23.2 | 0.08 | 0.64 |
| 11 Cerrito | 766 | 16.9 | 9.1 | −7.7 | 11.3 | 31.7 | 0.08 | 0.43 |

### Sin el 02/10
| Ámbito | n | Obs. | Sim. | Sesgo | MAE | RMSE | r | rho |
|---|---|---|---|---|---|---|---|---|
| nucleo_urbano | 744 | 12.1 | 10.3 | −1.8 | 7.1 | 13.6 | 0.21 | 0.52 |
| 1 Campus UNA | 744 | 22.8 | 9.2 | −13.5 | 15.5 | 31.8 | 0.25 | 0.57 |
| 2 Zona Multiplaza | 744 | 11.6 | 10.3 | −1.2 | 6.8 | 11.6 | 0.22 | 0.50 |
| 3 Acceso Sur | 744 | 15.5 | 8.4 | −7.1 | 9.6 | 17.1 | 0.11 | 0.34 |
| 4 Perón | 744 | 14.0 | 10.3 | −3.7 | 8.5 | 13.2 | 0.26 | 0.47 |
| 5 Villa Morra | 744 | 10.9 | 10.3 | −0.5 | 7.1 | 14.2 | 0.14 | 0.48 |
| 6 Barrio Jara | 744 | 23.2 | 10.3 | −12.9 | 15.1 | 30.8 | 0.21 | 0.48 |
| 7 San Roque | 744 | 12.2 | 10.3 | −1.8 | 7.7 | 16.5 | 0.24 | 0.52 |
| 8 Centro de Asunción | 744 | 17.2 | 9.5 | −7.7 | 11.6 | 23.9 | 0.08 | 0.40 |
| 9 Ñu Guasu | 744 | 6.3 | 8.8 | 2.5 | 5.3 | 7.5 | 0.32 | 0.63 |
| 10 Botánico | 744 | 8.9 | 9.4 | 0.5 | 6.1 | 18.6 | 0.18 | 0.63 |
| 11 Cerrito | 742 | 16.5 | 8.0 | −8.4 | 11.2 | 31.9 | 0.01 | 0.40 |

### Sensibilidad: exigir además 30 min de extensión dentro de la hora

La sección de verificación de la Metodología menciona este requisito, pero el código de la comparación anterior no lo aplica. En E10 no cambia ninguna cifra del núcleo. En E13 quita 137 horas del núcleo y 2 325 pares estación-hora (8 446 → 6 121). Conviene conciliar el texto con el código.

| Ámbito | Periodo | n | Obs. | Sim. | Sesgo | MAE | RMSE | r | rho |
|---|---|---|---|---|---|---|---|---|---|
| nucleo_urbano | completo | 631 | 13.1 | 11.8 | −1.3 | 8.6 | 19.1 | 0.16 | 0.53 |
| nucleo_urbano | sin_02_10_local | 607 | 12.6 | 10.1 | −2.5 | 7.3 | 14.5 | 0.20 | 0.50 |
| nucleo_urbano | sin_02_10_UTC | 607 | 12.6 | 10.0 | −2.5 | 7.3 | 14.4 | 0.20 | 0.50 |

## 2. Series

- Figura del episodio: `salidas/fig_serie_nucleo_E13.png` (y PDF). Datos: `salidas/serie_horaria_nucleo_E13.csv`.
- Figura del 01 al 04/10 por estación: `salidas/fig_detalle_01_04_oct_estaciones.png` (y PDF). Datos: `salidas/detalle_01_04_oct_por_estacion.csv`.
- Todas las horas y estaciones: `salidas/pares_horarios_estacion_E13.csv`.

La simulación termina en la hora del 04/10 23:00 UTC, y el detalle llega hasta allí.

![Serie del núcleo urbano](salidas/fig_serie_nucleo_E13.png)

![Detalle del 01 al 04/10](salidas/fig_detalle_01_04_oct_estaciones.png)

## 3. El 02/10

### Máximo del día civil en cada estación
| Est. | Nombre | Hora máx. obs. | Máx. horario obs. | Máx. 5 min | Sim. a esa hora | Hora máx. sim. | Máx. sim. |
|---|---|---|---|---|---|---|---|
| 1 | Campus UNA | 02/10 09:00 | 137.8 | 166.0 | 25.4 | 02/10 17:00 | 163.7 |
| 2 | Zona Multiplaza | 02/10 09:00 | 77.5 | 102.9 | 27.9 | 02/10 16:00 | 179.3 |
| 3 | Acceso Sur | 02/10 10:00 | 65.7 | 77.8 | 16.4 | 02/10 17:00 | 155.1 |
| 4 | Perón | 02/10 10:00 | 92.6 | 170.1 | 19.4 | 02/10 16:00 | 179.3 |
| 5 | Villa Morra | 02/10 09:00 | 65.4 | 82.7 | 27.9 | 02/10 16:00 | 179.3 |
| 6 | Barrio Jara | 02/10 09:00 | 160.3 | 197.1 | 27.9 | 02/10 16:00 | 179.3 |
| 7 | San Roque | 02/10 09:00 | 68.9 | 89.8 | 27.9 | 02/10 16:00 | 179.3 |
| 8 | Centro de Asunción | 02/10 10:00 | 77.1 | 112.8 | 14.1 | 02/10 17:00 | 177.9 |
| 9 | Ñu Guasu | 02/10 09:00 | 34.5 | 124.9 | 35.3 | 02/10 16:00 | 174.2 |
| 10 | Botánico | 02/10 09:00 | 33.3 | 37.7 | 44.6 | 02/10 15:00 | 181.4 |
| 11 | Cerrito | 02/10 10:00 | 57.4 | 67.8 | 70.2 | 02/10 19:00 | 79.2 |

### Entrada del viento sur

En DINAC (aeropuerto, datos de Meteostat) el viento pasa a 180° a las 16:00, se intensifica desde las 17:00–18:00 y la temperatura cae de 37 a 24 °C entre las 16:00 y las 21:00. La presión sube desde las 18:00. En WRF el giro pleno al sur llega a las 20:00.

| Hora local | T DINAC | Viento km/h | Dir. DINAC | Presión | PM obs. | n | PM sim. | Dir. WRF | WRF m/s | T WRF |
|---|---|---|---|---|---|---|---|---|---|---|
| 02/10 10:00 | 36.0 | 7.6 | 240 | 1008.0 | 65.7 | 9 | 19.4 | 273 | 4.2 | 39.7 |
| 02/10 11:00 | 38.0 | 11.2 | 270 | 1008.0 | 35.3 | 9 | 14.3 | 278 | 5.1 | 41.3 |
| 02/10 12:00 | 39.0 | 16.6 | 250 | 1007.0 | 19.7 | 9 | 17.4 | 280 | 5.7 | 42.2 |
| 02/10 13:00 | 39.0 | 16.6 | 250 | 1006.0 | 19.8 | 9 | 43.7 | 291 | 6.0 | 43.0 |
| 02/10 14:00 | 38.0 | 14.8 | 220 | 1006.0 | 19.8 | 9 | 103.5 | 308 | 5.4 | 43.4 |
| 02/10 15:00 | 38.0 | 14.8 | 220 | 1005.0 | 19.5 | 9 | 161.1 | 321 | 5.2 | 43.4 |
| 02/10 16:00 | 37.0 | 14.8 | 180 | 1005.0 | 17.0 | 9 | 179.3 | 306 | 4.2 | 42.9 |
| 02/10 17:00 | 34.0 | 20.5 | 190 | 1005.0 | 21.0 | 9 | 177.8 | 287 | 3.1 | 40.8 |
| 02/10 18:00 | 32.0 | 24.1 | 180 | 1006.0 | 15.0 | 9 | 140.9 | 262 | 2.0 | 38.5 |
| 02/10 19:00 | 30.0 | 27.7 | 200 | 1006.0 | 13.2 | 9 | 58.5 | 229 | 1.1 | 37.6 |
| 02/10 20:00 | 27.2 | 27.7 | 190 | 1006.6 | 11.2 | 9 | 11.2 | 190 | 6.4 | 35.3 |
| 02/10 21:00 | 24.0 | 27.7 | 200 | 1008.0 | 10.5 | 9 | 10.1 | 172 | 6.5 | 32.5 |
| 02/10 22:00 | 24.0 | 22.3 | 190 | 1008.0 | 10.8 | 9 | 12.0 | 164 | 6.6 | 31.2 |
| 02/10 23:00 | 24.0 | 22.3 | 190 | 1009.0 | 7.7 | 9 | 13.2 | 159 | 6.5 | 30.0 |
| 03/10 00:00 | 23.0 | 20.5 | 190 | 1009.0 | 6.0 | 9 | 14.0 | 168 | 6.7 | 27.9 |
| 03/10 01:00 | 21.0 | 27.7 | 210 | 1010.0 | 5.3 | 9 | 16.1 | 173 | 6.8 | 25.3 |
| 03/10 02:00 | 20.2 | 31.7 | 200 | 1011.1 | 6.2 | 9 | 16.4 | 176 | 6.5 | 24.0 |
| 03/10 03:00 | 20.0 | 35.3 | 200 | 1011.0 | 8.2 | 9 | 14.9 | 182 | 6.0 | 23.2 |
| 03/10 04:00 | 20.0 | 33.5 | 210 | 1011.0 | 8.9 | 9 | 12.7 | 188 | 6.2 | 22.0 |

Al entrar el sur, la mediana observada del núcleo no sube. Pasa de 17–21 µg/m³ (15:00–17:00) a 11 a las 20:00 y 5 a la 01:00. La excepción es la estación 8 (Centro), con valores de hasta unos 45 µg/m³ entre las 19:00 y las 23:00. Cerrito desciende de forma sostenida desde el mediodía.

### Por estación (medias de PM₂,₅ por bloque de 4 h; meteorología de la propia estación a las 17:00 y 22:00)
| Est. | Nombre | PM 12–16 | PM 16–20 | PM 20–00 | PM 00–04 | T 17h | T 22h | HR 17h | HR 22h | P 17h | P 22h |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Campus UNA | 26.7 | 24.1 | 15.0 | 12.2 | 31.9 | 23.4 | 48.7 | 78.8 | 991.3 | 995.3 |
| 2 | Zona Multiplaza | 19.3 | 15.6 | 9.8 | 7.8 | 31.9 | 23.1 | 48.5 | 80.6 | 989.1 | 992.8 |
| 3 | Acceso Sur | 20.0 | 21.3 | 14.3 | 8.1 | 32.0 | 22.9 | 51.1 | 89.2 | 988.7 | 992.5 |
| 4 | Perón | 23.8 | 20.8 | 12.4 | 7.4 | 32.1 | 23.1 | 51.4 | 87.8 | 993.1 | 997.3 |
| 5 | Villa Morra | 16.4 | 12.6 | 9.1 | 6.2 | 31.5 | 23.0 | 48.9 | 82.1 | 991.7 | 995.8 |
| 6 | Barrio Jara | 44.6 | 33.8 | 23.1 | 12.1 | 32.2 | 23.5 | 49.2 | 84.6 | 991.2 | 995.2 |
| 7 | San Roque | 21.0 | 16.1 | 8.7 | 5.2 | 32.5 | 23.7 | 47.4 | 74.9 | 991.9 | 996.0 |
| 8 | Centro de Asunción | 22.3 | 32.4 | 38.4 | 9.5 | 32.6 | 23.0 | 45.4 | 75.2 | 992.6 | 996.7 |
| 9 | Ñu Guasu | 11.7 | 7.7 | 4.6 | 3.6 | 32.7 | 24.1 | 49.7 | 85.0 | 994.6 | 998.6 |
| 10 | Botánico | 11.6 | 8.6 | 5.5 | 4.8 | 32.7 | 23.8 | 46.2 | 78.9 | 993.3 | 997.3 |
| 11 | Cerrito | 40.9 | 23.3 | 15.3 | 9.9 | — | — | — | — | — | — |

Cerrito no tiene sensores meteorológicos válidos.

## 4. Subidas discordantes (núcleo urbano)

Definición propia (el umbral es una elección): una serie «sube» si aumenta 5 µg/m³ o más respecto de la hora anterior. La otra «no sube» si aumenta menos de 5. Se marca aparte cuando además se mantiene o baja. Entre paréntesis va el cambio horario. La lista estricta se obtiene filtrando la columna `opuesto` de `salidas/horas_subidas_discordantes.tsv`, y `salidas/cambios_horarios_nucleo.csv` permite aplicar otro umbral.

### Sube la observación y no el modelo (38 horas)
- 03/09 20:00 · obs. 16.1 (+6.2) · sim. 6.5 (-0.8) · sentido opuesto o sin cambio
- 04/09 19:00 · obs. 17.8 (+6.4) · sim. 9.7 (-0.2) · sentido opuesto o sin cambio
- 04/09 21:00 · obs. 28.6 (+10.6) · sim. 9.0 (+0.4)
- 05/09 19:00 · obs. 27.5 (+5.6) · sim. 19.4 (+2.0)
- 08/09 19:00 · obs. 20.4 (+8.4) · sim. 11.7 (+0.6)
- 08/09 20:00 · obs. 27.9 (+7.5) · sim. 9.3 (-2.4) · sentido opuesto o sin cambio
- 08/09 23:00 · obs. 37.8 (+9.6) · sim. 9.3 (+1.6)
- 09/09 00:00 · obs. 49.0 (+11.2) · sim. 10.6 (+1.4)
- 09/09 18:00 · obs. 20.4 (+7.0) · sim. 16.4 (-10.7) · sentido opuesto o sin cambio
- 09/09 19:00 · obs. 25.5 (+5.1) · sim. 8.7 (-7.7) · sentido opuesto o sin cambio
- 11/09 23:00 · obs. 37.8 (+9.5) · sim. 14.3 (+0.2)
- 12/09 07:00 · obs. 26.8 (+8.1) · sim. 15.2 (+1.1)
- 12/09 08:00 · obs. 34.1 (+7.3) · sim. 14.8 (-0.4) · sentido opuesto o sin cambio
- 12/09 18:00 · obs. 42.4 (+11.9) · sim. 11.8 (+3.5)
- 12/09 21:00 · obs. 48.4 (+10.5) · sim. 13.0 (+0.8)
- 16/09 01:00 · obs. 24.8 (+11.0) · sim. 7.8 (-0.4) · sentido opuesto o sin cambio
- 16/09 04:00 · obs. 23.1 (+5.9) · sim. 7.2 (+1.3)
- 16/09 06:00 · obs. 16.8 (+5.3) · sim. 12.1 (+2.6)
- 16/09 17:00 · obs. 19.5 (+7.0) · sim. 6.3 (-1.3) · sentido opuesto o sin cambio
- 16/09 18:00 · obs. 40.5 (+20.9) · sim. 6.6 (+0.2)
- 16/09 23:00 · obs. 35.2 (+12.9) · sim. 6.8 (+0.4)
- 17/09 01:00 · obs. 77.6 (+39.7) · sim. 8.1 (+0.5)
- 17/09 22:00 · obs. 26.2 (+6.1) · sim. 7.7 (+0.0)
- 18/09 01:00 · obs. 35.8 (+7.1) · sim. 8.2 (+1.0)
- 18/09 02:00 · obs. 50.4 (+14.6) · sim. 9.6 (+1.4)
- 18/09 03:00 · obs. 70.0 (+19.7) · sim. 10.7 (+1.1)
- 18/09 04:00 · obs. 108.4 (+38.4) · sim. 12.0 (+1.3)
- 18/09 05:00 · obs. 184.1 (+75.6) · sim. 14.4 (+2.4)
- 18/09 19:00 · obs. 17.3 (+7.1) · sim. 12.5 (-12.7) · sentido opuesto o sin cambio
- 19/09 00:00 · obs. 21.5 (+6.2) · sim. 12.1 (+0.5)
- 22/09 18:00 · obs. 15.1 (+8.2) · sim. 11.1 (+1.3)
- 27/09 06:00 · obs. 32.9 (+11.2) · sim. 13.6 (+0.6)
- 27/09 07:00 · obs. 45.1 (+12.2) · sim. 15.2 (+1.6)
- 27/09 08:00 · obs. 61.4 (+16.3) · sim. 15.7 (+0.5)
- 01/10 06:00 · obs. 25.6 (+5.2) · sim. 20.4 (+0.7)
- 01/10 21:00 · obs. 19.0 (+5.1) · sim. 28.8 (-10.5) · sentido opuesto o sin cambio
- 02/10 08:00 · obs. 60.1 (+11.1) · sim. 38.5 (-9.0) · sentido opuesto o sin cambio
- 02/10 09:00 · obs. 68.1 (+7.9) · sim. 27.9 (-10.6) · sentido opuesto o sin cambio

### Sube el modelo y no la observación (22 horas)
- 09/09 06:00 · obs. 28.1 (-12.5) · sim. 17.6 (+6.2) · sentido opuesto o sin cambio
- 09/09 07:00 · obs. 20.9 (-7.1) · sim. 23.0 (+5.4) · sentido opuesto o sin cambio
- 09/09 16:00 · obs. 11.9 (-1.0) · sim. 27.0 (+7.8) · sentido opuesto o sin cambio
- 13/09 12:00 · obs. 20.7 (-1.7) · sim. 20.5 (+5.7) · sentido opuesto o sin cambio
- 18/09 13:00 · obs. 6.8 (-1.0) · sim. 30.1 (+7.6) · sentido opuesto o sin cambio
- 18/09 14:00 · obs. 6.0 (-0.9) · sim. 37.2 (+7.1) · sentido opuesto o sin cambio
- 22/09 08:00 · obs. 7.2 (-2.2) · sim. 18.7 (+5.2) · sentido opuesto o sin cambio
- 23/09 10:00 · obs. 2.8 (-0.4) · sim. 18.5 (+6.7) · sentido opuesto o sin cambio
- 23/09 11:00 · obs. 2.8 (0.0) · sim. 25.8 (+7.3) · sentido opuesto o sin cambio
- 26/09 14:00 · obs. 11.6 (+3.0) · sim. 23.1 (+6.8)
- 26/09 15:00 · obs. 13.7 (+2.1) · sim. 32.4 (+9.3)
- 27/09 10:00 · obs. 19.9 (-16.0) · sim. 22.0 (+5.1) · sentido opuesto o sin cambio
- 27/09 11:00 · obs. 12.6 (-7.3) · sim. 28.5 (+6.4) · sentido opuesto o sin cambio
- 01/10 05:00 · obs. 20.4 (+1.5) · sim. 19.6 (+5.3)
- 01/10 19:00 · obs. 9.0 (-1.5) · sim. 29.8 (+12.1) · sentido opuesto o sin cambio
- 01/10 20:00 · obs. 13.9 (+4.9) · sim. 39.2 (+9.4)
- 02/10 00:00 · obs. 21.8 (+4.4) · sim. 24.5 (+12.5)
- 02/10 01:00 · obs. 19.5 (-2.3) · sim. 34.1 (+9.6) · sentido opuesto o sin cambio
- 02/10 13:00 · obs. 19.8 (+0.0) · sim. 43.7 (+26.3)
- 02/10 14:00 · obs. 19.8 (+0.1) · sim. 103.5 (+59.8)
- 02/10 15:00 · obs. 19.5 (-0.4) · sim. 161.1 (+57.5) · sentido opuesto o sin cambio
- 02/10 16:00 · obs. 17.0 (-2.5) · sim. 179.3 (+18.3) · sentido opuesto o sin cambio

## Fuentes y código localizados

- Comparación de E10 usada como referencia: `/home/dbaez/investigacion_tesis/CARACTERIZACION_DATOS/CHIMERE/EVALUACION_WRF_CHIMERE/scripts/02_evaluar_chimere_E01_E10_y_202409.py` y su tabla `tablas/03_chimere_fiuna_E01_E10_resumen.tsv`.
- Existe además el reanálisis de E10 para el artículo (en `/tmp/pm25/`, no persistente), que usa otra red y arranca desde el inicio en frío. No se usó.
- Observaciones: `/home/dbaez/pm25_ml_experiment/02_data_intermediate/sensores_bajo_costo/fiuna_intermedio_propio_v1/`.
- Salidas de E13: `compute-0-0:/opt/apps/chimere/projects/paraguay_fire_2024/08_chimere_runs_2019_2020/`.
- Viento observado: `/home/dbaez/pm25_ml_experiment/03_data_curated/dinac_meteostat_asu_hourly.parquet`.
- WRF en Asunción: `/home/dbaez/entrega_meteo_E01_E15/E13/serie_horaria_asuncion.csv`.
