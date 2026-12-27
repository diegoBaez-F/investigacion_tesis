# Recuperación del manuscrito congelado

El archivo `tesis_3fd9502.tar.gz` es una exportación del árbol Git, con rutas relativas a su raíz. Contiene el preámbulo, la bibliografía, apuntes versionados, los ocho archivos del capítulo 2 y el resto de la tesis con sus recursos. `arbol_git.txt` conserva modos, tipos y huellas de objetos. `commit.txt` y `verificacion.txt` identifican el commit, árbol, referencia local y herramientas de la restauración. El artefacto `manuscrito_local_3fd9502.pdf` es la copia del PDF que se encontraba en la raíz del repositorio en el momento de preservación. El archivo TAR preserva el contenido versionado. El historial Git se consulta en el repositorio original o en una copia autorizada que contenga el commit.

## Extracción y compilación en una carpeta nueva

```bash
paquete=/home/dbaez/investigacion_tesis/MARCO_TEORICO/REESTRUCTURACION_PROPUESTA
(cd "$paquete" && sha256sum -c SHA256SUMS.txt)
restauracion=$(mktemp -d /tmp/tesis-3fd9502.XXXXXX)
tar -xzf "$paquete/preservacion/tesis_3fd9502.tar.gz" -C "$restauracion" &&
  cd "$restauracion/tesis_3fd9502" &&
  latexmk -xelatex -interaction=nonstopmode -halt-on-error main.tex
```

La prueba usó XeLaTeX, Biber y Latexmk del entorno registrado. Los metadatos del PDF pueden cambiar de una compilación a otra. Las pp. PDF 7–165 son el capítulo 2 completo de la base, hasta la última página del capítulo antes del comienzo del capítulo 3. El PDF local preservado permite consultar esas páginas de inmediato, sin compilar.

```bash
pdftotext -f 7 -l 165 "$paquete/preservacion/manuscrito_local_3fd9502.pdf" "$restauracion/original-cap2.txt"
pdftotext -f 7 -l 165 main.pdf "$restauracion/reconstruido-cap2.txt"
cmp "$restauracion/original-cap2.txt" "$restauracion/reconstruido-cap2.txt"
```

Los índices de estructuras, citas, recursos y referencias se pueden volver a generar sobre el expediente mediante `inventariar.py` una vez que la restauración está compilada. El script escribe sus índices junto a su ubicación y lee fuentes y auxiliares de la ruta pasada como argumento.

```bash
python3 "$paquete/inventariar.py" "$restauracion/tesis_3fd9502"
```
