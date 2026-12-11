# Consolidación científica y editorial de U02

El investigador concluyó el estudio personal de los dos expedientes, contrastó sus resultados con ChatGPT y aprobó los dos párrafos de §3.2 transcritos abajo. Se completa la investigación bibliográfica, la validación independiente y la discusión científica del antecedente. Los contrastes que requieren archivos de ejecución quedan abiertos.

## Procedencia y alcance

- Nilda Carolina Recalde Acosta, *Estudio de la dispersión atmosférica del material particulado a partir de un modelo de transporte fotoquímico para la ciudad de Asunción*. Maestría en Química Ambiental, FCQ–UNA, diciembre de 2021. En la memoria, `recaldeacosta2021eacmaq` [86]. El handle `20.500.14066/3942` corresponde al mismo título, autora, institución y fecha. La ficha señala acceso embargado y 130 páginas. La correspondencia binaria con el objeto depositado sigue sin comprobarse. [Ficha institucional](https://repositorio.conacyt.gov.py/handle/20.500.14066/3942) · [Metadatos completos](https://repositorio.conacyt.gov.py/handle/20.500.14066/3942?show=full).
- Ambos agentes identificaron el ejemplar local `/home/dbaez/biblioteca_tesis/ciencias_atmosfericas/circulacion_regional/Recalde2021_Tesis_WRF_SMOKE_CMAQ.pdf`, de 133 páginas PDF y 7 030 189 bytes, SHA-256 `47a68068a723d067a5608cf1cbb7ef699dc47ea5bb8735f1e84e21550fa41374`. La numeración arábiga de la obra lleva un desplazamiento de +15 en el PDF. Codex cotejó objetivos, fundamentos pertinentes, métodos, resultados, conclusiones y anexos. La investigación de Codex queda preservada en [su expediente](CODEX/U02/INFORME_INVESTIGACION.md), commit `a9083442c2bd28bfdd6e9a8d437fe998a3ec4a29`.
- Antigravity, mediante Gemini 4 Neon High, documentó en [su fase 1](ANTIGRAVITY/U02/FASE1_INVESTIGACION_ORIGINAL.md) el estudio de la fuente anterior al cotejo con el manuscrito. Su [informe de auditoría](ANTIGRAVITY/U02/INFORME_INVESTIGACION.md) y [registro de discrepancias](ANTIGRAVITY/U02/DISCREPANCIAS_Y_PENDIENTES.md) preservan el alcance y los dictámenes de la segunda fase. Su ficha institucional, sus páginas renderizadas y el catálogo meteorológico complementan la lectura textual. [Documentación del archivo GDAS/FNL](https://gdex.k8s.ucar.edu/datasets/d083003/).
- La [matriz de Codex](CODEX/U02/AFIRMACIONES_AUDITADAS.tsv) descompone 20 proposiciones. La [matriz de Antigravity](ANTIGRAVITY/U02/AFIRMACIONES_AUDITADAS.tsv) incluye 11 fragmentos o bloques y una entrada bibliográfica. Ambos registros auditan el texto extraído de `6117edd08fab83b167950a050b02af9bdbd6dcbf`. Antigravity deja constancia de un árbol de trabajo en `b57903b` y usó los archivos de `6117edd` extraídos de Git. Al iniciar el cierre, `main` local y remoto de la memoria coincidían en `cee5b4d21e0ed7130e3e77ad401419f9af753b8f`. La cadena lineal es `b57903b` → `6117edd` → `cee5b4d`. El último commit actualiza solo el estado documental. El PDF previo, de 202 páginas, permite localizar las citas a la misma base en pp. impresas 169–170 / PDF 170–171 y p. impresa 183 / PDF 184. El `main` de investigación empezó en `a908344`, igual al remoto. Se recreó su worktree ausente de `/tmp`. El árbol principal seguía en `infraestructura-colab` (`da5c499dbb466c878b0f24b85e57ca907241f27f`), con los informes de Antigravity sin seguimiento y otros archivos locales ajenos al cierre.

## Correspondencia entre los dos registros

Cada fila representa una correspondencia semántica. Las diferencias de granularidad se conservan en las matrices originales. Los identificadores abreviados de la primera columna llevan el prefijo `U02-` en el expediente original.

| Antigravity | Codex | Contraste científico y destino editorial |
| --- | --- | --- |
| A01 | 01, 02 | Acuerdo en autoría, contribución e implementación en Asunción. §7 (p. 106 / PDF 121) reivindica prioridad nacional. La documentación revisada no basta para comprobarla históricamente. El investigador adopta «antecedente paraguayo». |
| A02 | 03, 04 | Acuerdo en 5 km exterior, 1 km interior y GDAS/FNL. La autora sitúa Asunción en el centro de la malla interior. Se distinguen julio como foco químico y el período WRF más amplio declarado y mostrado. |
| A03 | 05 | Antigravity concede confirmación con alcance limitado a las salidas presentadas. Codex dejó pendiente la duración efectiva. Se corroboran cuatro nombres y sellos de salida en la Fig. 24 y los 24 índices de la vista del 2 de julio en las Figs. 22–23. Los cuatro días completos siguen pendientes. |
| A04 | 06, 07 | Acuerdo sobre CAMS-GLOB-ANT, procesos de adaptación e insumos predeterminados ante la escasez de perfiles locales. Se conservan separados la configuración de emisiones y el reparto modal de aerosol de CMAQ. Quedan por identificar los perfiles efectivamente usados. |
| A05 | 08 | Antigravity acepta la atribución en la auditoría, aunque su lectura independiente y la de Codex describen la misma diferencia de mallas y el trabajo adicional de armonización. Codex juzga excesiva la palabra «incompatibilidad». El investigador aprueba sustituirla por la justificación de preprocesamiento documentada en §5.3.2 y §7. |
| A06 | 09, 10 | Acuerdo sobre producción de salidas y falta de gradientes legibles de PM₂,₅ en la Fig. 24. Las capturas adicionales permiten precisar variables y escalas. Queda abierta la explicación de valores muy pequeños o rótulos a cero. |
| A07 | 11, 12, 13 | Acuerdo sobre la presentación separada y el contraste cualitativo. El resumen anuncia una comparación. En el ejemplar no se localizaron pares de concentración CCTM–FIUNA por estación y tiempo, ni estimaciones de sesgo o error derivadas de dichos pares. |
| A08 | 14 | Ambos conservan la cautela sobre el ciclo y la disponibilidad de GDAS/FNL. La colección incluye análisis finales y campos de pronóstico. El investigador retira la salvedad del antecedente retrospectivo y la mantiene como criterio de evaluación predictiva prospectiva. |
| A09 | 15, 16, 17, 18 | Acuerdo en la instalación, el trabajo de preparación, los productos y las diferencias de alcance. El expediente distingue representatividad, cuantificación del error, atribución de fuentes y sensibilidad al espaciamiento. La obra no presenta una comparación que aísle estos últimos efectos. Se retira del párrafo la enumeración de capacidades no evaluadas. |
| A10 | Sin fila equivalente | A10 examina el cierre general de §3.2 (l. 52 de la base), una síntesis de varios antecedentes que no se atribuye exclusivamente a [86]. U02 respalda el componente de implementación local. La evaluación del resto de esa síntesis queda fuera del cierre. |
| A11 | 19, 20 | Los dos informes distinguen que la fuente documenta una implementación con productos y sin evaluación pareada publicada. Antigravity acepta «parcial» como interpretación y sugiere precisar el logro. Codex considera insuficiente ese calificador general. El investigador reserva la reformulación de §3.5 para su reconstrucción integral. |
| B01 | 01, cobertura bibliográfica parcial | Autoría, título, grado, institución y fecha confirmados. En el cierre se incorpora únicamente el URL institucional verificado a la entrada estable. |

## Verificaciones directas de Codex durante la consolidación

Estas comprobaciones siguieron a los dos estudios independientes. Se hicieron sobre el ejemplar identificado arriba y se contrastaron las páginas renderizadas con las imágenes embebidas, de mayor legibilidad para los rótulos. Los recortes reproducibles y sus huellas están en [EVIDENCIAS_U02](EVIDENCIAS_U02/README.md).

### Configuración química y concentraciones representadas

Los §§5.6 y 6.1 (pp. impresas 77 y 80 / PDF 92 y 95) declaran `CB06r5`. La barra de título en las Figs. 16–23 (pp. 81–85 / PDF 96–100) muestra `CCTM_ACONC_v532_cb6r3_ae6_aq_gcc_ASUNCION_20190702.nc`. La revisión del nombre es evidencia de una discrepancia documental entre la descripción y las capturas. El mecanismo y módulo compilados, las opciones de ejecución y el origen de esa salida requieren metadatos, scripts, binarios o registros de compilación y corrida. El segmento `gcc` forma parte del rótulo y queda sujeto a la misma reserva.

Las Figs. 16–21 muestran curvas en celdas seleccionadas. La tabla da el intervalo aproximado de graduaciones visibles en el eje de cada gráfica, no los extremos del campo ni los valores exactos de sus curvas. Para las Figs. 22–23 se transcribe el rango indicado por Ncview en el fotograma visible.

| Figura y página impresa / PDF | Variable gráfica | Modo y magnitud observable en µg m⁻³ |
| --- | --- | --- |
| 16 · 81 / 96 | `ASO4J`, sulfato | Acumulación. Eje ≈ (0,375–0,400) × 10⁻²⁰. |
| 17 · 82 / 97 | `ANH4J`, amonio | Acumulación. Eje ≈ (0,705–0,80) × 10⁻²¹, inferior a 10⁻²¹. El pie indica sulfato en modo fino. |
| 18 · 82 / 97 | `ASO4I`, sulfato | Aitken. Eje ≈ (0,370–0,395) × 10⁻²⁰. El pie indica amonio de acumulación. |
| 19 · 83 / 98 | `ANH4I`, amonio | Aitken. Eje ≈ (0,70–0,77) × 10⁻²¹, inferior a 10⁻²¹. |
| 20 · 83 / 98 | `ANO3J`, nitrato | Acumulación. Eje ≈ (2,42–2,54) × 10⁻²¹. |
| 21 · 84 / 99 | `ANO3I`, nitrato | Aitken. Eje ≈ (2,40–2,56) × 10⁻²¹. |
| 22 · 84 / 99 | `AH2OJ`, agua | Acumulación. En el fotograma 1/24, el rango mostrado tiene ambos extremos en 1,80153 × 10⁻¹³. |
| 23 · 85 / 100 | `AH2OI`, agua | Aitken. En el fotograma 1/24, el rango mostrado tiene ambos extremos en 1,80153 × 10⁻¹³. |

Las imágenes de las Figs. 17 y 18 están intercambiadas respecto de sus pies. Los valores visibles son extraordinariamente bajos para una interpretación de concentración ambiente. En particular, el agua aparece con un valor repetido muy pequeño, aunque el texto de p. 84 / PDF 99 lo describe como cero. Un piso numérico es compatible con las capturas, pero su identificación exigiría examinar los campos, la configuración y las transformaciones de posprocesamiento. La tabla 6 y los rótulos distinguen Aitken (I), acumulación (J) y el modo grueso. Se preserva la cautela sobre «grueso» aplicado a acumulación en la prosa original.

### Carbono orgánico primario y resolución de emisiones

| Sector y localizador | Límite superior visible de la barra, g/s | Contraste con la lectura independiente |
| --- | --- | --- |
| Transporte, Figs. 25–27, pp. 89–90 / PDF 104–105 | 9,950 × 10⁻³ en ejemplos de las tres figuras. Hay también paneles con 9,426 × 10⁻³ y 9,601 × 10⁻³. | 9,55 × 10⁻³ corresponde al rótulo inmediatamente inferior (9,552 × 10⁻³) en las barras cuyo límite superior es 9,950 × 10⁻³. |
| Industria, Figs. 31–33, pp. 92–93 / PDF 107–108 | 1,284 × 10⁻³ en los ejemplos examinados. | 1,38 × 10⁻³ no se reprodujo en las barras de estos mapas. El valor 1,284 × 10⁻³ se lee en las cinco barras de las Figs. 31–33. |
| Residencial, Figs. 28–30, pp. 90–91 / PDF 105–106 | 4,255 × 10⁻⁷, legible en la Fig. 30. | Confirma 4,26 × 10⁻⁷ redondeado. |

Estos números describen límites mostrados por las barras cromáticas. Por sí solos no identifican los máximos del arreglo, una suma sectorial, la dosis en un receptor ni una contribución a la concentración. Los tonos amarillos y verdes de los mapas residenciales corresponden a otra escala que los azules del transporte. Por tanto, la comparación visual que la autora ofrece en p. 90 / PDF 105 no sustenta que las tasas residenciales sean mayores. Tampoco se puede deducir el orden de los totales sectoriales mediante cocientes de límites gráficos.

Los mapas de POC y los anexos de PEC muestran parches de muchas celdas con contornos escalonados. Son compatibles con información nativa de CAMS-GLOB-ANT a 0,1° representada en una malla más fina. Las series de PEC rotulan `Asu1K`. La resolución receptora y la resolución efectiva del inventario describen escalas distintas. La geometría visible no determina la función de remapeo ni demuestra si se aplicaron sustitutos espaciales. Se mantiene el matiz documental de §5.3.2 (p. 72 / PDF 87) y §7 (pp. 106–108 / PDF 121–123) sobre la exclusión biogénica ante la necesidad de compatibilizar rejillas. Su consecuencia cuantitativa permanece sin estimar.

### Cobertura, resultados y validación

| Producto | Evidencia comprobada | Alcance |
| --- | --- | --- |
| WRF | §5.2, pp. 66–69 / PDF 81–84, toma julio de 2019 como foco del caso. §6.3, p. 97 / PDF 112, declara 1 julio de 2019 a 1 julio de 2020. Figs. 40–48, pp. 98–101 / PDF 113–116, muestran medias de julio a diciembre de 2019. | El año se registra como período declarado. Los seis meses son los que se representan. |
| Inventario preparado | §5.3.2, pp. 72–73 / PDF 87–88, documenta la preparación de seis meses de archivos mensuales CAMS-GLOB-ANT, julio a diciembre de 2019. | Cobertura de preparación de entradas. |
| Emisiones SMOKE mostradas | Figs. 25–33 contienen mapas POC de fechas escogidas de julio. Las Figs. 34–38 (pp. 94–96 / PDF 109–111) rotulan cinco series PEC con fechas iniciales `20190706`, `20190711`, `20190716`, `20190721` y `20190726` en archivos `agts_l.edgar.FECHA.5.Asu1K.TRANSPORT.ncf`. Sus ejes llegan a las fronteras de los días 11, 16, 21, 26 y 31, respectivamente. Anexos pp. 112–114 / PDF 127–129. | Los rótulos «día 1» a «día 5» enumeran las figuras. Se observan ventanas de aproximadamente cinco días cada una, sin certificar completitud fila por fila. |
| CMAQ por especie | Las capturas Figs. 16–23 nombran una salida del 2 de julio. La interfaz de agua indica 237 variables de tres dimensiones, `TSTEP 0..23` y `ROW/COL 0..107` (108 × 108 posiciones). | Los 24 índices son coherentes con la frecuencia horaria descrita en p. 86 / PDF 101. Faltan las marcas de tiempo del archivo para reconstruir sus horas válidas y demás dimensiones. |
| CMAQ PM₂,₅ | Fig. 24, p. 86 / PDF 101. Los encabezados rotulan `PM25_CMAQ_20190701.nc` a `PM25_CMAQ_20190704.nc`. Cada panel representa las 00:00:00 UTC de su fecha. Los campos grises y las escalas con rótulos a cero a la precisión impresa impiden leer un patrón de concentración. El pie dice «emisiones» y los títulos y unidad identifican concentración. | Cuatro nombres de archivo y cuatro cortes visibles. Se desconoce la continuidad horaria de la corrida, la capa exacta y si el aspecto del mapa se debe a los valores, a datos ausentes o al posprocesamiento. |
| FIUNA | §§5.1 y 6.4, pp. 61–65 y 102–105 / PDF 76–80 y 117–120, y §7, p. 108 / PDF 123. Las Figs. 49–50 corresponden a registros de observación. La Fig. 49 dice MP2.5 dentro del mapa y MP10 en el pie. | La discusión relaciona las observaciones con la meteorología y con el comportamiento de las emisiones estimadas. Los registros revisados no contienen una evaluación cuantitativa de concentraciones simuladas por receptor. |

La instalación de WRF, SMOKE y CMAQ en la DMH, con acceso desde FIUNA, consta en §5.4 (p. 76 / PDF 91). La tabla 5 muestra la preparación de inventarios y el §5.5 documenta las transformaciones meteorológicas. Los productos meteorológicos, de emisiones y de aerosol acreditan que se obtuvieron salidas de los tres eslabones. La coherencia física de las concentraciones y su evaluación pareada son niveles adicionales. Se preservan las observaciones específicas de Antigravity sobre nomenclatura de dominios, interpretación meteorológica, ECIP y emplazamientos en sus originales. El cierre no deriva de esas observaciones una configuración ejecutada ni un resultado nuevo para §3.2.

## Conocimiento transferible a la metodología

Los siguientes criterios sirven para diseñar estudios futuros. Su registro no aprueba una configuración experimental ni certifica su ejecución.

| Criterio | Evidencia que interesa conservar en nuestra línea WRF–CHIMERE y en predicción |
| --- | --- |
| Configuración efectivamente ejecutada | Versiones, opciones, archivos y hashes, bitácoras, reinicios y entradas de cada corrida. Distinguir una etiqueta de archivo de los metadatos o del código que produjo la salida. |
| Mecanismos y especies | Documentar mecanismo químico, módulo de aerosoles, unidades y correspondencia de especies entre el inventario y el modelo. Verificar las convenciones de fracción granulométrica. |
| Resolución original y efectiva | Registrar malla nativa, resolución del receptor y datos auxiliares que aportan detalle físico. Identificar el remapeo y la granularidad efectiva de cada producto. |
| Conservación espacial | Contabilizar las magnitudes conservables antes y después del remapeo, con área, tiempo y unidades compatibles. Conservar las pérdidas o cambios que provengan de la cobertura, recorte o naturaleza de la magnitud. |
| Emisión y concentración | Identificar la tasa o flujo de entrada y la concentración ambiente. Registrar las transformaciones, el soporte y la variable que corresponde a cada gráfico. |
| Coherencia física | Comprobar unidades, exponentes, rangos, valores de relleno, máscaras y órdenes plausibles antes de interpretar un mapa. Si se sospecha una saturación o piso, corroborarlo en campos y configuración. |
| Comparación cromática | Usar unidades, límites, transformación y tratamiento de faltantes compatibles. Si las escalas difieren, cuantificar diferencias desde datos numéricos comparables. |
| Cobertura temporal | Contabilizar tiempos válidos y faltantes por producto. Conservar hora inicial, paso, ventana, continuidad y versiones, distinguiendo planificación y salida observada. |
| Disponibilidad al emitir | Distinguir análisis, pronósticos, hora de ciclo y plazo, validez y acceso efectivo. Conservar el GDAS/FNL retrospectivo como insumo de reconstrucción y documentar disponibilidad histórica en pruebas de predicción. |
| Evaluación pareada | Emparejar por estación, fracción de aerosol, hora, altura y soporte compatibles. Registrar condiciones instrumentales, faltantes y tamaños de muestra antes de estimar errores. |

## Decisión editorial y cuestiones reservadas

El investigador aprobó el siguiente texto. Se incorpora a §3.2 con una cita generada por BibLaTeX y con la notación científica del manuscrito.

> Recalde Acosta [86] estudió la dispersión atmosférica del material particulado en Asunción mediante la implementación de la cadena WRF–SMOKE–CMAQ en el clúster de la Dirección de Meteorología e Hidrología de Paraguay. La configuración meteorológica empleó campos globales NCEP GDAS/FNL y dos dominios anidados de 5 y 1 km, con el dominio interior centrado en Asunción. La autora adaptó el inventario de emisiones antropogénicas CAMS-GLOB-ANT para su procesamiento mediante SMOKE y examinó la distribución espacial y temporal de las emisiones del transporte por carretera, el sector residencial y la industria. Las emisiones biogénicas quedaron fuera de la configuración debido al trabajo adicional requerido para armonizar las rejillas de los inventarios.
>
> El estudio presentó campos meteorológicos mensuales de julio a diciembre de 2019 y resultados preliminares del módulo de transporte químico, cuyas representaciones de PM₂,₅ no permitieron caracterizar su distribución espacial sobre el área de estudio. La autora examinó asimismo las concentraciones de material particulado registradas por la red FIUNA y las relacionó cualitativamente con las condiciones meteorológicas y la variación temporal de las emisiones estimadas. El trabajo constituye un antecedente paraguayo de implementación de modelos de transporte químico y documenta las dificultades asociadas a la preparación de sus insumos.

Los localizadores antes visibles en la cita se preservan en la matriz de Codex, en particular tabla 4 y pp. 66–69 / PDF 81–84, §6.1, Fig. 24 y pp. 80–87 / PDF 95–102, y cap. 7 y pp. 106–108 / PDF 121–123. Completan la trazabilidad §5.3.2 y tabla 5 para CAMS y SMOKE, §5.4 para la instalación, §6.2 para los productos sectoriales, §6.3 y Figs. 40–48 para WRF y §6.4 para las observaciones.

La recurrencia «factibilidad técnica parcial de una cadena acoplada local sin cotejo pareado por receptor» permanece registrada para la reconstrucción integral de §3.5 (U02-19 y U02-20, A11). El cierre deja abierta la caracterización de la influencia del transporte regional en los receptores paraguayos. La obra de Recalde Acosta aporta una implementación local y ejemplos de productos útiles para formular esa pregunta. El diseño revisado no establece contribuciones causales de fuentes, efectos aislados del refinamiento ni desempeño operativo. Las tablas 3.1 y 3.2 se reservan para la revisión estructural.

## Inventario y verificación de preservación

Los cuatro originales de Antigravity se copiaron desde el árbol `infraestructura-colab` al worktree `main` en la misma ruta relativa. Se verificaron sus huellas antes y después y la igualdad byte por byte. Los seis documentos originales de Codex permanecen en `CODEX/U02/` sin cambios respecto de `a908344`.

| Archivo original de Antigravity | SHA-256 en origen y destino |
| --- | --- |
| `FASE1_INVESTIGACION_ORIGINAL.md` | `8510cc0a2e3be23a6d4dfb886ebb67acb5592b08a4602dad489afa7deb2a2151` |
| `INFORME_INVESTIGACION.md` | `133ad7d11aa3f339f32159adfc8cb57444202117a58b3c1c389e53875df5160d` |
| `AFIRMACIONES_AUDITADAS.tsv` | `ef26971aaf749b0ba8087d9b1a7e370fd8372123e06b9e27d082b6d3141b8b79` |
| `DISCREPANCIAS_Y_PENDIENTES.md` | `f96a12f1a2f72a1d44ca6a896ecf3158c35906e606e4e694de9db46c2587cca7` |

Se localizaron las 54 imágenes de Antigravity, el texto extraído, el índice de páginas, las dos fichas descargadas y los extractos LaTeX y BibLaTeX de `6117edd` en su directorio temporal `~/.gemini/antigravity/brain/3907cbc8-7365-4f2f-bc11-cd95cf5668d0/scratch/u02/`. Se preservan en Git dos imágenes originales de ese conjunto y tres recortes técnicos del cotejo posterior, con sus [huellas](EVIDENCIAS_U02/SHA256SUMS.txt). El PDF íntegro permanece en la biblioteca. Los demás derivados quedaron en la ubicación original y pueden regenerarse a partir del ejemplar identificado y los localizadores.
