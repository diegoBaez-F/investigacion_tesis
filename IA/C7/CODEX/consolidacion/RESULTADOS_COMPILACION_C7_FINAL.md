# Compilación y cotejo de la composición final de C7

La prueba usa una exportación Git limpia de la base oficial 21e0fcec736a0ab4f2209361de8505f2fdd97718. En ella se incorporaron la fuente modular de C7, la figura vectorial candidata y las trece referencias propuestas. Se compiló con XeLaTeX, Biber y latexmk. No se recompiló el manuscrito oficial. [Script de compilación](scripts/compilar_prueba_c7.sh)

| Elemento | Impresa | PDF |
|---|---:|---:|
| §2.6 | 150–160 | 151–161 |
| (2.209), cadena física | 150 | 151 |
| (2.210), corrección residual | 151 | 152 |
| (2.211), pérdida física | 152 | 153 |
| (2.212), valor de la información | 153 | 154 |
| (2.213), elegibilidad | 154 | 155 |
| Figura 2.27, riesgos óptimos y ajustados | 154 | 155 |
| (2.214), varianza pareada | 156 | 157 |
| Entradas nuevas [59]–[71] | 169–170 | 170–171 |

El PDF completo tiene 171 páginas. SHA-256: 7e2f42fd0d0c54f325ad0403fc3b4d48c5a143481ee8320d3fece62c6e5cf14c.

- El cotejo con el manuscrito oficial conserva 248 etiquetas por número y página, y las páginas PDF 3–150 tienen rasters idénticos a 55 ppp. Se preservaron las fuentes, figuras, tablas y entradas bibliográficas anteriores. La portada y el índice quedan fuera del cotejo por raster; en la prueba el índice recoge §2.6 y la nueva paginación de los capítulos siguientes.
- Se inspeccionaron visualmente las once páginas de C7, incluida la figura, y las dos páginas con las referencias de C7. La revisión inicial detectó una línea remanente antes del cierre. Se suprimió una frase redundante y se recompiló. Las únicas diferencias de esa pasada, dentro de las páginas sometidas a inspección, corresponden a PDF 160–161, ambas reinspeccionadas.
- Las citas y referencias cruzadas se resolvieron y la pasada final carece de desbordamientos, caracteres ausentes y avisos nuevos. Permanecen los avisos técnico-preexistentes de Biber/Config.pm en líneas 228 y 307 y de xdvipdfmx por objeto de página duplicado. [Avisos](verificacion/avisos_compilacion.txt) · [Cotejo](verificacion/cotejo_prueba.txt).
- Respecto de la prueba inicial de C7, la composición final añade dos páginas. Los seis entornos de ecuación numerada son idénticos al original, se conserva el número de figura y se añade el cruce en su panel (b). Los desarrollos nuevos se presentan mediante fórmulas sin numerar. Las referencias nuevas mantienen la secuencia [59]–[71], con un localizador adicional a Wilks [29], ya incluido en el manuscrito.
- El generador de la figura produce el mismo PDF en dos ejecuciones de Python 3 con Matplotlib 3.5.1 y NumPy 1.21.5, usando los paquetes del sistema con la opción \`-s\`. SHA-256 de la figura: 7e38716c49a8339a7c024bc015cd901d70dafec9683d8a1da5fd11a68d0a5797.
