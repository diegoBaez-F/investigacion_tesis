# Paso 3: humo estimado, 1–21 de septiembre de 2019

**Resultado:** Spearman entre medias diarias = **0,605** (n = 21 días). Supera el criterio de 0,4.
Medias del período: PM2,5 observado 10,7 µg/m³; humo estimado 4,75 µg/m³.

![Humo estimado y PM2,5](salidas/humo_vs_pm25.png)

**Controles**
- `apt` está en m sobre el suelo. El GRIB dice solo «Altitude of plume top (m)»; la definición vigente de ECMWF
  del parámetro 210120 es «Plume top height above surface», y sobre terreno de más de 2000 m el 90 % de los
  `apt` queda por debajo de la altura del terreno.
- Emisión: 1200 partículas con masa 0,999999 (una unidad). Humo = 1e9 × Σ Q [kg/h] × 1 h × S [1/m³].
- Lector del binario frente a `con2asc`: mismas 48.110 celdas-hora no nulas; diferencia ≤ 4,7 % (redondeo).
- Paso 2 (10/09 12 UTC, 0–100 m). Las mallas no comparten latitudes (desfase 0,105°). Celda más cercana:
  cociente de sumas 1,011; r = 0,74 por celda-hora y 0,94 en la huella de 120 h. Con nodos alineados (corrida
  extra de diagnóstico): 1,006; 0,991 y 0,994. **No es idéntica:** coincide en las primeras horas y luego
  diverge. Repetir el paso 2 da salida idéntica, y los vientos y niveles no la cambian; la diferencia depende de
  la definición de la malla de concentración. No identifiqué el mecanismo.

**H recortada** (píxel-día con emisión, 27/08–21/09: 40.531; 678 kt de PM2,5)

| Caso | Píxel-día | Masa emitida |
|---|---:|---:|
| sin `apt` → 500 m | 57,0 % | 20,8 % |
| `apt` < 500 → 500 m | 0,9 % | 0,9 % |
| `apt` > 5000 → 5000 m | 1,0 % | 8,1 % |

Los 26 días tienen píxeles recortados en ambos extremos.

**Observaciones.** Se leyó solo del 1 al 21/09 UTC, después de guardar el hash del humo
(`ba130ca2…2953`). UTC = reloj de la estación + 4 h en las 10 estaciones (la 1 no tiene datos de 2019).
Media por hora [h, h+1) con ≥ 6 lecturas y mediana entre estaciones (10 en las 504 horas). La llegada *t* se
empareja con la hora que empieza en *t* − 1 h.

**Tiempo y disco:** 504 corridas, 0 fallidas, 32 en paralelo: 26,9 min de reloj, 13,8 h de CPU, mediana de
99 s por corrida. 442 MB (0,88 MB por corrida). El cálculo del humo tarda 52 s.

**Problemas y desvíos**
1. Las llegadas 21/09 22 y 23 UTC abortan sin `sep19.w4`; solo esas dos lo usan.
2. GFAS disponible está recortado a 10,15–36,55° S y 73,95–43,05° O. Fuera queda, en mediana, el 9,7 % de la
   masa de la huella (percentil 90: 29 %; máximo: 46 %); esas emisiones no se cuentan.
3. `apt` falta o es 0 en más de la mitad de los píxeles con fuego.
4. Antes de calcular el humo cambié la ventana diaria a llegadas d 01 – d+1 00 (mismas horas que PM2,5); el 21
   usa 23 horas.
5. Después de guardar la serie corregí una columna de diagnóstico de masa y la recalculé: mismo hash.
   El único cambio tras ver resultados fue mover la leyenda del gráfico.
