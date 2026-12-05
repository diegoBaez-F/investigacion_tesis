# Cotejo bibliográfico de C3

**Fecha:** 5-dic-2026. **Alcance:** localizadores de C3 pendientes en la validación de Antigravity, entrada de Hastie 2009 y verificación de `SHA256SUMS_C3.txt`. Las extracciones literales están en `brockwell2016_pendientes.txt`, `shumway2011_pendientes.txt`, `seinfeld2016_pendientes.txt` y `wilks2006_p278_F04.txt`, en este mismo directorio.

## 1. Brockwell y Davis (2016)

| Uso en C3 | Localizador impreso / PDF | Contenido verificado |
|---|---|---|
| Alisamiento exponencial simple | p. 23 / PDF 38, §1.5.1 | Ecuaciones (1.5.6)--(1.5.8): media móvil unilateral y recursión exponencial \( \hat m_t=\alpha X_t+(1-\alpha)\hat m_{t-1} \). |
| Pronóstico ARMA y error de pronóstico | pp. 93--94 / PDF 106--107, §3.3 | Ecuaciones (3.3.15)--(3.3.19): representación \(X_{n+h}=\sum\psi_j Z_{n+h-j}\), predictor, error y varianza \(\tilde\sigma^2(h)=\sigma^2\sum\psi_j^2\). |
| Regresión con errores ARMA | pp. 184--185 / PDF 195--196, §6.6 | Ecuaciones (6.6.1)--(6.6.8): modelo \(Y_t=x_t'\beta+W_t\), \(\phi(B)W_t=\theta(B)Z_t\), OLS, GLS y covarianzas. |
| Modelo en espacio de estados | pp. 260--261 / PDF 269--270, §9.1 | Ecuaciones (9.1.1)--(9.1.4): ecuación de observación \(Y_t=G_tX_t+W_t\), de estado \(X_{t+1}=F_tX_t+V_t\), y formas funcionales. |
| Holt--Winters | p. 314 / PDF 322, §10.2.1 | Ecuaciones (10.2.1)--(10.2.2): pronóstico plano \(P_nY_{n+h}=\hat m_n\) y con tendencia \(\hat a_n+\hat b_nh\). |

## 2. Shumway y Stoffer (2011)

| Uso en C3 | Localizador impreso / PDF | Contenido verificado |
|---|---|---|
| Varianza de la media muestral y Bartlett | p. 28 / PDF 41, §1.6 | Ecuación (1.33): \(\operatorname{var}(\bar x)=\frac1n\sum_{h=-n}^{n}(1-|h|/n)\gamma_x(h)\). |
| Ecuación de estado y de observación | pp. 319--320 / PDF 330--331, §6.1 | Ecuaciones (6.1)--(6.4): \(x_t=\Phi x_{t-1}+w_t\), \(y_t=A_tx_t+v_t\), con entradas \(u_t\). |
| Forma de espacio de estados ARMAX | p. 355 / PDF 366, §6.6.1 | Ecuaciones (6.105)--(6.108): ARMAX \(y_t=\Upsilon u_t+\sum\Phi_jy_{t-j}+\sum\Theta_kv_{t-k}+v_t\) y su representación de estados. |

## 3. Seinfeld y Pandis (2016)

| Uso en C3 | Localizador impreso / PDF | Contenido verificado |
|---|---|---|
| Caja euleriana con altura de mezcla variable | pp. 1016--1017 / PDF 1044--1045, §25.2.1 | Ecuaciones (25.10)--(25.14): balance de masa, \(H\,\mathrm dc_i/\mathrm dt=(c_{ai}-c_i)\,\mathrm dH/\mathrm dt\) para crecimiento, y ecuaciones de caja con incorporación. |
| Subsidencia | — | El texto consultado no introduce una velocidad de subsidencia \(w_i\). La extensión \(e_h=\mathrm dh/\mathrm dt-w_i\) y el término \(\max(e_h,0)\) son reconstrucción propia del manuscrito, no una cita literal de Seinfeld--Pandis. |

## 4. Wilks (2006) y el alcance de F-04

| Uso en C3 | Localizador impreso / PDF | Contenido verificado |
|---|---|---|
| Habilidad de pronóstico y referencias | p. 259 / PDF 278, §7.1.4 | Define *forecast skill* respecto de referencias: climatología, persistencia o pronósticos aleatorios; presenta la puntuación genérica (7.4). |
| Climatología por fase y cuantiles | — | La página citada no trata climatología por fase ni la correspondencia entre un cuantil y una pérdida tipo pinball. La cita respalda la climatología como referencia, no la extensión por fase ni la formulación cuantílica. **F-04 confirmado.** |

## 5. Entrada de Hastie 2009

- El PDF local es la segunda edición de *The Elements of Statistical Learning* (Springer Series in Statistics; 764 páginas; página de título «Second Edition»). La entrada propuesta `hastie2009c3` tiene título, edición, año y editorial correctos.
- La clave no colisiona con `bibliografia/referencias.bib` ni con las claves existentes de la tesis. `referencias.bib` contiene `seinfeld2016`, `shumway2011`, `brockwell2016` y `wilks2006`, pero no una entrada de Hastie.
- Mejora opcional de consistencia: añadir `location={New York}` e `isbn={978-0-387-84857-0}`. No es necesario para compilar.

## 6. Verificación de integridad

`sha256sum -c SHA256SUMS_C3.txt` desde `IA/C3/CODEX/` devuelve «La suma coincide» para los 12 archivos listados: `AUDITORIA_MATEMATICA_BIBLIOGRAFICA_C3.md`, `INFORME_FINAL_C3.md`, `INVESTIGACION_CONSOLIDADA_C3.md`, `COMPOSICION_C3.tex`, `REGISTRO_AFIRMACIONES_C3.tsv`, `RESULTADOS_VERIFICACION_C3.txt`, `REFERENCIAS_PROPUESTAS_C3.bib`, `PRUEBA_COMPOSICION_C3.pdf`, `figuras/fig_c3_caja_observacion.pdf`, `figuras/fig_c3_riesgo_dependencia.pdf`, `scripts/generar_figuras_c3.py` y `scripts/verificar_c3.py`. La salida literal está en `../verificacion_sha256sums.txt`.
