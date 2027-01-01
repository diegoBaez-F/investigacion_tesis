# Análisis tridimensional de los episodios E01–E15 (WRF–CHIMERE, 2019–2020)

## 1. Ubicación de las salidas originales y variables derivadas

- **Distribución en los nodos:**
  - En `cluster`: salidas meteorológicas de WRF (`06_wrf/WRF_EPISODIC_2019_2020/`) y químicas de CHIMERE (`08_chimere_runs_2019_2020/`) de **E08**, **E10** y **E12** (además de réplicas de `wrfout` de E09, E11 y E13). En E12 los archivos de `run/` y `rebuild/` para el 28–30/08/2020 tienen tamaño y suma criptográfica idénticos (24 h completas por día).
  - En `compute-0-0`: salidas de WRF y CHIMERE de **E01** a **E07**, **E09**, **E11**, **E13**, **E14** y **E15**.
  - **Ubicación específica de los `wrfout` de E14 y E15:** se encontraban en el nodo **`compute-0-0`**, almacenados físicamente en `/opt/data/chimere/paraguay_fire_2024/06_wrf/WRF_EPISODIC_2019_2020/E14_20201011_20201018/run/` y `/opt/data/chimere/paraguay_fire_2024/06_wrf/WRF_EPISODIC_2019_2020/E15_20201120_20201127/run/`, y enlazados simbólicamente desde `/opt/apps/chimere/projects/paraguay_fire_2024/06_wrf/WRF_EPISODIC_2019_2020/` en ese mismo nodo.
- **Separación de archivos entre E03 y E04:** el archivo diario de CHIMERE del `12/09/2019` (`2019091200_24_out.nc`, registros `12/09 01:00` a `13/09 00:00 UTC`) corresponde exclusivamente a **E04** y no se empalmó en **E03** (que conserva PM2,5 hasta `12/09 00:00 UTC`, último registro de `2019091100_24_out.nc`, y meteorología propia de `E03_20190906_20190913/run/` hasta `12/09 23:00 UTC`). En todos los episodios, el estado inicial `00:00 UTC` del primer día carece de registro en los archivos `*_out.nc` diarios (cuyo primer instante es `01:00 UTC`).
- **Derivación física a partir de las variables archivadas:**
  - *Altura sobre el terreno en WRF:* $z_s = (\Phi + \Phi_b)/g - z_{\text{terreno}}$ ($g = 9{,}81\text{ m s}^{-2}$), promediada entre interfaces consecutivas para obtener los 30 primeros niveles de masa $z_k = \tfrac{1}{2}(z_{s,k} + z_{s,k+1})$ (hasta $\sim 7\text{ km}$).
  - *Temperatura potencial y temperatura del aire:* $\theta = T_{\text{pert}} + 300\text{ K}$, presión total $p = P + P_b$ y $T = \theta (p / 10^5\text{ Pa})^{287{,}04/1004{,}5}$, combinada con la temperatura a $2\text{ m}$ para detectar capas contiguas con $\mathrm{d}T/\mathrm{d}z > 0$ y base $< 500\text{ m}$.
  - *Viento geográfico y velocidad vertical:* centrado de componentes escalonadas a los puntos de masa y rotación de la malla Lambert a coordenadas geográficas ($u = U\cos\alpha - V\sin\alpha$, $v = V\cos\alpha + U\sin\alpha$ en altura y a $10\text{ m}$); velocidad vertical $w_k = \tfrac{1}{2}(W_k + W_{k+1})$.
  - *Alturas de CHIMERE, niveles fijos y masa por tramos:* presiones de interfaz $p_{t,n} = a_n\cdot 10^5\text{ Pa} + b_n p_{\text{sup}}$ ($p_{t,0} = p_{\text{sup}}$) y de centro de capa interpoladas linealmente en $\ln p$ frente al perfil $(p, z)$ de WRF en cada celda y hora; interpolación lineal en altura a $500\text{ m}$, $1{,}5\text{ km}$ y $3\text{ km}$ sobre el terreno; e integración vertical exacta por solapamiento geométrico de las 15 capas de CHIMERE en $0\text{--}1\text{ km}$, $1\text{--}2{,}5\text{ km}$ y $2{,}5\text{--}4\text{ km}$ ($\text{mg m}^{-2}$).
  - *Hora civil:* conversión horaria desde UTC mediante la zona `America/Asuncion` (`UTC−4` en E01–E05, E11 y E12; `UTC−3` en E06–E10, E14 y E15; transición de `UTC−4` a `UTC−3` dentro de E13 el `04/10/2020` a las `04:00 UTC` $\to$ `01:00` local).

---

## 2. Tabla resumen de E01 a E15 sobre Asunción

Todas las horas de los máximos están expresadas en hora civil de `America/Asuncion` (`dd/mm HH:MM`, según el huso indicado en cada episodio). En la columna de giros al sur se indica el número total de cambios de componente norte a sur mantenidos $\ge 6\text{ h}$ y, entre paréntesis, cuántos cumplen simultáneamente el criterio de frente del sur en las 6 primeras horas ($P(t) > P(t-24\text{ h})$ y $T(t) < T(t-24\text{ h})$).

| Episodio | Huso local | Horas tot. (con PM2,5) | Horas inv. | Horas calma | Giros al sur $\ge 6\text{ h}$ (frentes) | PM2,5 máx. sup. ($\mu\text{g/m}^3$) y hora | Masa máx. 0–1 km ($\text{mg/m}^2$) y hora | Masa máx. 1–2,5 km ($\text{mg/m}^2$) y hora | Masa máx. 2,5–4 km ($\text{mg/m}^2$) y hora |
|---|---|---:|---:|---:|---:|---|---|---|---|
| **E01** | UTC−4 | 168 (167) | 122 | 2 | 2 (2) | 21,0 (`22/07 20:00`) | 7,2 (`22/07 21:00`) | 8,1 (`22/07 14:00`) | 8,7 (`24/07 23:00`) |
| **E02** | UTC−4 | 240 (239) | 165 | 1 | 0 (0) | 31,3 (`22/08 10:00`) | 23,3 (`25/08 19:00`) | 27,0 (`25/08 07:00`) | 47,5 (`26/08 04:00`) |
| **E03** | UTC−4 | 168 (144) | 112 | 5 | 1 (0) | 51,1 (`10/09 02:00`) | 53,2 (`10/09 01:00`) | 138,9 (`09/09 23:00`) | 116,3 (`11/09 01:00`) |
| **E04** | UTC−4 | 192 (191) | 97 | 19 | 2 (1) | 25,9 (`19/09 11:00`) | 24,3 (`16/09 06:00`) | 78,1 (`16/09 00:00`) | 82,3 (`16/09 00:00`) |
| **E05** | UTC−4 | 168 (167) | 106 | 18 | 3 (1) | 25,9 (`03/10 11:00`) | 21,7 (`01/10 20:00`) | 26,2 (`01/10 20:00`) | 27,6 (`30/09 06:00`) |
| **E06** | UTC−3 | 168 (167) | 100 | 2 | 4 (1) | 27,7 (`04/11 21:00`) | 22,3 (`04/11 20:00`) | 115,1 (`03/11 21:00`) | 61,6 (`03/11 21:00`) |
| **E07** | UTC−3 | 168 (167) | 54 | 13 | 3 (1) | 25,3 (`17/12 08:00`) | 6,2 (`17/12 08:00`) | 7,9 (`18/12 21:00`) | 7,7 (`20/12 13:00`) |
| **E08** | UTC−3 | 168 (167) | 73 | 21 | 2 (0) | 16,0 (`30/12 23:00`) | 5,2 (`01/01 11:00`) | 6,4 (`01/01 18:00`) | 14,0 (`31/12 14:00`) |
| **E09** | UTC−3 | 168 (167) | 72 | 22 | 3 (0) | 15,5 (`08/02 00:00`) | 6,0 (`07/02 21:00`) | 10,6 (`09/02 07:00`) | 18,6 (`09/02 03:00`) |
| **E10** | UTC−3 | 408 (407) | 227 | 37 | 7 (1) | 139,9 (`05/03 19:00`) | 113,1 (`05/03 19:00`) | 137,1 (`05/03 19:00`) | 65,3 (`05/03 20:00`) |
| **E11** | UTC−4 | 168 (167) | 112 | 17 | 2 (0) | 44,1 (`30/07 12:00`) | 18,7 (`30/07 12:00`) | 9,1 (`28/07 04:00`) | 10,6 (`28/07 02:00`) |
| **E12** | UTC−4 | 168 (167) | 102 | 2 | 1 (1) | 565,2 (`30/08 14:00`) | 536,2 (`30/08 15:00`) | 143,8 (`30/08 08:00`) | 66,3 (`30/08 09:00`) |
| **E13** | UTC−4 → UTC−3 | 792 (791) | 452 | 67 | 7 (2) | 180,5 (`02/10 16:00`*) | 187,7 (`02/10 16:00`*) | 189,7 (`02/10 16:00`*) | 124,8 (`02/10 20:00`*) |
| **E14** | UTC−3 | 168 (167) | 97 | 21 | 4 (1) | 31,4 (`15/10 12:00`) | 15,3 (`12/10 19:00`) | 16,4 (`14/10 12:00`) | 30,5 (`14/10 12:00`) |
| **E15** | UTC−3 | 168 (167) | 92 | 10 | 3 (0) | 32,3 (`23/11 00:00`) | 15,5 (`23/11 00:00`) | 11,6 (`24/11 20:00`) | 20,8 (`26/11 18:00`) |

*\*Nota sobre E13:* los cuatro máximos del `02/10/2020` ocurren antes del cambio oficial de hora del `04/10/2020`, por lo que corresponden a `UTC−4`. Valores con dos decimales en `salidas/resumen_E01_E15.tsv`.

---

## 3. Registro completo de giros al sur de 6 horas o más sobre Asunción (44 eventos)

Para cada giro de componente norte ($v_{10} < 0$) a sur ($v_{10} > 0$) mantenido al menos 6 horas consecutivas se consignan las horas locales de inicio y fin (acotadas al cierre del episodio cuando el flujo del sur continúa al concluir la ventana), la duración en horas, el cumplimiento del criterio de frente del sur, la cantidad de horas dentro de las 6 primeras que satisfacen simultáneamente mayor presión y menor temperatura que 24 h antes, y los intervalos de $\Delta P_{24\text{h}} = P(t) - P(t-24\text{ h})$ y $\Delta T_{24\text{h}} = T_2(t) - T_2(t-24\text{ h})$ en esas 6 primeras horas. Cuando el giro comienza dentro de las primeras 24 h del episodio (sin día previo simulado en ese episodio), se indica como no evaluable frente a $-24\text{ h}$ y se anota la variación interna entre la primera y la sexta hora del giro.

| Ep. | Huso | Inicio local | Fin local | Dur. (h) | Frente del sur | Horas P y T (de 6) | $\Delta P_{24\text{h}}$ en las 6 primeras h (hPa) | $\Delta T_{24\text{h}}$ en las 6 primeras h (°C) |
|---|---|---|---|---:|---|---:|---|---|
| **E01** | UTC−4 | 22/07 18:00 | 23/07 11:00 | 18 | Sí | 6/6 | +4,1 a +5,1 | −2,8 a −0,8 |
| **E01** | UTC−4 | 23/07 14:00 | 25/07 19:00 | 54 | Sí | 6/6 | +7,4 a +8,8 | −12,1 a −7,4 |
| **E03** | UTC−4 | 09/09 20:00 | 12/09 19:00 | 72 | No | 5/6 | −0,5 a +0,8 | −5,7 a −4,3 |
| **E04** | UTC−4 | 16/09 17:00 | 18/09 16:00 | 48 | Sí | 6/6 | +3,0 a +6,9 | −9,0 a −1,2 |
| **E04** | UTC−4 | 19/09 13:00 | 19/09 19:00 | 7 | No | 0/6 | −6,2 a −3,9 | +0,5 a +2,4 |
| **E05** | UTC−4 | 27/09 16:00 | 27/09 22:00 | 7 | No (sin −24 h compl.) | — | Sin −24 h en 4/6 h (2 h: −5,2 a −5,0; int. 6 h: +0,4) | Sin −24 h en 4/6 h (2 h: +5,6 a +9,4; int. 6 h: −6,7) |
| **E05** | UTC−4 | 28/09 18:00 | 29/09 01:00 | 8 | No | 0/6 | −2,4 a −1,1 | +1,6 a +3,8 |
| **E05** | UTC−4 | 02/10 03:00 | 03/10 13:00 | 35 | Sí | 6/6 | +3,4 a +5,0 | −9,6 a −3,2 |
| **E06** | UTC−3 | 31/10 02:00 | 31/10 14:00 | 13 | No | 0/6 | +3,3 a +4,0 | +0,2 a +3,7 |
| **E06** | UTC−3 | 31/10 17:00 | 01/11 01:00 | 9 | Sí | 6/6 | +1,2 a +2,1 | −2,2 a −0,4 |
| **E06** | UTC−3 | 02/11 22:00 | 03/11 23:00 | 26 | No | 0/6 | −1,9 a −1,3 | −4,8 a −2,0 |
| **E06** | UTC−3 | 04/11 22:00 | 05/11 20:00 | 23 | No | 0/6 | −2,1 a +1,8 | +0,9 a +4,5 |
| **E07** | UTC−3 | 17/12 07:00 | 18/12 04:00 | 22 | No (sin −24 h) | — | Sin día previo (int. 6 h: −0,4) | Sin día previo (int. 6 h: +9,9) |
| **E07** | UTC−3 | 18/12 17:00 | 18/12 22:00 | 6 | No | 0/6 | −2,2 a −1,5 | +2,1 a +2,8 |
| **E07** | UTC−3 | 21/12 08:00 | 23/12 20:00 | 61 | Sí | 6/6 | +3,1 a +6,4 | −13,9 a −5,2 |
| **E08** | UTC−3 | 31/12 04:00 | 01/01 00:00 | 21 | No | 0/6 | −1,4 a −1,1 | −1,2 a +1,9 |
| **E08** | UTC−3 | 01/01 23:00 | 03/01 20:00 | 46 | No | 1/6 | −0,7 a +0,5 | −2,5 a −0,9 |
| **E09** | UTC−3 | 07/02 16:00 | 08/02 01:00 | 10 | No | 3/6 | −0,5 a +0,6 | −2,5 a +1,1 |
| **E09** | UTC−3 | 09/02 14:00 | 09/02 19:00 | 6 | No | 4/6 | +0,3 a +5,0 | −6,0 a +6,5 |
| **E09** | UTC−3 | 09/02 21:00 | 11/02 20:00 | 48 | No | 3/6 | +2,6 a +3,6 | −0,8 a +1,3 |
| **E10** | UTC−3 | 03/03 14:00 | 03/03 23:00 | 10 | No | 0/6 | −1,5 a −1,3 | +0,6 a +1,1 |
| **E10** | UTC−3 | 04/03 13:00 | 04/03 22:00 | 10 | No | 0/6 | −0,8 a −0,3 | +0,8 a +1,5 |
| **E10** | UTC−3 | 05/03 13:00 | 06/03 03:00 | 15 | No | 0/6 | −0,4 a 0,0 | +1,3 a +1,8 |
| **E10** | UTC−3 | 06/03 14:00 | 07/03 01:00 | 12 | No | 0/6 | −2,3 a −1,8 | +0,2 a +0,6 |
| **E10** | UTC−3 | 15/03 16:00 | 16/03 08:00 | 17 | No | 0/6 | −0,7 a 0,0 | −2,8 a −0,9 |
| **E10** | UTC−3 | 16/03 11:00 | 16/03 22:00 | 12 | No | 3/6 | −0,5 a +0,6 | −7,8 a −4,6 |
| **E10** | UTC−3 | 18/03 12:00 | 18/03 20:00 | 9 | Sí | 6/6 | +0,3 a +1,2 | −4,8 a −2,2 |
| **E11** | UTC−4 | 27/07 19:00 | 30/07 10:00 | 64 | No (sin −24 h compl.) | — | Sin −24 h en 1/6 h (5 h: −5,3 a −2,5; int. 6 h: +1,9) | Sin −24 h en 1/6 h (5 h: +5,2 a +9,5; int. 6 h: −7,4) |
| **E11** | UTC−4 | 30/07 13:00 | 31/07 01:00 | 13 | No | 0/6 | −4,2 a −3,8 | +2,9 a +5,8 |
| **E12** | UTC−4 | 29/08 23:00 | 30/08 19:00 | 21 | Sí | 6/6 | +0,3 a +3,5 | −2,7 a −0,4 |
| **E13** | UTC−4 | 05/09 22:00 | 09/09 15:00 | 90 | No | 0/6 | −3,4 a −1,7 | +2,9 a +4,0 |
| **E13** | UTC−4 | 09/09 18:00 | 10/09 12:00 | 19 | No | 0/6 | −0,1 a +2,0 | +5,5 a +7,3 |
| **E13** | UTC−4 | 12/09 18:00 | 12/09 23:00 | 6 | Sí | 6/6 | +1,5 a +1,9 | −1,5 a −0,4 |
| **E13** | UTC−4 | 13/09 20:00 | 17/09 09:00 | 86 | Sí | 6/6 | +3,7 a +6,8 | −4,5 a −1,1 |
| **E13** | UTC−4 | 19/09 07:00 | 22/09 16:00 | 82 | No | 0/6 | −0,9 a +0,5 | +3,5 a +4,9 |
| **E13** | UTC−4 | 27/09 08:00 | 29/09 04:00 | 45 | No | 5/6 | −0,7 a +3,4 | −7,7 a −2,4 |
| **E13** | UTC−4 → UTC−3 | 02/10 19:00 | 04/10 20:00 | 49 | No | 5/6 | +3,4 a +5,5 | −4,9 a +0,9 |
| **E14** | UTC−3 | 11/10 14:00 | 14/10 08:00 | 67 | No (sin −24 h) | — | Sin día previo (int. 6 h: −1,1) | Sin día previo (int. 6 h: −1,4) |
| **E14** | UTC−3 | 14/10 12:00 | 14/10 17:00 | 6 | No | 2/6 | −1,6 a +0,7 | −7,6 a −2,5 |
| **E14** | UTC−3 | 14/10 19:00 | 15/10 00:00 | 6 | Sí | 6/6 | +3,1 a +4,8 | −8,1 a −3,0 |
| **E14** | UTC−3 | 15/10 11:00 | 16/10 08:00 | 22 | No | 4/6 | +5,0 a +8,7 | −8,8 a +0,9 |
| **E15** | UTC−3 | 21/11 13:00 | 22/11 08:00 | 20 | No | 0/6 | −1,7 a −0,7 | +2,9 a +3,4 |
| **E15** | UTC−3 | 22/11 11:00 | 23/11 06:00 | 20 | No | 0/6 | +1,5 a +1,8 | +1,4 a +2,2 |
| **E15** | UTC−3 | 26/11 07:00 | 26/11 20:00 | 14 | No | 5/6 | −0,6 a +3,1 | −11,6 a +0,5 |

*Nota:* en **E02** no se registró ningún paso de norte a sur de 6 h o más sobre Asunción (el episodio inicia ya con viento del sur y los cambios posteriores de norte a sur duran menos de 6 h).

---

## 4. Descripción de los campos tridimensionales simulados

1. **Concentraciones máximas en superficie y reparto vertical de masa sobre Asunción.** En once de los quince episodios (E01, E02, E03, E04, E05, E06, E07, E08, E09, E14 y E15), el máximo superficial de PM2,5 se mantiene entre 15,5 y 51,1 µg/m³ (E11 alcanza 44,1 µg/m³), mientras que tres episodios superan los 100 µg/m³: E10 (139,9 µg/m³ el 05/03 a las 19:00), E13 (180,5 µg/m³ el 02/10 a las 16:00) y E12 (565,2 µg/m³ el 30/08 a las 14:00). En los tramos de columna, la masa máxima por encima de 1 km supera a la del tramo 0–1 km en doce episodios (E01, E02, E03, E04, E05, E06, E07, E08, E09, E10, E13 y E14); destacan capas elevadas en 1–2,5 km y 2,5–4 km en E03 (138,9 y 116,3 mg/m²), E04 (78,1 y 82,3 mg/m²), E06 (115,1 y 61,6 mg/m²), E10 (137,1 y 65,3 mg/m²), E12 (143,8 y 66,3 mg/m²) y E13 (189,7 y 124,8 mg/m²). Solo en E11, E12 y E15 (para 1–2,5 km) la masa máxima de 0–1 km excede la de los tramos superiores, alcanzando en E12 536,2 mg/m² entre 0 y 1 km. En términos de medias temporales del episodio sobre Asunción, la masa media en 1–2,5 km o en 2,5–4 km supera a la de 0–1 km en trece episodios, con las únicas excepciones de E07 (2,7 mg/m² en 0–1 km frente a 2,4 y 2,2 mg/m² arriba), E11 (4,8 frente a 4,5 y 4,0 mg/m²) y E12 (24,1 frente a 17,7 y 11,4 mg/m²).

2. **Desfase o simultaneidad entre tramos verticales.** En E10 (05/03 19:00–20:00) y E13 (02/10 16:00–20:00) los máximos de superficie y de los tres tramos columnares ocurren dentro de una misma ventana de 1 a 4 horas. En cambio, en E02, E04, E05, E06, E08, E09, E11, E14 y E15 los máximos en altura (1–2,5 km o 2,5–4 km) y los máximos superficiales ocurren en días distintos: por ejemplo, en E04 las masas máximas de 1–2,5 km y 2,5–4 km aparecen el 16/09 a las 00:00 y el máximo superficial el 19/09 a las 11:00; en E06 los máximos sobre 1 km ocurren el 03/11 a las 21:00 (115,1 y 61,6 mg/m²) y el superficial 24 h después (27,7 µg/m³); en E14 los máximos sobre 1 km se registran el 14/10 a las 12:00 y el superficial el 15/10 a las 12:00. En E12 los picos de 1–2,5 km (08:00) y 2,5–4 km (09:00) anteceden en 5 a 7 horas a los máximos de superficie (14:00) y de 0–1 km (15:00) del mismo día 30/08.

3. **Inversiones térmicas bajo 500 m y calmas a 10 m.** En los episodios de julio a septiembre (E01, E02, E03, E05, E11 y E12), Asunción registra inversión térmica con base bajo 500 m entre el 60 % y el 73 % de las horas (102 a 165 h; 452 de 792 h, 57 %, en E13), con intensidades máximas entre 7,1 °C (E05) y 12,5 °C (E13, el 03/10 a las 06:00, base a 436 m y espesor de 588 m; 11,4 °C en E01 el 24/07 a las 04:00). En los episodios estivales de diciembre a febrero (E07, E08 y E09), la frecuencia desciende al 32 %–43 % de las horas (54 a 73 h) y las intensidades máximas sobre Asunción se sitúan entre 1,7 °C (E09) y 4,0 °C (E08). En las figuras altura–tiempo sobre Asunción, las barras de inversión se inician habitualmente entre las 18:00 y las 21:00 locales cerca del suelo (2 a 80 m), aumentan su base y tope durante la madrugada y desaparecen entre las 08:00 y las 12:00 locales. A escala de dominio, la fracción de celdas con inversión oscila en todos los episodios desde mínimos vespertinos del 1 %–7 % hasta máximos nocturnos y matinales del 91 %–100 %. Las horas de calma en Asunción ($< 1{,}5\text{ m/s}$) varían desde 1–5 h en E01, E02, E03, E06 y E12 hasta 18–22 h en episodios de 7–8 días (E04, E05, E08, E09, E14), 37 h en E10 (17 días) y 67 h en E13 (33 días).

4. **Giros al sur, frentes del sur y estructura en los mapas y cortes.** Sobre Asunción se contabilizan en total 44 giros de norte a sur de al menos 6 h (entre 0 en E02 y 7 en E10 y E13), de los cuales 11 cumplen el criterio estricto de frente del sur en las 6 primeras horas (dos en E01 y E13; uno en E04, E05, E06, E07, E10, E12 y E14; ninguno en E02, E03, E08, E09, E11 y E15). Varios giros prolongados muestran descensos térmicos marcados frente a 24 h antes pero cumplen el ascenso simultáneo de presión en 5 de las 6 primeras horas, quedando fuera del criterio estricto: E03 (`09/09 20:00`, 72 h, 5/6 h), E13 (`27/09 08:00`, 45 h, 5/6 h; y `02/10 19:00`, 49 h, 5/6 h) y E15 (`26/11 07:00`, 14 h, 5/6 h). En el conjunto del dominio, todos los episodios presentan agrupaciones espaciales contiguas de celdas que sí cumplen el criterio de frente del sur (entre 9.908 celdas-hora en E15 y 99.562 en E13). En los mapas por niveles (superficie, 500 m, 1,5 km y 3 km) y en los cortes norte–sur y este–oeste por Asunción, el contorno nulo de la componente meridional ($v = 0$) adopta la forma de una capa de componente sur junto al suelo cuyo espesor aumenta hacia latitudes más australes (entre ~300 m y ~2,5 km sobre el terreno) bajo flujo de componente norte en niveles superiores (1,5 a 4 km), coincidiendo con gradientes horizontales compactos de temperatura potencial en los niveles bajos y bandas de velocidad vertical ascendente y descendente en las cercanías del borde de cambio de signo meridional y sobre la topografía andina del extremo occidental de los cortes este–oeste.

---

## 5. Estructura de productos generados

Directorio raíz: `/home/dbaez/estructura_3d_E01_E15_20261228/`

- `datos/`: 580 archivos `.npz` por tramos de 6 h (`E01` a `E15`).
- `scripts/`: `extraer3d.py`, `eventos.py`, `avance.py`, `figuras.py`, `resumen_E01_E15.py`, `orquestador.py`.
- `salidas/resumen_E01_E15.tsv`: tabla consolidada de los 15 episodios.
- `salidas/giros_sur_E01_E15.tsv`: registro de los 44 giros al sur de $\ge 6\text{ h}$ sobre Asunción.
- `salidas/diagnosticos_descriptivos_E01_E15.json`: métricas auxiliares y verificación de integridad de archivos.
- `salidas/E01/` a `salidas/E15/` (para cada episodio):
  - `{EP}_mapas.mp4`, `{EP}_cortes.mp4`, `{EP}_inversiones.mp4` (animaciones cada 3 h, 3 cuadros/s).
  - `asuncion_tiempo_altura.png` (diagrama altura–tiempo sobre Asunción en hora local `America/Asuncion`).
  - `frentes_por_dia.png` (mapas diarios de hora local de llegada del frente del sur en el dominio).
  - `cuadros/`: cuadros individuales cada 3 h (`mapas_###.png`, `cortes_###.png`, `inversiones_###.png`).
  - `eventos_asuncion.tsv`, `inversiones_asuncion_horarias.tsv`, `serie_columna_asuncion.tsv`, `dominio_horario.tsv`, `grupos_frente.tsv` y `frentes_dominio.npz`.
