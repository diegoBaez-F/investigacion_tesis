# U07 — Fase 1: Investigación original (lectura independiente de fuentes primarias)

- **Unidad:** U07, validación independiente focalizada (Bodnar et al. y Li et al.).
- **Fecha:** 12 de diciembre de 2026. **Equipo:** Debian.
- **Alcance:** cotejo limitado a las configuraciones de Aurora para calidad del aire descritas en las publicaciones examinadas. Sin ejecución de modelos ni experimentos.
- **Condición de preservación:** este archivo se redactó y se fijó su huella SHA-256 antes de consultar el manuscrito, la bibliografía y las observaciones personales del commit `c90c218`. No se consultaron los expedientes CODEX/U07 ni otros agentes.
- **Leyenda:** **[P]** hecho publicado; **[V]** lectura visual de una figura; **[R]** reconstrucción aritmética o inferencia propia, no publicada; **[I]** aspecto indeterminado con las fuentes examinadas.

## 1. Archivos efectivamente examinados

| Identificador | Archivo y versión | SHA-256 | Lectura |
|---|---|---|---|
| NAT | Artículo definitivo, *Nature* 641, descargado de `https://www.nature.com/articles/s41586-025-09005-y.pdf` | `66def5494ca66c3aa1bf1ad42c4501b1daa471e51ab887160e978fc8a8acd590` | Texto íntegro; figuras 1–6 |
| SUP | Suplemento editorial `41586_2025_9005_MOESM1_ESM.pdf` (62 págs.) | `21308425913200688bcf5d9cc51e4ac3aa584602c8e838ce52005454e09e0d93` | Secciones B.7, C.2 (tablas C2–C5), C.4, D.3, D.4, F.1, I.1 y figuras I18–I24; el resto, solo localizado |
| V3 | Preprint arXiv:2405.13063v3 (21 nov. 2024), copia local `Bodnar2024_Aurora_arXiv.pdf` (82 págs.) | `9351129fa61cb978322fb2539544f7f6c3e2a6a3fac03e57edab73abc79fdf48` | Pasajes de calidad del aire del texto principal y de las mismas secciones del suplemento; cotejo informatizado del texto principal contra NAT |
| LI | Li et al., *Environ. Res. Lett.* 21 (2026) 154018, copia local `Li2026_Aurora_PM25_ERL.pdf` (12 págs.) | `2844538cb08e1e584fc9087a9076c42273c043f65e96f1bf887bc2c1ac13ec3b` | Texto íntegro, figuras 1–4 |
| LIX | Anexo editorial `erlae90c2supp1.docx`, enlazado desde `https://doi.org/10.1088/1748-9326/ae90c2/data1` | `5e2b2b586a58b8e343c99951f7ef1b3652a5db3e31c6f76a874d138b44899b93` | Texto y tabla T1 extraídos del documento; figuras S1–S5 |
| DOC | `https://microsoft.github.io/aurora/models.html#aurora-0-4-air-pollution` (consulta 12-12-2026) | `cc323251d3a7e3a3b737608ee5f3376f7a8e7b09cec89b9470479d7785a675c8` | Apartado «Aurora 0.4° Air Pollution» |
| CR | Registro Crossref de `10.1038/s41586-025-09005-y` (metadata, no contenido científico) | `5702068927c2e4b53e30723455ba72b597b235900bad45ce1a726e1615d9c04c` | Metadatos bibliográficos |

Convención de localizadores: en NAT, página impresa = 1179 + página PDF (el artículo ocupa las pp. 1180–1187 impresas). En SUP, página impresa = página PDF − 1. En LI, página impresa = página PDF − 1 (la primera página PDF es la portada de citación). En V3 solo se indica página PDF.

**Inspección visual realizada.** NAT fig. 2 (p. 1182 impresa / PDF 3), incluida una ampliación del extremo derecho del panel c; SUP fig. I18 (impresa 40 / PDF 41), I20 e I21 (impresa 42 / PDF 43, ampliadas a 300 ppp), I22 (impresa 43 / PDF 44, ampliada), I24 (impresa 45 / PDF 46); LI figuras 1–4 (impresas 5–8 / PDF 6–9); LIX figuras S1–S5 y tabla T1.

**Anexo editorial de Li (imágenes EMF+).** Las cinco imágenes EMF+ se reprodujeron convirtiendo a PDF con LibreOffice una **copia** del `.docx` (el original quedó intacto y con su huella). El conversor rasterizó las imágenes a resolución moderada (567×756 a 1596×1030 píxeles). Todas las figuras y la tabla se pudieron inspeccionar; los valores de tipografía pequeña de la fig. S2 se leyeron en un recorte a 220 ppp y los de la fig. S4(b) solo a resolución de página. Los valores leídos de figuras no citados en el texto de Li deben tomarse como aproximados.

**No examinado:** Buizza et al. (2018), citado por Bodnar et al. como fuente del coste del IFS; Harder et al. (2026), fuente de los cronometrajes de AIFS-COMPO e IFS-COMPO reproducidos por Li; Inness et al. (2019); documentación de CAMS; código y pesos de Aurora. Ninguna afirmación de este registro depende de ellos.

## 2. Bodnar et al. — artículo definitivo

### 2.1 Configuración del modelo de calidad del aire

| Cuestión | Resultado | Localización |
|---|---|---|
| Variables | **[P]** Doce variables de superficie: 2T, 10U, 10V, MSL; PM1, PM2.5 y PM10; columnas totales de CO, NO, NO2, SO2 y O3. Diez variables atmosféricas en 13 niveles (50–1000 hPa): U, V, T, Q, Z y CO, NO, NO2, SO2, O3. Unidades kg m⁻³ (concentraciones) y kg m⁻² (columnas totales) | SUP tabla C2 (impresa 12 / PDF 13), tablas C4 y C5 (impresas 14–15 / PDF 15–16) |
| Resolución | **[P]** 0,4° × 0,4° (CAMS analysis). El reanálisis EAC4, a 0,75°, se regridó a 0,4° antes del ajuste | NAT p. 1181; SUP B.7 y D.3 (impresas 8 y 18) |
| Vertical | **[P]** 13 niveles: 50, 100, 150, 200, 250, 300, 400, 500, 600, 700, 850, 925 y 1000 hPa | SUP tablas C4–C5; NAT fig. 2b |
| Cadencia | **[P]** Versión del modelo preentrenada con paso de 12 h (preentrenada durante 80,5 mil pasos, «roughly a week and a half»). Salidas cada 12 h; horizonte de 5 días | SUP B.7 (impresa 7 / PDF 8); NAT p. 1180 |
| Inicialización | **[P]** Dos estados anteriores (t − 12 h y t). Para NO, TC NO, NO2, TC NO2, SO2, TC SO2, PM1, PM2.5 y PM10 el modelo predice la diferencia respecto de t − 24 h; para CO, TC CO, O3 y TC O3, respecto de t − 12 h (ec. B7) | SUP B.7 (impresa 7 / PDF 8) |
| Preentrenamiento | **[P]** 150 000 pasos en 32 GPU A100, «approximately 2.5 weeks», objetivo MAE a 6 h. Los pesos y el código son públicos | NAT pp. 1181 y 1187 (PDF 2 y 8) |
| Adaptación | **[P]** Dos etapas de ajuste de paso corto: reanálisis EAC4 (16 GPU; 22 000 + 14 500 pasos) y análisis CAMS (8 GPU; 7 500 + 5 500 pasos); 49 500 pasos en total | SUP D.3 (impresa 18 / PDF 19) |
| Ajuste autorregresivo | **[P]** *Roll-out fine-tuning* con LoRA: 16 GPU, 6 500 pasos para «CAMS 0.4° analysis» | SUP D.4 (impresa 20 / PDF 21); NAT *Methods*, p. 1188 |
| Emisiones | **[P]** Aurora no recibe inventarios de emisiones evolutivos. Recibe 14 variables estáticas adicionales (hora, día de la semana, día del año y emisiones antropogénicas medias mensuales del año 2019 de NH3, CO, NO+NO2 y SO2) | SUP B.7 (impresas 8–9 / PDF 9–10) |

### 2.2 Datos de entrenamiento y de evaluación

- **[P]** Ajuste con análisis CAMS de octubre de 2017 a mayo de 2022 y prueba con análisis CAMS de mayo a noviembre de 2022 (NAT p. 1181 / PDF 2).
- **[P]** El suplemento precisa que la partición estable se tomó entre mayo de 2021 y noviembre de 2022: los primeros doce meses (junio de 2021 a mayo de 2022) se añadieron al ajuste y los últimos cinco meses (**junio a noviembre de 2022**) se reservaron para la prueba. Los datos anteriores a octubre de 2017 se excluyeron por un defecto que anulaba PM2.5 y PM10 (SUP C.4, impresa 16 / PDF 17; tabla C5, 366 pasos).
- **[R]** 366 pasos equivalen a 183 días × 2, coherente con una cadencia de 12 h.
- **[P]** Reanálisis EAC4 de enero de 2003 a diciembre de 2021, incorporado en la primera etapa del ajuste; los autores lo consideran de menor calidad por su resolución y por la antigüedad del modelo subyacente (NAT p. 1181).
- **[P]** Fechas de evaluación declaradas: las figuras I18–I23 se calculan sobre junio–noviembre de 2022. El caso de la tormenta de polvo de Irak se inicializó el 12 de junio de 2022 a las 00 UTC y evalúa el 13 de junio de 2022 (SUP fig. I21, impresa 42 / PDF 43).
- **[I]** El texto principal («mayo a noviembre de 2022») y el suplemento («junio a noviembre de 2022») no coinciden en el mes inicial. Las leyendas de las figuras del suplemento sostienen la segunda versión.

### 2.3 Verificadores, métrica y denominadores

- **[P]** Verificadores: pronósticos operativos de CAMS (mismos análisis de inicialización) y una persistencia «best of 72 hour and 84 hour persistence» (fig. I20). Comparación adicional con un modelo entrenado desde cero (fig. I24).
- **[P]** Referencia de verdad: análisis CAMS. Los autores advierten que el análisis está sesgado hacia el parecido con el pronóstico de CAMS, en particular para contaminantes superficiales a plazos cortos, lo que puede desfavorecer a Aurora (SUP I.1, impresa 39 / PDF 40). **No hay evaluación frente a observaciones superficiales.**
- **[P]** Métrica: RMSE con ponderación por latitud (ec. F15; SUP F.1, impresa 21 / PDF 22). La tarjeta de resultados expresa el RMSE de Aurora relativo al de CAMS; «competitive» significa dentro del 20 % de RMSE.
- **[P]** Resultados agregados en el texto principal: competitivo en el 95 % de los objetivos y igual o mejor en el 74 %; a 3 días, competitivo en todas las variables y mejor en el 89 % (NAT p. 1182; leyenda de la fig. 2).
- **[P]** El suplemento informa 96 % y 76 % para la misma tarjeta (SUP I.1 y leyenda de la fig. I18, impresas 39–40 / PDF 40–41). **[I]** La discrepancia entre texto principal y suplemento existe en ambas versiones y ninguna la explica. No se indica si el denominador son variables (142) o pares variable–plazo.
- **[R]** La fig. I18 contiene 12 columnas de superficie y 10 variables atmosféricas × 13 niveles: 142 variables, de las cuales 73 son de composición (65 niveles de CO, NO, NO2, SO2, O3 más 8 de superficie) y 69 meteorológicas. El agregado publicado no separa ambos conjuntos.
- **[P]** «CAMS outperforms Aurora on ozone in the very upper atmosphere and the 12-h prediction of all species in the lower part of the atmosphere» (NAT p. 1182).
- **[P]** Frente a un modelo entrenado desde cero, el ajuste fino a partir del preentrenamiento mejora todos los objetivos, un 54 % de promedio (SUP fig. I24, impresa 45 / PDF 46).

### 2.4 Lecturas visuales de las figuras

- **[V]** Fig. 2b (NAT p. 1182): las casillas de PM1, PM2.5 y PM10 al día 1 son rojas (Aurora peor que el pronóstico de CAMS), se atenúan a partir del día 2 y llegan blancas o ligeramente azules hacia el día 5.
- **[V]** Fig. 2c (3 días): la curva de Aurora cruza por encima de la referencia en las últimas variables, que incluyen PM1, PM2.5 y PM10 de superficie, SO2 a 1000 hPa y TC O3; el valor máximo de la curva queda dentro de la franja ±20 %.
- **[V]** Fig. I20 (SUP impresa 42 / PDF 43): a 3 días, la curva de Aurora queda por debajo de la persistencia de 72/84 h en todas las variables, incluidas PM10 y TC O3, donde Aurora es peor que el pronóstico de CAMS. La figura ilustra solo el plazo de 3 días; los demás plazos se respaldan en la afirmación textual del suplemento.
- **[V]** Fig. I21 (tormenta de polvo): RMSE sobre el recuadro marcado por los autores. 12-06-2022 12 UTC: Aurora 45 y CAMS 18 µg m⁻³; 13-06 00 UTC: 105 y 76 µg m⁻³; 13-06 12 UTC: 79 y 51 µg m⁻³. En las tres viñetas el error impreso de Aurora es mayor que el de CAMS. El texto principal califica la predicción como de precisión «similar» a la de CAMS.
- **[P][V]** Fig. I22 (clasificación por umbrales tipo AirNow, SUP impresa 43 / PDF 44): los umbrales de PM2.5 son 9,1; 35; 55; 125 y 225 µg m⁻³. La precisión en las clases altas es muy inferior a la exactitud, dominada por la clase mayoritaria. Los autores señalan que, a plazos largos, Aurora tiende a mayor precisión y menor exhaustividad (4 % más precisión y 8 % menos exhaustividad para niveles «unhealthy or worse» de PM2.5).

## 3. Cotejo arXiv v3 frente a Nature

| Elemento | arXiv v3 (PDF p. 5) | Nature (p. 1182 impresa / PDF 3) |
|---|---|---|
| Dispositivo | una GPU A100 | una GPU A100 |
| Tiempo | «approximately 1.1 s per hour lead time» | «approximately 0.6 s per hour lead time» |
| Cociente | «roughly a ×50,000 speed-up over CAMS» | «roughly a 100,000 times speed-up over CAMS» |
| Fuente del coste del IFS | Buizza et al. (2018), sección 2.1.5 | ref. 28, misma obra y sección |
| Explicación del cambio | no | no |

- **[P]** Coinciden en ambas versiones: resoluciones, variables, 95 %/74 %, 89 % a 3 días, 54 % frente al modelo desde cero, periodos de datos, número de pasos y GPU de cada etapa. El suplemento mantiene 96 %/76 % en las dos versiones.
- **[P]** El texto principal de Nature añade porcentajes a la lista introductoria de tareas («on 74% of targets», «86%», «100%», «92%») y la comparación con GraphCast («more than 91%»), ausentes en la lista de v3.
- **[R]** Coste implícito de una corrida de CAMS que se deduce de cada cociente: 1,1 s × 50 000 = 55 000 s (15,3 h) en v3 y 0,6 s × 100 000 = 60 000 s (16,7 h) en Nature. Ambas cifras son aproximadas y difieren un 9 % entre sí; no puede determinarse cuál reprodujo cada versión. **[I]** Ninguna de las dos publicaciones describe las condiciones de la medición (software, versión de los pesos, inclusión de lectura y escritura de datos) ni explica la modificación.
- **[R]** Duración de un pronóstico de 5 días según la cifra de Nature: 120 h × 0,6 s h⁻¹ = 72 s, es decir, unos 7,2 s por paso de 12 h. Son cantidades derivadas; la publicación no las enuncia.
- **[R]** Coste del preentrenamiento, no publicado: 32 GPU × 2,5 semanas × 168 h = 13 440 GPU-h. Las etapas de ajuste se documentan en número de pasos y GPU, sin duración, por lo que no pueden convertirse a GPU-h sin supuestos no documentados. «4–8 weeks» (NAT p. 1185) es el tiempo de desarrollo de cada experimento con un equipo pequeño, no tiempo de cálculo.

### Metadatos de la publicación definitiva

- **[P]** Bodnar, C., Bruinsma, W. P., Lucic, A., Stanley, M., Allen, A., Brandstetter, J., Garvan, P., Riechert, M., Weyn, J. A., Dong, H., Gupta, J. K., Thambiratnam, K., Archibald, A. T., Wu, C.-C., Heider, E., Welling, M., Turner, R. E. y Perdikaris, P. (18 autores).
- **[P]** «A foundation model for the Earth system», *Nature* **641**(8065), 1180–1187, 29 de mayo de 2025 (publicado en línea el 21 de mayo de 2025). DOI 10.1038/s41586-025-09005-y. Recibido el 28-05-2024 y aceptado el 09-04-2025. Licencia CC BY-NC-ND 4.0 (NAT p. 1180; CR).
- **[P]** Diferencia de autoría entre versiones: la quinta autora figura como «Anna Vaughan» en arXiv v3 y como «Anna Allen» en Nature.

## 4. Li et al. (2026)

### 4.1 Configuración y diseño

| Cuestión | Resultado | Localización (p. impresa / PDF) |
|---|---|---|
| Identidad | **[P]** «the publicly released Aurora air quality fine-tuned checkpoint»; modelo determinista. El artículo no nombra la clase ni la versión del punto de control | 3 / 4 |
| Coincidencia con DOC | **[R]** La resolución de 0,4°, la inicialización con análisis CAMS y el paso de 12 h son compatibles con «Aurora 0.4° Air Pollution» (`AuroraAirPollution`, dimensiones 451 × 900). Es una inferencia por correspondencia de propiedades | — |
| Resolución | **[P]** 0,4° × 0,4° | 3 / 4 |
| Salidas y horizonte | **[P]** Salidas cada 12 h hasta 120 h; inicialización con análisis CAMS; inferencia determinista durante 2025 | 3 / 4 |
| Muestra | **[P]** 73 inicializaciones de pronósticos CAMS de 12 UTC, cada cinco días desde el 31-12-2024 | 2 y 4 / 3 y 5 |
| Verificadores | **[P]** Análisis CAMS (referencia), pronóstico operativo CAMS (comparador), GEOS-CF (comparador independiente sobre China) y 3540 estaciones de superficie OpenAQ y CNEMC | 2–4 / 3–5 |
| Regiones | **[P]** Norteamérica, Europa, Asia Oriental e India; China (CNEMC) se evalúa aparte | 4 / 5 |

- **[P]** Li describe el ajuste fino de Aurora con campos de análisis CAMS «from 2015 to 2022» (p. 3 impresa / PDF 4). Bodnar et al. documentan octubre de 2017 a mayo de 2022, más reanálisis 2003–2021. **[I]** El origen de la fecha de 2015 no es verificable con las fuentes examinadas.
- **[I]** El artículo no especifica qué salidas por plazo forman las series diarias de las figuras 1 y 3(a) ni qué plazos entran en el emparejamiento con estaciones.

### 4.2 Cronometrajes y conversiones

| Cantidad | Naturaleza | Localización |
|---|---|---|
| «Aurora required approximately 120 s to complete a five-day global forecast on a single NVIDIA A6000 GPU» | **[P]** Medida propia de Li et al. | p. 9 impresa / PDF 10, §4 |
| 50 s en una GPU para AIFS-COMPO y unos 1000 s en cerca de 8000 CPU para IFS-COMPO | **[P]** Atribuidos por Li a Harder et al. (2026); no medidos por Li | idem |
| 2,2 × 10³ CPU-h | **[R]** Derivada aritmética de Harder: 1000 s × 8000 CPU / 3600 = 2222 CPU-h | idem |
| 0,03 GPU-h por pronóstico de 5 días | **[R]** Derivada aritmética de la medida propia: 120 s / 3600 = 0,0333 h | idem |

- **[P]** Los autores declaran que las horas de CPU y de GPU no son directamente intercambiables.
- **[P]** **Alcance de la corrida cronometrada:** inferencia de un pronóstico global de 5 días. El artículo no indica si el tiempo incluye la preparación de datos, la escritura o la interpolación, ni precisa la versión del software. No hay cronometraje de entrenamiento ni de ajuste fino; las 120 s no deben presentarse como coste de entrenamiento.
- **[R]** Equivalencia por hora de plazo: 120 s / 120 h = 1 s por hora de plazo en A6000, frente a 0,6 s en A100 según Nature. Los dispositivos y los entornos difieren y ninguna publicación los compara.

### 4.3 Métricas y resultados

- **[P]** RMSE (ec. 1), NRMSE normalizado por la media de la referencia (ec. 2), correlación de Pearson (ec. 4) y error porcentual (ec. 3): PE = 100 × (media de la predicción − media de la referencia) / media de la referencia (p. 3 impresa / PDF 4).
- **[P]** El PE es un sesgo medio relativo, con signo. La «mean bias» de µg m⁻³ de las figuras 3(b) y S2 no tiene definición explícita en el texto.
- **[R]** En la fig. S2 los sesgos 6,51; 7,31 y 6,79 µg m⁻³ divididos por la media observada de 12,49 µg m⁻³ reproducen los PE de 52,1; 58,5 y 54,4 %. El sesgo en µg m⁻³ es, por tanto, la media de las diferencias.
- **[P]** Frente al análisis CAMS, el pronóstico de CAMS conserva un NRMSE menor que Aurora a todos los plazos; Aurora muestra menor PE hasta unas 72 h y una tasa de crecimiento del NRMSE menor (2,4 × 10⁻³ frente a 3,3 × 10⁻³) (p. 4 impresa / PDF 5; fig. 1).
- **[V]** Fig. 1(d): NRMSE de Aurora entre 0,6 y 0,8 y del pronóstico de CAMS entre 0,35 y 0,65. **[V]** Fig. 1(b): cocientes de desviación estándar espacial entre Aurora y el análisis, 0,87; 0,80; 0,81 y 1,02.
- **[P]** Resultados regionales de Aurora frente a estaciones: Norteamérica, PE 5,8 % y NRMSE 0,55 en octubre–diciembre; Europa, PE −29,8 % en enero–marzo y 28,2 % en julio–septiembre; Asia Oriental, R = 0,82 y NRMSE 0,55 en enero–marzo, y PE 54,4 % y NRMSE 0,94 en julio–septiembre (p. 4 impresa / PDF 5).
- **[P]** Los sesgos positivos de verano en Asia Oriental también afectan al análisis y al pronóstico de CAMS (fig. S2: sesgos 6,51; 7,31 y 6,79 µg m⁻³; N = 18 625) (p. 7 impresa / PDF 8).
- **[P]** Sobre China: NRMSE 0,24 y R = 0,90 para el análisis CAMS; 0,26 y 0,87 para el pronóstico CAMS; 0,25 y 0,86 para Aurora; 0,35 y 0,80 para GEOS-CF. Sesgo medio por estación (mediana): 4,2; 5,0; 3,7 y 11,1 µg m⁻³ (p. 4 y fig. 3, impresas 4 y 7 / PDF 5 y 8).
- **[V]** Fig. 3(b): NRMSE por estación (mediana): 0,73 (análisis), 0,79 (pronóstico), 0,74 (Aurora) y 0,97 (GEOS-CF).
- **[P]** Tabla T1 del anexo: cociente de desviación estándar Aurora/análisis. Norteamérica 0,81 / 0,56 / 0,70 / 0,90; Europa 0,94 / 0,73 / 0,82 / 0,68; Asia Oriental 0,96 / 0,95 / 1,03 / 0,99; India 0,98 / 0,73 / 1,12 / 1,07 (JFM / AMJ / JAS / OND). El suavizado es marcado en Norteamérica y Europa y no aparece de forma apreciable en Asia Oriental.
- **[P]** Aurora «produces smoother PM2.5 variations than CAMS, presenting a weaker ability to capture observed concentration peaks» (p. 8 impresa / PDF 9).

### 4.4 Episodios y valores máximos

- **[P]** Episodio de niebla persistente del 13 al 21 de diciembre de 2025 sobre el norte y el este de China. La fig. 4(a) compara la media de estaciones CNEMC y su máximo con la media y el máximo regional de cada modelo cada 12 h. El texto afirma que Aurora fue el producto más cercano a la media y al máximo observados «across most time steps» (p. 8 impresa / PDF 9).
- **[V]** En la fig. 4(a) las barras del análisis CAMS son las más altas de los tres productos (hasta unos 380 µg m⁻³ en los picos, por encima de la banda media–máximo observada) y las de Aurora las más bajas, en general más próximas a esa banda. El criterio de la figura es proximidad a la media y al máximo observados, no la intensidad del pico. La banda observada no puede leerse con precisión por el solapamiento con las barras.
- **[P]** Temporada octubre de 2023 a abril de 2024: Aurora subestimó tres episodios de contaminación elevada sobre la llanura del norte de China y el este del país «to varying degrees» (p. 8; figs. S4–S5).
- **[V]** Fig. S5: en los tres episodios la serie de Aurora se mantiene por debajo de la media CNEMC en los picos. **[V]** Fig. S4(b): N = 122 798, PE = −5,8 %, NRMSE = 0,72, R = 0,58.
- **[P]** El artículo no evalúa máximos horarios ni umbrales regulatorios. Los picos se representan mediante máximos regionales de malla o de estación a resolución de 12 h.

## 5. Documentación complementaria (DOC)

- **[P]** «Aurora 0.4° Air Pollution» se describe como «Aurora 0.25° Pretrained fine-tuned on CAMS analysis data». Requiere las 12 variables de superficie y las 10 atmosféricas en los 13 niveles, más las variables estáticas `lsm`, `slt`, `z` y ocho variables de emisiones (`static_ammonia`, `static_co`, `static_nox`, `static_so2` y sus versiones logarítmicas).
- **[P]** La documentación advierte de usar este modelo solo con datos de análisis CAMS. No informa cronometrajes, pasos de entrenamiento ni periodos de datos.
- **[I]** La descripción de DOC («Aurora 0.25° Pretrained») no recoge dos particularidades documentadas en el suplemento de Bodnar et al.: el uso de una versión preentrenada con paso de 12 h y la etapa previa de ajuste con el reanálisis EAC4. No puede establecerse con las fuentes examinadas si se trata de una simplificación de la documentación.

## 6. Aspectos indeterminados (síntesis)

1. Denominador exacto de los porcentajes de la fig. 2 (variables frente a pares variable–plazo) y causa de la diferencia 95/74 % (texto) frente a 96/76 % (suplemento).
2. Condiciones de la medición de 0,6 s h⁻¹ (Nature) y de 1,1 s h⁻¹ (v3) y motivo del cambio del cociente.
3. Coste de CAMS utilizado en el cociente (requiere Buizza et al., no consultado).
4. Nombre y versión exactos del punto de control usado por Li et al.; plazos que alimentan las series diarias y la validación con estaciones; alcance de las 120 s.
5. Origen de la fecha «2015» del periodo de ajuste citada por Li et al.
6. Resultados de Aurora para composición atmosférica por separado de las variables meteorológicas: no publicados en agregado.
