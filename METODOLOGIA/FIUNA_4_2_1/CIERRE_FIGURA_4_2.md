# Cierre de la Figura 4.2 de la memoria

19 de diciembre de 2026. El investigador aprobó la composición cartográfica elaborada por Antigravity, con mapa principal de la red del LME–FIUNA y recuadro del contexto nacional y regional. La figura sustituye la versión provisional de tres paneles recuperada en `3a82e0b`. Los mapas y generadores anteriores permanecen en sus expedientes e historial.

## Artefactos aprobados y reproducibilidad

| Archivo | SHA-256 |
|---|---|
| `fig_04_estaciones_fiuna.pdf` | a0a8fd1773e93575a3b0400a6f9a16cac243af543338f78fd2d248225dc9e95c |
| `fig_04_estaciones_fiuna_preview.png` | fff9c589b4124fd2b404baf10d1583a447ebc935319ac037aac0812b225ad57b |
| `generar_fig_04_estaciones_fiuna.py` | 8f5385f383fe26ff0fbfd96ae5b536c6deef6bb8488adae7aa4440d9a3bbc96d |
| `datos_fig_04_estaciones_fiuna/estaciones_fiuna.tsv` | ce5f19acde08325ebf598a8e8a324f5adf123af181240dce1643bc0795cb9ff6 |
| `datos_fig_04_estaciones_fiuna/cartografia.geojson` | efc7e8cd4cf10d5f7b8c91c3ae68a028de4631f7a165407c24f1f8199ccb32da |

Se copiaron los tres originales de Antigravity byte a byte. Se congelaron los insumos exactos previamente conservados en la memoria para que el generador los resuelva mediante su primera opción de ruta, relativa a su propio directorio. El TSV coincide con `estaciones_fiuna.tsv` del expediente anterior. La cartografía coincide con la utilizada en la última composición provisional de tres paneles. A partir de estos insumos el generador reprodujo el PDF aprobado byte a byte con Matplotlib 3.10.1, tanto en una copia aislada como en este directorio.

Desde este directorio, con Python y Matplotlib instalados:

~~~bash
MPLCONFIGDIR=/tmp/fiuna_fig42_mpl python3 generar_fig_04_estaciones_fiuna.py --output /tmp/fig_04_estaciones_fiuna.pdf
~~~

Para la compilación de la memoria se copia el mismo PDF vectorial a `figuras/fig_04_estaciones_fiuna.pdf`; el generador se conserva también en `scripts/` con sus insumos locales ya versionados.

## Georreferenciación y leyenda

El script carga los once identificadores, nombres, coordenadas WGS 84 y clases de la tabla archivada, sin cambiar los puntos de estación. Se comparó cada fila con la Tabla 4.1 vigente en LaTeX. Los 11 identificadores, latitudes, longitudes, nombres cortos y clasificación coinciden exactamente. Nueve estaciones de tráfico, una de fondo urbano (9, Ñu Guasu) y una de fondo rural (11, Cerrito). Se mantienen las coordenadas asociadas al depósito de 2026; la otra ubicación documentada de Cerrito se conserva en la nota al pie y en los expedientes anteriores.

El mapa utiliza una fuente cartográfica común Natural Earth, escala 1:10 millones, coordenadas geográficas WGS 84. Las capas y huellas de origen se preservaron en la rectificación de la primera revisión personal (memoria `3a82e0b`, `notas/primera_revision_personal_metodologia.md`). Son los límites internacionales de Natural Earth, sus polígonos administrativos de primer orden e hidrografía. El código de Antigravity aplica selección de tramos hidrográficos y recortes visuales al mapa principal y al recuadro regional. No modifica las coordenadas de los receptores. El mapa identifica las fronteras, ríos Paraguay y Pilcomayo, divisiones departamentales y capital, norte, escalas de 10 y 200 km, clasificación y dominio principal. Su cartografía es generalizada a la escala declarada; no se utiliza para atribuir clasificación instrumental o ubicación exacta por calle.

La leyenda de la Figura 4.2 se adecuó a la nueva composición de mapa principal y recuadro regional. El cuerpo textual de §4.1 y §4.2.1, las hipótesis y la Tabla 4.1 siguen intactos. Se ajustó únicamente el salto de página de un párrafo para evitar una línea aislada.

## Verificación y cierre

El PDF aprobado es vectorial (una página de 489,6 × 457,2 pt, sin imágenes rasterizadas según pdfimages). Se verificó su integración a 16 cm de anchura en la página impresa 188, con rótulos de las once estaciones, clasificación, elementos cartográficos y fuente legibles. Se inspeccionaron las páginas PDF 187–190 (impresas 186–189). XeLaTeX y Biber compilaron satisfactoriamente 205 páginas, con las mismas 129 referencias y main.bbl idéntico. Persisten los avisos anteriores de composición (5 Overfull, 69 Underfull) y xdvipdfmx, sin nuevos avisos relevantes.

PDF final SHA-256 `73ede399e3a4de7affd01c0e3eef4bec7eb51636ea95344c0494ff4f7e4950ae`. PDF anotado personal preservado SHA-256 `369287ee80d4225c4e076e602bc2cc91d54c073895ed1c4b952631696218d398`.

Se cierra la primera revisión personal de §4.1 y §4.2.1 con la nueva Figura 4.2 aprobada. Se mantienen como cuestiones diferidas la fundamentación bibliográfica del diseño y la verificación del emplazamiento 4, según el registro de revisión. La revisión de §4.3.1 es independiente y permanece pendiente, y §4.2.2 continuará aplazada hasta recuperar el acceso a cluster. No se modificaron esos expedientes ni se iniciaron investigaciones o experimentos.
