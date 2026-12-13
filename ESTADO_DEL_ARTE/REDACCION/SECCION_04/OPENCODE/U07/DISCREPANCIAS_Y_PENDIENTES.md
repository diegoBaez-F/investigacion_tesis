# Discrepancias y pendientes — U07 (Bodnar et al. y Li et al.)

Commit auditado: `c90c218d7f17dc89539c325a1148fac9372c3b53`. Ninguna intervención se ha aplicado al manuscrito; todo lo que sigue requiere decisión y autorización del autor.

## 1. Correcciones necesarias en §3.4 (l. 133)

1. **Bodnar et al.: cifras computacionales y versión citada (`U07-05`, `U07-01`).**
   - El manuscrito consigna ≈1,1 s por hora de plazo en una GPU A100 y un cociente de 50 000, con el localizador «§3, pp. 3–5 y suplemento I.1, p. 40». Son los datos y la paginación de arXiv v3 (PDF p. 5).
   - La publicación de Nature, a la que remite `bodnar2025eaaurora`, consigna ≈0,6 s por hora de plazo en una sola A100 y del orden de 100 000 veces (p. 1182 impresa / PDF 3).
   - Opciones: (a) citar Nature y adoptar 0,6 s y cerca de 100 000, con localizador en la sección «Atmospheric chemistry and air pollution», pp. 1181–1182, y suplemento I.1, p. 39 impresa / PDF 40; (b) añadir una entrada bibliográfica del preprint y conservar las cifras actuales. Se recomienda (a) por corresponder a la publicación definitiva.
   - Caracterización del cociente: es correcto describirlo como estimación indirecta. Se obtiene del tiempo de inferencia de Aurora y del coste del IFS citado de Buizza et al. (2018), no de una medición de una corrida de CAMS.

2. **Bodnar et al.: alcance de las excepciones (`U07-03`).**
   - «Con excepciones a 12 horas y niveles altos» omite que la excepción de 12 horas abarca todas las especies de la capa baja de la atmósfera, incluidas las de material particulado en superficie, y que la de niveles altos se refiere al ozono.
   - Propuesta: «con excepción del ozono en la atmósfera alta y, a 12 horas, de todas las especies en la capa baja de la atmósfera».

3. **Li et al.: alcance del cronometraje (`U07-06`).**
   - «Cinco días de simulación» debe decir «un pronóstico global de cinco días» o «cinco días de pronóstico»: las ≈120 s son tiempo de inferencia.

4. **Li et al.: sesgos estacionales (`U07-09`).**
   - «Por estrato» no tiene referente en la fuente; proponer «en regiones y estaciones determinadas».
   - «Compartió» es más firme que la fuente para Europa: los autores escriben «may be partly inherited». Para el verano de Asia Oriental el sesgo común sí está documentado en la fig. S2 del anexo.
   - Propuesta: «presentó sesgos análogos, que los autores atribuyen de forma tentativa al ajuste con análisis CAMS».

5. **Entrada `bodnar2025eaaurora` (`U07-14`).**
   - `Vaughan, Anna` → `Allen, Anna` (Nature y Crossref).
   - Añadir `volume = {641}`, `number = {8065}` y `pages = {1180--1187}`.
   - Revisar `note`, que remite al preprint como fuente de la paginación.

## 2. Adiciones opcionales (decisión del autor)

- **Li et al., resultado frente al análisis CAMS.** El manuscrito solo recoge la validación con estaciones. El trabajo informa además que el pronóstico de CAMS conserva un NRMSE menor que Aurora a todos los plazos frente a su propio análisis, mientras Aurora muestra menor error porcentual hasta unas 72 h (p. 4 impresa / PDF 5; fig. 1). Sobre China, el NRMSE de Aurora (0,25) no mejora el del análisis CAMS (0,24). Incorporarlo daría una imagen más completa del contraste (`U07-08`).
- **Li et al., GEOS-CF.** Comparador independiente sobre China, ausente en el pasaje (`U07-07`).
- **Li et al., suavizado por regiones.** El suavizado es marcado en Norteamérica y Europa y no apreciable en Asia Oriental (tabla T1 del anexo) (`U07-10`).

## 3. Discrepancias internas de las fuentes (no trasladar a la prosa)

| Discrepancia | Detalle | Tratamiento propuesto |
| --- | --- | --- |
| Bodnar et al., porcentajes agregados | Texto principal: 95 % competitivo, 74 % igual o mejor. Suplemento I.1 y fig. I18: 96 % y 76 %. Idéntico en arXiv v3 y Nature, sin explicación. Denominador no definido | Conservar 74 % y 89 % con localizador en p. 1182; registrar la diferencia |
| Bodnar et al., periodo de prueba | Texto principal: mayo–noviembre de 2022. Suplemento C.4 y leyendas: junio–noviembre de 2022 | Conservar la versión del suplemento, usada en las figuras |
| Bodnar et al., tormenta de polvo de Irak | El texto califica la predicción de precisión «similar» a CAMS. La fig. I21 imprime RMSE de 45 frente a 18, 105 frente a 76 y 79 frente a 51 µg m⁻³ | No citado en el manuscrito; tenerlo presente si se incorpora el caso |
| Bodnar et al., persistencia | El suplemento afirma que Aurora supera a la persistencia en todas las variables y plazos; la fig. I20 solo la ilustra a 3 días, frente a la mejor de 72 h y 84 h | No usar la afirmación más allá de lo ilustrado |
| Li et al., periodo de ajuste | Li sitúa los datos de ajuste entre 2015 y 2022; Bodnar et al. documentan octubre de 2017 a mayo de 2022, más reanálisis 2003–2021 | No reproducir la fecha de Li |
| Documentación de Aurora | Describe «Aurora 0.4° Air Pollution» como derivada de «Aurora 0.25° Pretrained»; el suplemento de Bodnar et al. documenta una versión preentrenada con paso de 12 h y una etapa previa con el reanálisis | Indeterminado; no zanjarlo en la memoria |

## 4. Ecos fuera del alcance de U07

- **Tabla 3.2 (l. 149).** La celda «inferencia *Aurora* ≈1,1 s/h (A100)» hereda la corrección del punto 1. GEOS-CF no figura entre los verificadores. Pendiente de la decisión estructural sobre la tabla (`U07-11`, `U07-12`).
- **§3.5 (l. 165).** «Menor variabilidad espacial» es un resultado global presentado junto a un resultado sobre China (`U07-13`). Pendiente de la revisión estructural.

## 5. Aspectos indeterminados

1. Denominador de los porcentajes de la fig. 2 de Bodnar et al. y causa de la diferencia entre texto principal y suplemento.
2. Condiciones y motivo del cambio entre 1,1 s / 50 000 (preprint) y 0,6 s / 100 000 (Nature). Coste del IFS empleado, que requiere Buizza et al. (2018), no consultado.
3. Nombre y versión exactos del punto de control usado por Li et al.; plazos que alimentan sus series diarias y la validación con estaciones; alcance interno de las 120 s.
4. Origen de la fecha de 2015 en Li et al.
5. Resultados de Aurora para composición atmosférica separados de las variables meteorológicas.
6. Comparación directa entre 0,6 s por hora de plazo (A100, Nature) y 120 s por cinco días (A6000, Li et al.): no publicada; los dispositivos y los entornos difieren. No reconstruir un cociente.

## 6. Limitaciones de esta auditoría

- Las figuras del anexo de Li se leyeron sobre una conversión a PDF del `.docx`; los valores no citados en el texto de Li son lecturas visuales aproximadas.
- No se consultaron Buizza et al. (2018), Harder et al. (2026), Inness et al. (2019) ni el código y los pesos de Aurora.
- No se examinaron los expedientes de Codex ni otras unidades (U01–U06).
