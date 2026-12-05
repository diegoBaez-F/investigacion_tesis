# Prueba de composición de C7

Se exportó el commit oficial `21e0fcec736a0ab4f2209361de8505f2fdd97718` a un directorio temporal. Se anexaron la inclusión modular, la figura vectorial y trece entradas bibliográficas. Compilación completa con XeLaTeX, Biber y latexmk. [Script](scripts/compilar_prueba_c7.sh)

| Elemento | Páginas impresas | Páginas PDF |
|---|---:|---:|
| §2.6, nueve páginas | 150–158 | 151–159 |
| (2.209), cadena física | 150 | 151 |
| (2.210)–(2.211), residuo y pérdida física | 151 | 152 |
| (2.212), valor de la información | 152 | 153 |
| Figura 2.27, riesgos óptimos y del ajuste | 153 | 154 |
| (2.213), elegibilidad | 154 | 155 |
| (2.214), promedio y varianza pareados | 155 | 156 |
| Referencias [59]–[71] | 167–168 | 168–169 |

La prueba completa tiene **169 páginas** y SHA-256 `cd7614a4a882afca42e3a9a643c7d5edb743d4b8d65355861ed98ef792ab08a3`. Se inspeccionaron las nueve páginas que contienen C7 y las dos con referencias nuevas mediante renderizado a 1110 píxeles de altura. La figura 2.27 sintetiza el ejemplo analítico con señal `b=1/2`; el panel de riesgo medio integra la aleatoriedad del ajuste e incluye una muestra nueva independiente. Se generó dos veces un PDF vectorial idéntico, con SHA-256 `3c4e4166315c38bbe539b28293257428ac57355b18612be73fc91656d0b80da9`. [Control de la figura](verificacion/figura.txt)

El cotejo confirma las **248 etiquetas previas** con número y página idénticos, identidad de fuentes, tablas, figuras y entradas bibliográficas anteriores, y rasters idénticos a 55 ppp en las páginas PDF 3–150. El índice añade el título de §2.6 y la paginación posterior al cierre del capítulo se desplaza. La portada PDF 1 y el índice PDF 2 se excluyeron de la prueba de identidad por raster. La pasada final presenta citas y referencias resueltas y carece de desbordamientos y caracteres ausentes. Permanecen los avisos preexistentes de Biber/Config.pm (228 y 307) y xdvipdfmx (objeto de página duplicado). Las solicitudes de repetición de las pasadas intermedias quedaron resueltas por latexmk. [Cotejo](verificacion/cotejo_prueba.txt), [Avisos](verificacion/avisos_compilacion.txt)

El PDF oficial conserva SHA-256 `a6e9402f71aaa106fa250340be96b40f9ec878ae8ea1c39dbfec2f74a08534bb`.
