# Consolidación preliminar de cobertura horaria FIUNA (§4.3.5)

21 de diciembre de 2026. Consolidación documental de las investigaciones exploratorias `fiuna_horario_exploratorio_v1` y `fiuna_evaluacion_ausencias_2020`, previas a la redacción y propuesta formal de §4.3.5. No se modifican el manuscrito ni la bibliografía, no se repiten experimentos y no se establecen nuevas reglas de exclusión.

## 1. Expedientes consolidados y productos externos

Los informes, generadores, tablas principales, figuras y manifiestos se consolidan en la rama `main` de `investigacion_tesis`, sin versionar los archivos Parquet voluminosos ni las copias mensuales redundantes por estación:

1. **Producto horario exploratorio FIUNA v1:** [CARACTERIZACION_DATOS/FIUNA/PRODUCTO_HORARIO_EXPLORATORIO_V1/README.md](../CARACTERIZACION_DATOS/FIUNA/PRODUCTO_HORARIO_EXPLORATORIO_V1/README.md)
   - Incluye `INFORME.md`, `MANIFIESTO.json`, tres scripts generadores/verificadores (`construir_fiuna_horario.py`, `finalizar_fiuna_horario.py`, `documentar_fiuna_horario.py`), seis tablas consolidadas (`balance_estaciones.tsv`, `red_anual.tsv`, `cobertura_y_niveles_anuales.tsv`, `cobertura_y_niveles_mensuales.tsv`, `calidad_mensual_por_variable.tsv`, `calidad_y_procedencia_mensual.tsv`), doce figuras PNG (`RED_COBERTURA_PM25.png` y `Estacion1.png`–`Estacion11.png`), `SHA256SUMS.txt` y `SHA256SUMS_PRODUCTO_EXTERNO.txt`.
   - Fuera de Git en `/home/dbaez/pm25_ml_experiment/02_data_intermediate/sensores_bajo_costo/fiuna_horario_exploratorio_v1/`: `horario/Estacion1.parquet`–`Estacion11.parquet` (44 MB, 289.377 estaciones-hora) y las copias individuales `tablas/Estacion*_mensual.tsv` (1,1 MB, subconjuntos exactos de `cobertura_y_niveles_mensuales.tsv`), todos verificados mediante `SHA256SUMS_PRODUCTO_EXTERNO.txt`.
2. **Evaluación de sensibilidad a las ausencias de 2020:** [CARACTERIZACION_DATOS/FIUNA/EVALUACION_AUSENCIAS_2020/README.md](../CARACTERIZACION_DATOS/FIUNA/EVALUACION_AUSENCIAS_2020/README.md)
   - Incluye `INFORME.md`, `MANIFIESTO.json`, dos scripts generadores (`evaluar_ausencias_fiuna.py`, `contraste_nivel_ausencias.py`), dieciocho tablas `.tsv`, dos figuras PNG (`patron_y_error.png`, `error_por_estacion.png`), `SHA256SUMS.txt` y `SHA256SUMS_PRODUCTO_EXTERNO.txt`.
   - Fuera de Git en `/home/dbaez/pm25_ml_experiment/02_data_intermediate/sensores_bajo_costo/fiuna_evaluacion_ausencias_2020/`: `detalles/Estacion*_{patron_50min,ausencias_2020}.parquet` (122 MB, 22 archivos contrafactuales), todos verificados mediante `SHA256SUMS_PRODUCTO_EXTERNO.txt`.

## 2. Síntesis de resultados examinados

### 2.1 Cobertura horaria 2019–2021 (`fiuna_horario_exploratorio_v1`)

Sobre el producto intermedio validado `fiuna_intermedio_propio_v1` (2.897.064 representantes temporalmente asignados y 3.090.138 posiciones dentro de la retícula v1), el calendario UTC 2019–2021 suma 289.344 estaciones-hora (más 33 estaciones-hora en `cola_utc_2022` para las 396 observaciones finales de 2021). Para $\text{PM}_{2{,}5}$:

| Año UTC | Horas en intervalo v1 | $\ge 6$ lecturas | $\ge 9$ lecturas | $\ge 12$ lecturas | $\ge 6$ y extensión $\ge 30$ min |
|---|---:|---:|---:|---:|---:|
| 2019 | 64.501 | 64.498 (99,995 %) | 64.332 (99,738 %) | 63.391 (98,279 %) | 64.482 |
| 2020 | 96.621 | 94.485 (97,789 %) | 62.682 (64,874 %) | 56.834 (58,822 %) | 85.406 |
| 2021 | 96.360 | 96.360 (100,000 %) | 96.308 (99,946 %) | 96.001 (99,627 %) | 96.355 |

En julio–septiembre de 2020, el patrón periódico de seis posiciones presentes seguidas de cuatro ausentes (ciclo de 50 min, 29.121 huecos de cuatro posiciones y 29.090 de 29.110 pares consecutivos separados 50 min) abarca 24.246 de las 24.288 estaciones-hora (99,83 %): 7.383 con seis lecturas (extensión 25 min), 4.645 con siete (50 min) y 12.218 con ocho (55 min). Exigir $\ge 9$ o $\ge 12$ lecturas elimina prácticamente todo el trimestre (quedan 2 y 1 horas, respectivamente); exigir $\ge 6$ más extensión $\ge 30$ min descarta 7.383 horas exactas del patrón (y 9.079 horas en el total de 2020).

### 2.2 Sensibilidad de la media horaria a las ausencias (`fiuna_evaluacion_ausencias_2020`)

Sobre 90.953 estaciones-hora completas de desarrollo (63.391 de 2019 y 27.562 de 2020-01-16 a 2020-05-01 UTC; 498.375 combinaciones contrafactuales del patrón periódico y 5.311.258 de todas las máscaras parciales de 2020), estratificadas por el máximo cambio absoluto entre lecturas consecutivas de cinco minutos (Q25 y Q75 por estación):

- **Patrón periódico JAS ($\ge 6$ lecturas, 100 % de la masa retenida):** sesgo casi nulo por compensación de fases ($-0{,}0014$, $-0{,}0014$ y $+0{,}0066\,\mu\text{g}\,\text{m}^{-3}$); MAE de $0{,}146\,\mu\text{g}\,\text{m}^{-3}$ en horas estables (P95 $0{,}447$), $0{,}402$ en intermedias (P95 $1{,}246$) y $1{,}940\,\mu\text{g}\,\text{m}^{-3}$ en cambio rápido (RMSE $3{,}951$, P95 $6{,}562$, P99 $15{,}311$). El mayor error durante cambios rápidos persiste al estratificar por franjas de nivel ($\le 5$, $(5,10]$, $(10,25]\,\mu\text{g}\,\text{m}^{-3}$) y en las once estaciones.
- **Efecto de añadir extensión mínima $\ge 30$ min:** retiene 68,84 % de la masa ponderada del patrón periódico (pérdida de ~31,16 % de casos; 74,95 % en el conjunto de máscaras parciales de 2020) y produce solo una reducción moderada del error en cambio rápido (MAE $1{,}940 \to 1{,}784\,\mu\text{g}\,\text{m}^{-3}$, P95 $6{,}562 \to 6{,}061\,\mu\text{g}\,\text{m}^{-3}$; en condiciones estables $0{,}146 \to 0{,}134\,\mu\text{g}\,\text{m}^{-3}$).
- **Contraste por número de lecturas:** en el patrón periódico, seis y siete lecturas arrojan errores muy próximos en cambio rápido (MAE $2{,}285$ frente a $2{,}271\,\mu\text{g}\,\text{m}^{-3}$), mientras que ocho lecturas reducen el MAE a $1{,}615\,\mu\text{g}\,\text{m}^{-3}$ (comparación pareada 6 frente a 8 en las 22.752 horas rápidas: $2{,}379$ frente a $1{,}655\,\mu\text{g}\,\text{m}^{-3}$, menor error con ocho en 79,04 % de los casos). En la sensibilidad anual, 1–5 lecturas elevan el MAE rápido a $6{,}374\,\mu\text{g}\,\text{m}^{-3}$ (P95 $22{,}893$), 6–8 dan $1{,}908$ y 9–11 dan $0{,}865$ (reteniendo solo 14,92 % de la masa de máscaras parciales de 2020).

## 3. Decisión preliminar registrada

Se registra la **aceptación preliminar del criterio de cobertura de al menos seis observaciones válidas por hora ($\ge 6$ lecturas en $[\text{inicio UTC}, \text{fin UTC})$), sin exigencia obligatoria de extensión temporal mínima**, para el producto horario de FIUNA en preparación de §4.3.5.

### Condiciones obligatorias de preservación

1. **Indicadores de cobertura por variable y de registro:** preservar íntegramente `n`, `mascara_5min`, `primer_min`, `ultimo_min`, `extension_min`, `racha_valida_max`, `racha_ausente_max`, `cubre_6`, `cubre_9`, `cubre_12`, `estado_intervalo`, `n_posiciones_intervalo_v1` y la media observada junto a las variantes `media_c6`, `media_c9` y `media_c12`.
2. **Indicadores de procedencia y trazabilidad:** preservar `uids_slots_5min`, `copias_vinculadas_n`, las máscaras y recuentos de `compensacion_horaria`, `dos_anclas` y `pm10_normalizado`, la marca `cola_utc_2022` y la vinculación reversible con las tablas A–E de `fiuna_intermedio_propio_v1`.
3. **Descriptores contextuales sin exclusión automática:** preservar los recuentos de ceros, negativos, inversiones granulométricas, igualdades positivas finas y gruesas, ceros triples, pares $\text{PM}_{2{,}5}$–HR y pares con $\text{HR} > 80\,\%$, manteniendo su carácter exclusivamente descriptivo.

## 4. Alcance y decisiones que permanecen abiertas

- Esta aceptación es **preliminar** y se limita al criterio de soporte mínimo horario ($\ge 6$ lecturas sin extensión mínima obligatoria) y a la preservación de metadatos.
- Permanecen abiertas para discusión posterior de §4.3.5 y §4.6: la admisibilidad física de ceros persistentes, igualdades granulométricas, extremos y segmentos con cambios longitudinales (particularmente en 2021 y en estaciones con transiciones documentadas), la delimitación del período experimental, las particiones de entrenamiento y evaluación, y el tratamiento de disponibilidad al emitir.
- No se introducen nuevas exclusiones, no se repiten experimentos y no se modifica `capitulos/03_metodologia.tex` ni `main.pdf`.
