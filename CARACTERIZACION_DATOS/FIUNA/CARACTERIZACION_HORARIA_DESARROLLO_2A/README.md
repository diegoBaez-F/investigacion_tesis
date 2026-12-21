# Expediente reproducible — Caracterización estadística y espaciotemporal horaria FIUNA (§4.3.6, `desarrollo_completo` 2A)

Implementación reproducible del protocolo consolidado [CONSOLIDACION_METODOLOGICA_4_3_6.md](../../../METODOLOGIA/CONSOLIDACION_METODOLOGICA_4_3_6.md) sobre el bloque `desarrollo_completo` (`[2019-04-01T00:00:00Z, 2020-05-01T00:00:00Z)`) de la alternativa 2A, sin acceder a observaciones de `prueba_principal` (`>= 2020-05-01T00:00:00Z`) ni de `2021`.

## Estado

- Aceptación preliminar del investigador de los cuatro diagnósticos, las siete tablas y las cuatro figuras (21 de diciembre de 2026).
- Validación independiente **pendiente**. El verificador incluido comprueba el cálculo, pero fue escrito por el mismo agente que el generador.
- `hora_utc` designa la hora de inicio del intervalo `[inicio_utc, fin_utc)`.
- Registro completo en [CONSOLIDACION_EXPEDIENTE_CARACTERIZACION_2A.md](../../../METODOLOGIA/CONSOLIDACION_EXPEDIENTE_CARACTERIZACION_2A.md).

## Estructura del expediente

- [INFORME.md](INFORME.md) — Discusión científica de hallazgos, limitaciones e implicaciones para el diseño predictivo (§4.6–§4.8).
- [caracterizar_horaria_2a.py](caracterizar_horaria_2a.py) — Generador determinista de los cuatro diagnósticos, las siete tablas TSV, las cuatro figuras PNG y el manifiesto JSON.
- [verificar_caracterizacion_2a.py](verificar_caracterizacion_2a.py) — Verificador independiente de cotas matemáticas, cero acceso a reserva, coincidencia con `MANIFIESTO_PARTICIONES_2A.json`, invariantes de rachas/CCF y reproducibilidad byte a byte.
- [MANIFIESTO.json](MANIFIESTO.json) — Soporte efectivo, procedencia horaria por estación, varianza explicada por fase, estabilidad de cuantiles por pliegue y hashes SHA-256 de insumos.
- [SHA256SUMS.txt](SHA256SUMS.txt) — Sumas de verificación SHA-256 de todos los artefactos del expediente.
- `tablas/`
  - [ciclo_diurno_semestral.tsv](tablas/ciclo_diurno_semestral.tsv) — Perfiles horarios UTC (y equivalencia UTC−4 fijo) por semestre y en ventana común `2020-01..2020-04`.
  - [acf_niveles_y_anomalias.tsv](tablas/acf_niveles_y_anomalias.tsv) — ACF por pares observados en tiempo físico ($\ell = 1,\dots,168\text{ h}$) en niveles y anomalías, Spearman en retardos clave y control en `fold_1_train`.
  - [pacf_ols_48h.tsv](tablas/pacf_ols_48h.tsv) — PACF por OLS sobre ventanas contiguas completas ($k = 1,\dots,48\text{ h}$) en niveles y anomalías.
  - [incrementos_multihorizonte.tsv](tablas/incrementos_multihorizonte.tsv) — Distribución de $\Delta_h c_t$ sobre `comun_5h` ($h \in \{1,3,6,12,24\}\text{ h}$) y contraste con fase homóloga de 24 h (*Seasonal Naive*).
  - [umbrales_y_rachas_excedencia.tsv](tablas/umbrales_y_rachas_excedencia.tsv) — Duración de rachas verificadas y conteo separado de rachas censuradas para $Q_{0{,}90,s}$, $Q_{0{,}95,s}$ y referencias numéricas secundarias (`15, 25, 35 µg m⁻³`) con $\tau_{\mathrm{sep}} \in \{0, 6\}\text{ h}$.
  - [correlacion_espacial_pares.tsv](tablas/correlacion_espacial_pares.tsv) — Matriz simultánea de los 55 pares (Pearson y Spearman en niveles y anomalías, distancia Haversine, ventana común `2020-01..2020-04` y sensibilidad `pre_2020_04_19`).
  - [ccf_anomalias_pares.tsv](tablas/ccf_anomalias_pares.tsv) — Correlación cruzada con desfase sobre anomalías ($\pm 6\text{ h}$ pares metropolitanos; $\pm 12\text{ h}$ pares con Cerrito).
- `figuras/`
  - [01_estructura_temporal_ciclos_memoria.png](figuras/01_estructura_temporal_ciclos_memoria.png)
  - [02_incrementos_multihorizonte.png](figuras/02_incrementos_multihorizonte.png)
  - [03_persistencia_rachas_excedencia.png](figuras/03_persistencia_rachas_excedencia.png)
  - [04_dependencia_espacial_red.png](figuras/04_dependencia_espacial_red.png)

## Reproducción y verificación

```bash
/home/dbaez/miniconda3/envs/manim/bin/python caracterizar_horaria_2a.py --out-dir .
/home/dbaez/miniconda3/envs/manim/bin/python verificar_caracterizacion_2a.py --expediente-dir .
sha256sum -c SHA256SUMS.txt
```
