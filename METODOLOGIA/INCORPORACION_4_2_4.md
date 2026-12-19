# Incorporación de §4.2.4. Incendios, aerosoles y observaciones satelitales

19 de diciembre de 2026. El investigador aprueba la propuesta con ajustes editoriales. Se incorpora la redacción aprobada en la memoria y se mantiene pendiente la validación independiente.

## Decisiones aprobadas

- Se conserva la introducción y el párrafo de FIRMS, con las citas de documentación primaria de archivo y atributos VIIRS.
- Se retira íntegramente el párrafo sobre PyroTrack. El patrimonio experimental de seguimiento de incendios, el fundamento FEDS de Chen et al. (2022) y la distinción entre productos originales y derivados propios permanecen en el expediente para una eventual utilización en §4.4.2.
- Se conserva GFAS v1.2 y se simplifica la enumeración de variables y unidades. Los flujos de gases y partículas, la densidad de potencia radiativa y las estimaciones de alturas de inyección se enuncian brevemente. Las unidades de masa y FRP, además de la documentación de los campos realmente utilizados, se preservan en la propuesta.
- Se mantienen MOD04_L2 y MYD04_L2 y la resolución nominal de 10 km. Se elimina la mención a los gránulos de cinco minutos. No se atribuye ninguna colección exacta; queda pendiente el cotejo de los nombres o atributos originales de los HDF y de sus DOI correspondientes.
- Se conservan las dimensiones nominales en el nadir de los píxeles de NO₂ y CO de TROPOMI antes y después del cambio de agosto de 2019. Se simplifica la última oración a las comparaciones ejecutadas en julio de 2019 y septiembre de 2024. Los flujos de procesamiento RPRO/OFFL, la colección y los procesadores utilizados permanecen en el expediente.
- No se incorporan tablas ni figuras.

## Referencias incorporadas

| Clave | Fuente verificada |
|---|---|
| `nasafirmsviirs` | NASA FIRMS, README de descarga de archivos de fuego activo. |
| `nasafirmsviirsatributos` | NASA FIRMS, documentación de atributos VIIRS, incluida FRP. |
| `cams2022gfas` | CAMS GFAS, DOI 10.24381/a05253c7. |
| `nasamodis04l2` | NASA MODIS Atmosphere Science Team, referencia oficial de la familia MOD04_L2/MYD04_L2; sin atribución de DOI específico de colección. |
| `esa2021tropomino2` | Producto TROPOMI NO₂ versión 02, DOI 10.5270/S5P-9bnp8q8. |
| `esa2021tropomico` | Producto TROPOMI CO versión 02, DOI 10.5270/S5P-bj3nry0. |

El título descriptivo de la página de atributos de FIRMS identifica la documentación técnica sin atribuir un DOI a un producto NRT diferente del archivo histórico. El artículo de Chen et al. se conserva como referencia reservada, sin añadirlo a la bibliografía del manuscrito en esta etapa.

## Preservación y pendientes

Se preserva byte a byte [PROPUESTA_4_2_4.md](PROPUESTA_4_2_4.md), SHA-256 `0e0e120db851ab3d42561b4cd35e5f9bd8aafbf3b2ee6d5208d7ecf5d18cee37`. El expediente conserva los detalles de procedencia, resolución, cobertura y aplicaciones comprobadas, incluidos los productos derivados y los pendientes de cluster. La colección exacta de MODIS deberá identificarse antes de adoptar una cita de DOI de colección. La validación independiente queda pendiente. MADES y sincronización con cluster permanecen aplazadas. No se inicia §4.2.5.


## Verificación editorial y compilación

Base de la memoria `e000dee`. El cambio en `capitulos/03_metodologia.tex` consta de 13 líneas añadidas exclusivamente en §4.2.4. Se comprobó la igualdad byte a byte de las demás secciones y la preservación íntegra de las entradas bibliográficas anteriores.

Compilación con XeLaTeX/Biber mediante latexmk en copia aislada: 217 páginas y 140 referencias. Citas [135]–[140] resueltas; las 134 precedentes conservan su numeración y texto extraído normalizado. Cinco Overfull, 69 Underfull y aviso preexistente xdvipdfmx; sin nuevos avisos relevantes. Se inspeccionaron las páginas impresas 190–191 y 215–216 (PDF 191–192 y 216–217). Se evitó la separación de las dimensiones de píxel TROPOMI entre líneas o páginas. La referencia genérica de MODIS se compuso con un título breve para evitar un desbordamiento de línea. No se añadieron ecuaciones, figuras ni tablas.

| Archivo | SHA-256 |
|---|---|
| `capitulos/03_metodologia.tex` | `0bc8c62dbf2902b7917d5956625f013b98162ddf7eebe87fe895b9eb47f9884c` |
| `bibliografia/referencias.bib` | `e6010efd712adf8a2ee9ab5f8e579eec412a1e78faf3107c6f323279d9a0798d` |
| `main.pdf` | `f0d66106e3649d16c73fd7944a85b3ae2fd3d7456ab468a5b6e48b4d2fba9d3d` |
| `main_anotado.pdf` | `369287ee80d4225c4e076e602bc2cc91d54c073895ed1c4b952631696218d398` |

El PDF anotado personal se mantiene intacto y fuera de Git.
