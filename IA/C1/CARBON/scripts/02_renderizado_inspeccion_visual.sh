#!/usr/bin/env bash
set -euo pipefail

# Renderizado de solo lectura de sumarios y pasajes clave en ejemplares escaneados
# o con OCR imperfecto hacia /home/dbaez/investigacion_tesis/IA/C1/CARBON/extracciones/renders_visuales/

LIB="/home/dbaez/biblioteca_tesis/inteligencia_artificial"
OUT="/home/dbaez/investigacion_tesis/IA/C1/CARBON/extracciones/renders_visuales"
mkdir -p "$OUT/tocs" "$OUT/interior"

# 1. Sumarios (150 dpi)
pdftoppm -png -r 150 -f 3  -l 8  "$LIB/01_probabilidad_estadistica/Williams1991.pdf" "$OUT/tocs/Williams1991_toc"
pdftoppm -png -r 150 -f 8  -l 11 "$LIB/01_probabilidad_estadistica/Grimmett2001.pdf" "$OUT/tocs/Grimmett2001_toc"
pdftoppm -png -r 150 -f 8  -l 11 "$LIB/02_series_temporales/Brockwell1987.pdf"       "$OUT/tocs/Brockwell1987_toc"
pdftoppm -png -r 150 -f 3  -l 10 "$LIB/02_series_temporales/Hamilton1994.pdf"        "$OUT/tocs/Hamilton1994_toc"
pdftoppm -png -r 150 -f 12 -l 18 "$LIB/02_series_temporales/Fan2005.pdf"             "$OUT/tocs/Fan2005_toc"

# 2. Pasajes interiores de verificación de contenido y paginación (150 dpi)
# Williams (1991): §8.4-8.5, Cap. 9 completo y §10.1-10.2 (pp. 80-95 -> PDF 94-109)
pdftoppm -png -r 150 -f 94  -l 109 "$LIB/01_probabilidad_estadistica/Williams1991.pdf" "$OUT/interior/Williams1991_ch8_10"

# Grimmett & Stirzaker (2001): §7.9, §8.1-8.2, §9.1, §9.5
pdftoppm -png -r 150 -f 354 -l 357 "$LIB/01_probabilidad_estadistica/Grimmett2001.pdf" "$OUT/interior/Grimmett2001_s7_9"
pdftoppm -png -r 150 -f 371 -l 376 "$LIB/01_probabilidad_estadistica/Grimmett2001.pdf" "$OUT/interior/Grimmett2001_s8_1_2"
pdftoppm -png -r 150 -f 386 -l 388 "$LIB/01_probabilidad_estadistica/Grimmett2001.pdf" "$OUT/interior/Grimmett2001_s9_1"
pdftoppm -png -r 150 -f 404 -l 410 "$LIB/01_probabilidad_estadistica/Grimmett2001.pdf" "$OUT/interior/Grimmett2001_s9_5"

# Brockwell & Davis (1987): §1.2-1.5, §1.7*, §2.7, §7.1-7.3, §11.1-11.2
pdftoppm -png -r 150 -f 19  -l 25  "$LIB/02_series_temporales/Brockwell1987.pdf" "$OUT/interior/Brockwell1987_s1_2_3"
pdftoppm -png -r 150 -f 42  -l 44  "$LIB/02_series_temporales/Brockwell1987.pdf" "$OUT/interior/Brockwell1987_s1_5_fin"
pdftoppm -png -r 150 -f 48  -l 50  "$LIB/02_series_temporales/Brockwell1987.pdf" "$OUT/interior/Brockwell1987_s1_7"
pdftoppm -png -r 150 -f 73  -l 76  "$LIB/02_series_temporales/Brockwell1987.pdf" "$OUT/interior/Brockwell1987_s2_7"
pdftoppm -png -r 150 -f 222 -l 225 "$LIB/02_series_temporales/Brockwell1987.pdf" "$OUT/interior/Brockwell1987_s7_1"
pdftoppm -png -r 150 -f 238 -l 240 "$LIB/02_series_temporales/Brockwell1987.pdf" "$OUT/interior/Brockwell1987_s7_3_fin"
pdftoppm -png -r 150 -f 402 -l 406 "$LIB/02_series_temporales/Brockwell1987.pdf" "$OUT/interior/Brockwell1987_s11_1"
pdftoppm -png -r 150 -f 416 -l 418 "$LIB/02_series_temporales/Brockwell1987.pdf" "$OUT/interior/Brockwell1987_s11_2_fin"

# Hamilton (1994): §3.1, §4.1, §10.1-10.2, §10.5, §22.1-22.2
pdftoppm -png -r 150 -f 57  -l 61  "$LIB/02_series_temporales/Hamilton1994.pdf" "$OUT/interior/Hamilton1994_s3_1"
pdftoppm -png -r 150 -f 86  -l 90  "$LIB/02_series_temporales/Hamilton1994.pdf" "$OUT/interior/Hamilton1994_s4_1"
pdftoppm -png -r 150 -f 271 -l 275 "$LIB/02_series_temporales/Hamilton1994.pdf" "$OUT/interior/Hamilton1994_s10_1"
pdftoppm -png -r 150 -f 279 -l 281 "$LIB/02_series_temporales/Hamilton1994.pdf" "$OUT/interior/Hamilton1994_s10_2_fin"
pdftoppm -png -r 150 -f 293 -l 299 "$LIB/02_series_temporales/Hamilton1994.pdf" "$OUT/interior/Hamilton1994_s10_5"
pdftoppm -png -r 150 -f 691 -l 699 "$LIB/02_series_temporales/Hamilton1994.pdf" "$OUT/interior/Hamilton1994_s22_1_2"

# Fan & Yao (2005): §1.4-1.5, §2.1, §2.6
pdftoppm -png -r 150 -f 31  -l 38  "$LIB/02_series_temporales/Fan2005.pdf" "$OUT/interior/Fan2005_s1_4_5"
pdftoppm -png -r 150 -f 46  -l 54  "$LIB/02_series_temporales/Fan2005.pdf" "$OUT/interior/Fan2005_s2_1"
pdftoppm -png -r 150 -f 84  -l 90  "$LIB/02_series_temporales/Fan2005.pdf" "$OUT/interior/Fan2005_s2_6"

echo "Renderizado completado en $OUT"
