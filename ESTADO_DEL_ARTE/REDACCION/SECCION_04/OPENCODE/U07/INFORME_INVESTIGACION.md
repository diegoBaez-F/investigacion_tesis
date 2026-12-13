# Informe de validación independiente focalizada — U07 (Bodnar et al. y Li et al. en §3.4)

## 1. Alcance, trazabilidad e independencia

- **Objeto:** cotejo de las afirmaciones sobre *Aurora* en §3.4 (l. 133), sus ecos en la Tabla 3.2 (l. 149) y en §3.5 (l. 165), y las entradas bibliográficas `bodnar2025eaaurora` y `li2026eaaurora`, en el commit `c90c218d7f17dc89539c325a1148fac9372c3b53` (consultado mediante `git show`).
- **Fase 1 preservada:** [FASE1_INVESTIGACION_ORIGINAL.md](file:///home/dbaez/investigacion_tesis/ESTADO_DEL_ARTE/REDACCION/SECCION_04/OPENCODE/U07/FASE1_INVESTIGACION_ORIGINAL.md), SHA-256 `d282dea3ead2112c528635beaf5a280d7ea34610de3d43eea285ea497f8fc4fe`, fijada el 12-12-2026 a las 22:12, antes de consultar el manuscrito y las observaciones personales. La huella se comprobó de nuevo al iniciar la Fase 2 y coincide.
- **Independencia:** no se consultaron `CODEX/U07` ni expedientes de otros agentes. Las líneas 476–501 de `ESTADO_TESIS.md`, que registran el cotejo de Codex, no se leyeron.
- **Fuentes:** artículo definitivo de Nature y su suplemento, arXiv v3 local, Li et al. (PDF local y anexo editorial `.docx`), documentación de modelos de Aurora y registro Crossref de metadatos. Huellas y alcance de la lectura figuran en la Fase 1.
- **Sin intervención:** no se modificó el manuscrito, la bibliografía, las tablas, §3.5, `AGENTS.md` ni `ESTADO_TESIS.md`; no se ejecutaron modelos ni experimentos; no se cambiaron ramas ni se hicieron commits.

## 2. Observaciones históricas de la segunda revisión personal

| Observación (p. del PDF personal) | Estado en `c90c218` | Dictamen de U07 |
| --- | --- | --- |
| **183**, primera: reformulación del coste de Aurora; verificar salidas cada 12 h, ≈120 s, GPU A6000 y cinco días | Aplicada en `183-01`; los datos «no se adoptan como comprobados» | **Verificación completada.** Los cuatro datos están publicados en Li et al. (§2.2, p. 3 impresa / PDF 4; §4, p. 9 / PDF 10). Las 120 s son una medición de los autores y corresponden a inferencia de un pronóstico global de cinco días |
| **183**, segunda: retirar la salvedad sobre inexistencia de un cociente homogéneo | Aplicada en `183-01` | Retirada respetada. Se deja constancia de que Li et al. advierten por escrito que las horas de CPU y de GPU «are not directly interchangeable» (p. 9). Es una decisión editorial aprobada; no se propone revertirla |
| **183**, tabla de intervenciones aplazadas: «equivalencia GPU-h; fuente por verificar» | Pendiente | **Verificada.** El valor de ≈0,03 GPU-h figura en la publicación como conversión aritmética de los propios autores (120 s / 3600 s = 0,033 h). Puede conservarse como cantidad derivada, no como medición |
| **183**, tercera: existencia de la Tabla 3.2 | Decisión estructural pendiente | Fuera del alcance de U07. Registrados dos ecos (§4) sin intervención |
| **183-01** | Aplicada | Los datos computacionales son correctos. Queda un ajuste de palabra: «cinco días de simulación» alude a inferencia (`U07-06`) |

## 3. Auditoría de las afirmaciones

Se auditaron 15 unidades (`U07-01` a `U07-15`) en [AFIRMACIONES_AUDITADAS.tsv](file:///home/dbaez/investigacion_tesis/ESTADO_DEL_ARTE/REDACCION/SECCION_04/OPENCODE/U07/AFIRMACIONES_AUDITADAS.tsv).

| Dictamen | Unidades |
| --- | --- |
| Confirmadas sin observaciones | `U07-04`, `U07-06`, `U07-07`, `U07-08`, `U07-10`, `U07-15` |
| Confirmadas con imprecisión de redacción o de alcance | `U07-03`, `U07-09`, `U07-13` |
| Requieren corrección | `U07-01` (localizador), `U07-05` (versión y cifras), `U07-14` (bibliografía) |
| Registra discrepancia interna de la fuente | `U07-02` |
| Ecos de la Tabla 3.2, sin intervención | `U07-11`, `U07-12` |

### 3.1 Bodnar et al.: configuración, resultados y costes

- **Confirmado:** modelo de 1,3 × 10⁹ parámetros, ajuste con pérdida MAE y LoRA en dos etapas (reanálisis EAC4 y análisis CAMS), 74 % de los objetivos y 89 % de las variables a 3 días, prueba de junio–noviembre de 2022 contra análisis CAMS.
- **Corrección necesaria (`U07-05`).** El manuscrito informa ≈1,1 s por hora de plazo y 50 000 ×. Esas son las cifras de arXiv v3; la publicación de Nature, a la que remite la clave bibliográfica, informa ≈0,6 s por hora de plazo y del orden de 100 000 veces, en ambos casos en una sola GPU A100. Ninguna de las dos versiones explica el cambio ni describe las condiciones de la medición. El localizador del manuscrito («§3, pp. 3–5 y suplemento I.1, p. 40») pertenece también a la paginación del preprint (`U07-01`).
- **Imprecisión (`U07-03`).** «Excepciones a 12 horas y niveles altos» resume una frase más acotada: CAMS supera a Aurora en el ozono de la atmósfera alta y, a 12 horas, en todas las especies de la capa baja de la atmósfera. La figura 2b muestra que, al día 1, el error relativo de Aurora es mayor en PM1, PM2.5 y PM10 de superficie.
- **Discrepancia de la fuente (`U07-02`).** El texto principal da 95 % (competitivo) y 74 % (igual o mejor); el suplemento da 96 % y 76 % para la misma tarjeta, sin explicación, en las dos versiones. El denominador no se define: la tarjeta contiene 142 variables, 73 de ellas de composición, y el agregado publicado no separa ambos conjuntos. El texto actual reproduce correctamente el texto principal.

### 3.2 Li et al.: configuración, evaluación y cronometrajes

- **Confirmado:** salidas cada 12 h hasta 120 h desde análisis CAMS; ≈120 s en una GPU NVIDIA A6000 para un pronóstico de cinco días; ≈0,03 GPU-h (conversión aritmética de los autores); validación separada contra análisis CAMS y contra 3540 estaciones de OpenAQ y CNEMC; sesgo medio sobre China de +3,7 µg m⁻³ frente a +4,2 del análisis CAMS; suavizado de la variabilidad y atenuación de picos.
- **Imprecisiones:** «cinco días de simulación» debe aludir a inferencia; «por estrato» carece de referente en la fuente; «compartió errores estacionales» es más firme que la formulación de los autores para el invierno europeo («may be partly inherited»).
- **Aspectos no recogidos en el manuscrito, disponibles si el autor decide incorporarlos:** frente al análisis CAMS, el pronóstico de CAMS conserva un NRMSE menor que Aurora a todos los plazos, con menor error porcentual de Aurora hasta unas 72 h; sobre China, el NRMSE de Aurora (0,25) no mejora el del análisis CAMS (0,24).

### 3.3 Bibliografía

- **`bodnar2025eaaurora` (`U07-14`).** Debe corregirse: la quinta autora es **Anna Allen** en la publicación de Nature (Vaughan en el preprint). Faltan volumen 641, número 8065 y páginas 1180–1187. La nota de la entrada remite al preprint como fuente de la paginación.
- **`li2026eaaurora` (`U07-15`).** Conforme: *Environ. Res. Lett.* 21 (2026) 154018, DOI 10.1088/1748-9326/ae90c2.

## 4. Ecos en la Tabla 3.2 y en §3.5 (registro sin intervención)

- **Tabla 3.2, l. 149.** La celda «inferencia *Aurora* ≈1,1 s/h (A100) y ≈120 s/5 d (A6000)» reproduce la cifra del preprint y heredará la decisión sobre `U07-05`. Los ≈120 s son correctos. La celda de verificadores describe bien a Li et al.; GEOS-CF, comparador independiente sobre China en ese trabajo, no figura en ella.
- **§3.5, l. 165.** «Hallaron menor sesgo medio en *Aurora* que en el análisis CAMS pese a menor variabilidad espacial y picos atenuados en episodios» es correcto en sus dos hechos. El alcance no lo es del todo: el sesgo es un resultado sobre China, mientras que la menor desviación estándar espacial se publica como propiedad de la media global diaria. En Asia Oriental el cociente de desviaciones es cercano a 1 (0,95–1,03, tabla T1 del anexo).
- **Fuera de alcance.** La observación pendiente de p. 176 sobre exposición a datos de preentrenamiento de modelos fundacionales se refiere a Bharadwaj et al. y no a Aurora; no se ha auditado. Los antecedentes de FastCTM, Berlinghieri y d'Hondt no se reabrieron.

## 5. Fe de erratas de la Fase 1

La Fase 1 se conserva con su huella. Durante la auditoría se detectaron tres localizadores de página imprecisos en ella, que no afectan a ninguna conclusión:

1. Preentrenamiento: la segunda mención de «150 000 pasos» está en *Methods* (PDF 9, página sin numerar), no en p. 1187.
2. Ajuste autorregresivo: *Methods*, PDF 10 (sin numerar), no p. 1188.
3. «4–8 weeks» corresponde a p. 1186 impresa (PDF 7), no a 1185.

Precisión general: las pp. 1180–1187 impresas corresponden a las páginas PDF 1–8; *Methods*, las declaraciones de datos y las figuras de datos extendidos (PDF 9–16) no llevan número de página en el PDF.

## 6. Cierre

Las afirmaciones sobre Aurora en §3.4 son fieles a las fuentes en su contenido científico central. Las correcciones pendientes son la alineación de la versión y las cifras computacionales de Bodnar et al. con la publicación citada, la precisión de tres formulaciones, la corrección de la entrada bibliográfica y un ajuste de palabra. El detalle está en [DISCREPANCIAS_Y_PENDIENTES.md](file:///home/dbaez/investigacion_tesis/ESTADO_DEL_ARTE/REDACCION/SECCION_04/OPENCODE/U07/DISCREPANCIAS_Y_PENDIENTES.md).

La unidad se detiene aquí, antes del contraste con Codex.
