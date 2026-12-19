# Incorporación de §4.2.3. Observaciones meteorológicas y productos de análisis y reanálisis

19 de diciembre de 2026. El investigador aprueba la propuesta con tres ajustes editoriales. La redacción queda incorporada en la memoria; la validación independiente se mantiene pendiente.

## Decisiones aprobadas

1. Título «Observaciones meteorológicas y productos de análisis y reanálisis».
2. En GDAS/FNL, «con resolución temporal de seis horas».
3. «Para el cálculo de retrotrayectorias mediante HYSPLIT se utilizaron campos meteorológicos del archivo GDAS1 de NOAA, con resolución espacial de 1° e intervalo temporal de tres horas».

Se conserva el resto de la redacción aprobada. La numeración visible es 4.2.3 mediante una reserva temporal del número de MADES (4.2.2); el ajuste de contador se retirará al incorporar MADES.

## Referencias incorporadas

| Número | Clave estable | Fuente |
|---|---|---|
| [130] | `meteostatdatos` | Catálogo de la estación 86218 de Meteostat |
| [131] | `meteostatquality` | Documentación Meteostat sobre calidad y relleno de modelos |
| [132] | `hersbach2018era5single` | Producto horario ERA5 de niveles únicos, DOI 10.24381/cds.adbb2d47 |
| [133] | `ncep2015gdasfnl` | Archivo NCEP GDAS/FNL, DOI 10.5065/D65Q4T4Z |
| [134] | `noaaarlgdas1` | Archivo GDAS1, documentación NOAA ARL |

Las referencias de software Meteostat 1.6.8 y el artículo científico de ERA5 permanecen en el expediente como reservas técnica y científica, según la propuesta. Las cinco referencias incorporadas mantienen los localizadores y la procedencia registrados en el documento original.

## Preservación y verificación

| Archivo | SHA-256 |
|---|---|
| `capitulos/03_metodologia.tex` | `047ee9b52277c2095c2c06e13032fa8be7d5f0b07bb164aa31b68404e642f383` |
| `bibliografia/referencias.bib` | `ec0646a44453121aff6c161baba162a03464129ed96766868fa5979b2f4ea33c` |
| `main.pdf` | `93a8f4db9ed5e3c8967d9bb641c6f38e60b632aaad85e277f481e2fe882afd1b` |
| `main_anotado.pdf` | `369287ee80d4225c4e076e602bc2cc91d54c073895ed1c4b952631696218d398` |
| [PROPUESTA_4_2_3.md](PROPUESTA_4_2_3.md) | `359ba513b22b985d0d2684d5f229d79226edd87eb328f6c220f4f6bd8234360d` |

- Base de la memoria `e684f76`. Las secciones anteriores y posteriores se conservan byte a byte al retirar el bloque añadido de 14 líneas; la bibliografía previa se conserva íntegramente. El PDF personal queda fuera de Git.
- Compilación XeLaTeX/Biber satisfactoria mediante latexmk en copia aislada. PDF de 216 páginas, 134 referencias, numeración automática [130]–[134] y las 129 referencias anteriores idénticas (comparación de texto normalizado, incluidos sus números). Se conservan cinco Overfull, 69 Underfull y el aviso preexistente xdvipdfmx, sin nuevos avisos relevantes.
- Inspección visual de las páginas impresas 189–190 y 214–215 (PDF 190–191 y 215–216). Se verificó además la composición de la revisión editorial previa de §4.3.3 en las páginas impresas 196–199, sin modificarla. Ecuaciones 4.1–4.10, Figuras 4.1–4.3 y Tablas 4.1–4.3 conservan su numeración.
- Continúan pendientes la validación independiente de §4.2.3 y las comprobaciones de cobertura, procedencia, versiones y disponibilidad temporal de los insumos en cluster descritas en la propuesta original. MADES sigue aplazada. No se inicia §4.2.4 ni se modifica §4.3.4.
