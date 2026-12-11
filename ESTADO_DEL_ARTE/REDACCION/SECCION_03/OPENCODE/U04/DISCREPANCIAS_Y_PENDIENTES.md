# Discrepancias y asuntos pendientes — U04 (Peña-Ancavil y col., 2026; Milli, 2026)

**Agente:** OpenCode, modelo `glm-5.4`. **Fecha:** 2026-12-11.
**Base:** lectura independiente preservada en `FASE1_INVESTIGACION_ORIGINAL.md` (SHA-256 `33794b35c0dcf0eb2b7bd367b3d26d9a2df71267d4c693e9785c0d71d7067580`) y auditoría del manuscrito en el commit `073031015c8f9ed613bc5e2984ea1300558aeea0`.
**Alcance:** nada de lo aquí consignado modifica el manuscrito, la bibliografía, las tablas 3.1 y 3.2 ni §3.5.

Los identificadores remiten a `AFIRMACIONES_AUDITADAS.tsv`.

## 1. Resumen del dictamen

| Dictamen | Registros |
|---|---|
| Confirmada | 21 |
| Confirmada con necesidad de precisar su alcance | 10 |
| Interpretación propia sustentada | 5 |
| Interpretación insuficientemente sustentada | 1 |
| Error de atribución o contenido | 0 |
| Pendiente por falta de evidencia | 4 |
| **Total** | **41** |

De los 37 registros que auditan afirmaciones del manuscrito o entradas bibliográficas, ninguno contiene un error de atribución o de contenido. Las cifras citadas de ambas publicaciones son exactas. Los asuntos que requieren decisión son de localización, alcance y formulación.

## 2. Discrepancias entre el manuscrito y las fuentes

### D1. Localizador de Peña-Ancavil y col.: «tablas 3–4, pp. 5–6» (U04-A03)

- **Manuscrito:** `[pp. 2–3 y tablas 3–4, pp. 5–6]`.
- **Fuente:** la Tabla 3 (RMSE) y la Tabla 4 (R²) están las dos en la página 6. La página 5 contiene el final del protocolo de actualización y las métricas; no contiene tablas.
- **Dictamen:** confirmada con necesidad de precisar su alcance.
- **Evidencia adicional:** el ejemplar anotado actual contiene un resaltado de fecha 2026-12-11 12:56:31 sobre ese localizador. La intención del resaltado no está registrada.
- **Propuesta:** citar «pp. 2–3, §II.G, pp. 4–5 y tablas 3–4, p. 6».

### D2. Localizador de Milli: «pp. 7–8, 10, 12, 15 y 18» (U04-A13)

- **Manuscrito:** `[pp. 7–8, 10, 12, 15 y 18]`.
- **Fuente:** esos números coinciden con los índices de página PDF del ejemplar local (23 páginas). La revista numera las páginas de 523 a 545: página impresa = índice PDF + 522.
- **Correspondencia por contenido:** índices PDF 7–8 → impresas 528–529 (diseño y métodos); 10 → 531 (modelos, Tabla 3); 12 → 534 (Tabla 5 y resultados de imputación y anomalías); 15 → 537 (normalización, suavizado, influencia de las etapas); 18 → 540 (discusión: desajuste del objetivo y fuga).
- **Dictamen:** localizador correcto como página PDF, no como página impresa.
- **Propuesta:** expresarlo en páginas impresas o declarar que se trata de páginas PDF.

### D3. §3.5: Peña-Ancavil citado junto a Milli por «márgenes reducidos frente a referencias autorregresivas o de persistencia» (U04-S01, U04-S02)

- **Manuscrito:** `\cite{penaancavil2026easantiago,milli2026eapreproc}`.
- **Para Milli:** sostenido. Siete modelos obtuvieron MAE de 11,73–11,94 µg/m³ frente a 11,96 de la persistencia.
- **Para Peña-Ancavil:** no sostenido en la lectura directa. La referencia designada por los autores es Seasonal Naive semanal, y todos los modelos la superan por 2,62 a 6,63 µg/m³ de RMSE (18 % a 47 %). El margen estrecho existe entre LSTM y ARIMA/SARIMA (0,17 a 1,20 µg/m³), que son modelos comparados. El propio §3.3 del manuscrito dice que todos los modelos «superaron ampliamente» la referencia, por lo que hay una tensión interna entre §3.3 y §3.5.
- **Dictamen:** interpretación insuficientemente sostenida para el fragmento atribuible a Peña-Ancavil.
- **Propuesta:** limitar la referencia a la persistencia a Milli y, si se desea conservar a Peña-Ancavil en esa frase, formular el margen estrecho como comparación entre LSTM y ARIMA/SARIMA. No exige retirar la crítica ni la cita; exige ajustar la atribución.

### D4. Párrafo de resultados de Milli sin cita explícita (U04-A21, U04-N03)

- La línea 71 de `03_estado_del_arte.tex` (resultados de suavizado, IQR, puntuación aparente y referencia) no contiene ningún comando de cita. La única cita de Milli en §3.3 está al final del párrafo anterior (línea 69), tras la separación en párrafos aplicada por RP2-177-01.
- **Propuesta:** reincorporar una cita explícita en el párrafo de resultados.

## 3. Afirmaciones que requieren precisión de alcance o de término

| Registro | Situación | Precisión propuesta |
|---|---|---|
| U04-A09, U04-T07 | «fallos al reproducir máximos abruptos»: la evidencia gráfica es del invierno de 2025 y del horizonte de 14 días (Figs. 3–4) | Indicar el alcance de la evidencia gráfica |
| U04-A11 | «no certifican causalidad dentro de cada ventana»: el fenómeno es la disponibilidad temporal de los valores rellenados en cada origen, no una relación causal | «no garantizan que los valores rellenados estuvieran disponibles en cada origen de pronóstico», formulado como ausencia de documentación |
| U04-A18 | «redujo la mediana aparente del MAE entre 4 % y 55 %»: aplica a las configuraciones que alteran la serie (detección de anomalías y suavizado) | Añadir esa condición |
| U04-A19 | «canalización limpia de referencia»: *reference pipeline* significa interpolación lineal, sin tratamiento de anomalías, *one-hot*, min-max y sin suavizado; «limpia» sugiere lo contrario | «procedimiento de referencia» o «tubería de referencia», sin «limpia» |
| U04-A20 | «separación entre cambio de tarea y fuga de archivo completo»: contenido correcto, redacción comprimida | Reformular como distinción entre desajuste del objetivo de evaluación y fuga por transformar la serie completa antes de dividir |
| U04-S03 | «sin implicar fuga temporal»: válido bajo transformación causal y parámetros ajustados solo en entrenamiento | Explicitar la condición, si se considera oportuno |

Sobre U04-A11: la observación personal de la página impresa 175 pedía distinguir disponibilidad cronológica de causalidad física o estadística. Esta auditoría confirma que la afirmación es sostenible en el primer sentido y recomienda adoptar ese vocabulario. La formulación actual no demuestra un procedimiento incorrecto; pone de relieve que la publicación no documenta la construcción de entradas en cada origen.

## 4. Observaciones de la revisión personal (páginas impresas 175 y 177)

| Observación | Estado tras la auditoría |
|---|---|
| p. 175: «afirmación sobre interpolación, relleno hacia atrás y causalidad dentro de ventanas» (auditoría pendiente) | Resuelta: procedimiento declarado confirmado (U04-A10); alcance de la inferencia precisado (U04-A11) |
| p. 175: asteriscos de *Seasonal Naive* (aprobada) | Aplicada en el commit de referencia |
| RP2-177-01 «preprocesada:» (separar metodología y resultados) | Aplicada; efecto colateral en D4 |
| RP2-177-02 `*series mode*` (significado pendiente de comprobación) | Resuelta: modalidad en la que la serie suavizada aporta entradas y objetivos de entrenamiento (p. 530; código, líneas 322–325). El uso en el manuscrito es correcto |
| RP2-177-03 «de blanco,» | Aplicada en el texto de cierre de §3.3; la cabecera de la Tabla 3.1 conserva «Blanco y soporte» (la tabla no se modifica en esta etapa) |
| RP2-177-04 y RP2-177-05 | Sin relación con estas dos publicaciones |

### Diferencia de paginación del ejemplar anotado (U04-N04)

- La nota de revisión (commit de referencia) describe un ejemplar con SHA-256 `291abe25…6eb30f8` y sitúa las observaciones en las páginas impresas 175 y 177 (PDF 176 y 178).
- El ejemplar sin seguimiento actualmente presente (`/home/dbaez/tesis_maestria/main_anotado.pdf`) tiene 202 páginas y SHA-256 `b17ef7143e600cba17eaa6b14a035a560b3c7cdb7bb4b0696fc769e36aac5fae`. No coincide con el descrito en la nota.
- En ese ejemplar, página impresa = página PDF − 1, y los pasajes aparecen una página antes:

| Contenido | Según la nota | Ejemplar actual (impresa / PDF) |
|---|---|---|
| Pasaje de Peña-Ancavil (§3.3) | impresa 175 / PDF 176 | impresa 174 / PDF 175 |
| Pasaje de Milli (§3.3) | impresa 177 / PDF 178 | impresa 176 / PDF 177 |
| Tabla 3.1 | impresa 177 | impresa 177 / PDF 178 |

- El ejemplar actual contiene 243 resaltados; los de las páginas PDF 175, 176, 177, 179 y 184 son de fecha 2026-12-11 (12:56–12:57). Solo se examinaron los tres que recaen sobre los pasajes auditados; son marcadores sin comentario textual.

## 5. Asuntos pendientes por falta de evidencia (lado de las fuentes)

| Registro | Cuestión | Qué se sabe | Qué no |
|---|---|---|---|
| U04-P01 | Implementación de Seasonal Naive semanal para h > 7 | La ecuación (3) y la descripción divergen para h > s. El RMSE idéntico en h = 1 y 7 y su aumento posterior son compatibles con la formulación recursiva y con un conjunto común de fechas objetivo | Qué implementación se ejecutó |
| U04-P02 | Disponibilidad temporal en Peña-Ancavil | El relleno se declara por bloques y usa observaciones posteriores al hueco | Si las entradas de cada origen usaron solo datos previos; si se puntuó contra la serie original o la rellenada; límites de hueco |
| U04-P03 | Significación en Peña-Ancavil | No hay pruebas, intervalos ni repeticiones publicadas | Si las diferencias LSTM–ARIMA (0,17–0,47 µg/m³) son estadísticamente significativas |
| U04-P04 | Resultados de Milli | Porcentajes y medianas recalculados desde la Tabla 5; cifras documentales reproducidas en el CSV de UCI | Contraste con resultados archivados: el archivo de Zenodo no los contiene; las medianas aparentes solo figuran en la Fig. 8 |

Otros límites de acceso:

1. **SINCA, estación 262:** HTTP 403 por dos vías. Los datos de la estación proceden del texto de la publicación.
2. **Título de los materiales complementarios de Milli:** código, `README` y registro Zenodo usan «Data Preprocessing and Data Leakage…»; el artículo publicado usa «Data Preprocessing and Evaluation Pitfalls…». La entrada bibliográfica del manuscrito usa el título publicado, que es el correcto.
3. **Terminología de fuga en el `README` de Milli:** califica la brecha entre exactitud aparente y real como «una forma de fuga de datos», contrario a lo que sostiene el artículo en las páginas 526, 532 y 540. El manuscrito sigue al artículo. Si se cita el código, debe evitarse esa equivalencia.
4. **DOI en el `README` de la rama `main`:** la insignia enlaza `10.5281/zenodo.23096833`, distinto del DOI de versión citado en la publicación (`…96834`). No se comprobó su naturaleza.

## 6. Asuntos estructurales señalados sin acción

1. La Tabla 3.1 no incluye una fila para Milli, aunque §3.3 le dedica un párrafo de resultados. Su evaluación pertenece a la etapa estructural pendiente; la tabla no se modifica.
2. La cabecera de la Tabla 3.1 conserva «Blanco y soporte» mientras el texto usa «variable objetivo». Mismo régimen.
3. En §3.3, la caracterización de la ventaja de LSTM como «estrecha» (U04-A08) es una interpretación propia sustentada. Convendría acompañarla de su magnitud y del hecho de que LSTM obtiene el menor RMSE en los cinco horizontes, para no atenuar el resultado publicado.

## 7. Recomendación de exposición equilibrada

Las dos publicaciones se exponen en §3.3 a partir de sus resultados comparativos, y en §3.5 como sustento de dos brechas. El contenido científico está bien sustentado. Para que la presentación refleje antes sus contribuciones que sus límites:

1. **Peña-Ancavil y col.** Enunciar primero el aporte: una comparación univariada y multihorizonte sobre dieciséis años de una serie oficial, con partición cronológica y selección por horizonte, en la que LSTM obtiene el menor RMSE en los cinco horizontes y ARIMA y SARIMA quedan cerca. Después, los dos límites que los propios autores declaran y que el manuscrito ya recoge: dificultad para reproducir máximos abruptos y objetivo definido sobre promedios por día calendario. La salvedad sobre el relleno conviene que figure como ausencia de documentación.
2. **Milli.** Enunciar primero el aporte: un diseño de un factor a la vez que separa el efecto del preprocesamiento del efecto del modelo, y la distinción entre fuga de información y desajuste del objetivo de evaluación. Después, los resultados ya presentes. Conviene añadir, si el autor lo considera pertinente, que los efectos de imputación y normalización dependen de la familia del modelo y que la mejor reconstrucción de faltantes no produjo el mejor pronóstico, porque ambos resultados son los que sustentan la recomendación de evaluar el preprocesamiento junto con el modelo.
3. **§3.5.** Separar la atribución de la referencia de persistencia (Milli) de la comparación entre LSTM y ARIMA/SARIMA (Peña-Ancavil).
4. **Términos conservados sin traducción automática:** *Seasonal Naive*, *series mode*, *input mode*, *forward fill* y *backward fill* pueden mantenerse en su forma original o traducirse de manera uniforme; se recomienda uniformidad y no mezcla.
