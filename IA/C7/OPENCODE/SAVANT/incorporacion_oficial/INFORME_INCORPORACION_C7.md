# Incorporación oficial de C7

**Fecha:** 5 de diciembre de 2026.
**Base oficial del manuscrito:** `21e0fcec736a0ab4f2209361de8505f2fdd97718`.
**Expediente aprobado:** `3969a94941cb4138f1f185f77455d32089ff2328`, `IA/C7/CODEX/consolidacion/`.

## Integridad
- `SHA256SUMS_C7_FINAL.txt`: las 31 huellas coinciden.
- `cotejar_consolidacion_c7.py`: 26 huellas de la entrega original, inventario, mecanismos, hipótesis, fuentes y 13 referencias idénticos; 28 afirmaciones preservadas y 14 altas; seis ecuaciones y etiquetas C7 idénticas.

## Incorporación
- Composición copiada a `capitulos/02_integracion_validacion.tex`: SHA-256 `673b046fd5928357d3ef92b4812f392574011233edfc4f5e7f3d42a27319db02`.
- Figura copiada a `figuras/fig_c7_riesgos_informacion.pdf`: SHA-256 `7e38716c49a8339a7c024bc015cd901d70dafec9683d8a1da5fd11a68d0a5797`.
- `REFERENCIAS_C7_FINAL.bib` anexado exactamente al final de `bibliografia/referencias.bib`.
- `capitulos/02_marco_teorico.tex`: inclusión modular de C7 después de C6.
- `ESTADO_TESIS.md`: entrada de C7 y tareas actualizadas.

## Compilación y cotejo
- Prueba reproducida con `compilar_prueba_c7.sh`: 171 páginas. Los 171 rasters a 55 ppp coinciden con `PRUEBA_COMPOSICION_C7_FINAL.pdf`; el SHA-256 difiere por metadatos (`ebcdb8df...` frente a `7e2f42fd...`).
- `cotejar_prueba_c7.py`: 248 etiquetas previas conservadas; fuentes, tablas y figuras previas preservadas; rasters de PDF 3–150 idénticos; registro sin referencias indefinidas, cajas fuera de medida o errores.
- Manuscrito oficial compilado con `latexmk -xelatex`: 171 páginas, SHA-256 `da1119aa2d68352c608cc6ef4cdc7b1955de1a32ca1e5cdc235c1ed0de2058d5`. Los 171 rasters a 55 ppp coinciden con la prueba aprobada. Persiste el aviso técnico conocido de `xdvipdfmx`; no hay errores, referencias indefinidas, desbordamientos ni caracteres ausentes.

## Resultados
- `verificacion/`: huellas, compilaciones, cotejos, avisos y diff del manuscrito.
