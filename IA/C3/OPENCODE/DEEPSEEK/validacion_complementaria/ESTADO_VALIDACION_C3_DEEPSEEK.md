# ESTADO_VALIDACION_C3_DEEPSEEK — validación complementaria

**Fecha de cierre:** 5-dic-2026. **Estado:** COMPLETA. **Dictamen:** favorable condicionado a correcciones: F-01 de alcance, F-02 de redacción y F-04 de alcance bibliográfico; F-07 es opcional. No se encontró error matemático material en las fórmulas y ecuaciones de C3; los valores que sustentan las figuras son correctos.

Este directorio contiene una validación complementaria e independiente de C3. No se modificó el manuscrito, no se hicieron commits ni cambios de configuración, y no se alteraron los dossieres de Codex, Antigravity o ChatGPT. La única novedad en el repositorio de investigación es este directorio no rastreado `IA/C3/OPENCODE/DEEPSEEK/validacion_complementaria/`.

## 1. Repositorios y entorno

- `investigacion_tesis`: HEAD `525ce2dcf849cecacd56bc22237f1f5610d68286`; `git status --porcelain` muestra solo `?? IA/C3/OPENCODE/` (este directorio). Sin cambios en archivos rastreados.
- `tesis_maestria`: HEAD `4dcdb49e62e07000a778075a681510b00cc96296`; árbol limpio. No se modificó.
- Intérprete: `python3 -s` (scipy 1.8.0 del sistema con numpy 1.21.5). El `python3` sin `-s` carga scipy 1.15.3 de usuario y falla por incompatibilidad con numpy 1.21.5. Matplotlib no es utilizable con esa combinación y no se necesitó.
- Herramientas usadas: `python3`, `pdftotext`, `pdfinfo`, `sha256sum`.

## 2. Qué se verificó y con qué

Se leyeron íntegramente la composición, el registro de afirmaciones, el informe final y la auditoría de Codex, la validación y la matriz de Antigravity y las adendas de ChatGPT. No se reejecutaron los scripts V0--V5 de Codex ni los de Antigravity; se aceptaron sus resultados ya concluidos y se contrastaron con derivaciones y scripts propios donde C3 los necesitaba. La validación numérica nueva está en `scripts/` y sus salidas literales en `resultados/`.

| Script | Salida | Cobertura |
|---|---|---|
| `V6_caja_transicion.py` | `resultados/V6_caja_transicion_salida.txt` | C3-U4-01, EQ-2.179, F-02: factor integrante con \(\lambda(t),b(t)\), semigrupo, \(h(t)\) no lineal, subsidencia, \(e_h\) con cambio de signo, pérdida lineal y doble conteo, límite \(\lambda\to0\). |
| `V6_observacion_medicion.py` | `resultados/V6_observacion_medicion_salida.txt` | C3-U4-03, C3-U4-04, EQ-2.180: estado al cierre frente a media del tramo, \(\lambda=0\), covarianza del residual, atenuación por error de medición, realimentación y comprobación ARMA(1,1) opcional. |
| `V6_complementos_estadisticos.py` | `resultados/V6_complementos_estadisticos_salida.txt` | C3-U1-06, C3-U2-04, C3-U2-05, C3-U3-05: Bartlett, ergodicidad, multihorizonte, varianza de largo plazo, mezcla no gaussiana y umbral \(\phi^h>1/2\). |
| `V6_confrontacion_hallazgos.py` | `resultados/V6_confrontacion_hallazgos_salida.txt` | F-01, F-03, F-05, F-06, F-07, F-09: contraejemplos y precisiones. |
| `V6_checks_analiticos.py` | `resultados/checks_analiticos_extra.txt` | C3-U1-02, C3-U2-01/02, C3-U3-03, C3-U3-05: fracciones exactas, factor finito, homólogo y umbral. |

También se verificó `sha256sum -c SHA256SUMS_C3.txt` desde `IA/C3/CODEX/`: los 12 archivos coinciden. Salida en `resultados/verificacion_sha256sums.txt`.

## 3. Resultados principales

- **Caja (V6-A):** el factor integrante reproduce la EDO con \(\lambda(t),b(t)\) con diferencia \(2.1\times10^{-13}\); se cumple el semigrupo; con \(h(t)\) no lineal se recupera (2.96) con diferencia \(\sim10^{-12}\); la subsidencia puede dar \(e_h>0\) con \(\mathrm dh/\mathrm dt<0\) y, en el tramo de 2 h con \(h:500\to400\) m, \(A_{\mathrm{num}}=0.64<A_{\mathrm{geo}}=1.25\); \(e_h\) con cambio de signo se integra correctamente con la EDO completa (diferencia \(2.6\times10^{-10}\)); la pérdida lineal \(v_dC\) exige retirar \(D_f\) de \(b\), y el doble conteo produce \(C=45.997720\) frente a \(45.959473\); \(\lambda\to0\) da \(A\to1\), \(B\to b\Delta t\) y media \(C_k+b\Delta t/2\). **Sin error material; F-02 es una omisión de redacción.**
- **Observación (V6-B):** con \(C_0=60\), \(c_*=20\), \(\lambda=1\), \(\Delta t=1\), el cierre es \(34.715177647\) y la media \(45.284822353\) (diferencia \(10.5696\)); los tres pasos coinciden con Codex; \(\lambda=0\) da cierre 16 y media 13; \(\operatorname{Cov}(\text{resid},Y_k)=-0.225023\) frente a \(-a\operatorname{Var}\nu=-0.225\); pendiente OLS \(0.720316\) frente a la atenuada \(0.72\); realimentación \(c=-0.5\) da \(-0.350897\) frente a \(-0.35\). La comprobación ARMA(1,1) opcional confirma la firma \(\gamma(\ell)=\phi^m\gamma(\ell-1)\) para \(\ell\ge2\) y \(\gamma(1)/\gamma(0)\ne\phi^m\), pero el residual ajustado de un AR(1) es ortogonal a \(Y_{k-1}\) por construcción; lo que está correlacionado es la innovación estructural con coeficiente \(A\). **Sin error material; precisión sobre la ortogonalidad.**
- **Complementos (V6-C):** identidad de Bartlett para \(m=1,\dots,10\); suma bilateral centrada nula; regla afín congelada \(0.644210529\) frente a \(R=0.644430880\) (diferencia \(2.2\times10^{-4}\)); mitades y ajuste móvil estables; covarianza multihorizonte \(\varphi=0.7,h=3\) coincide; riesgos de persistencia/media/óptimo y umbral \(\phi^h>1/2\) confirmados; \(Z_t=\varepsilon_t-\varepsilon_{t-1}\) tiene \(\Omega=0\) y \(\operatorname{Var}(\bar Z_N)=2\sigma^2/N^2\); curtosis de la mezcla \(5.7270\) (N=200) frente a \(5.8125\). **Sin error material.**
- **Confrontación (V6-D):** F-01: el orden puede invertirse (\(P\) gana \(0.647059\) vs \(0.682353\) en orígenes comunes; \(M\) gana \(0.88\) vs \(1.00\) en todos); el sesgo por disponibilidad del blanco no tiene signo universal, de modo que la precisión de ChatGPT es correcta. F-03: \(\bar f\) pertenece al subespacio afín con \(\Sigma_X\) singular (residuo \(1.8\times10^{-15}\)); no se requiere \(\Sigma_X>0\). F-05: a igual escala, \(-\log\) da \(0.549306\) frente a \(\operatorname{Cov}(Y,p)=0.125\), y devianza \(1.098612\) frente a \(2\operatorname{Cov}=0.25\); la regla general es \(\omega=-(1/N)\sum\operatorname{Cov}(y,u(\hat y))\). F-06: riesgo del procedimiento \(2.25\) frente al artefacto con semilla fija \(3.25\); Monte Carlo \(2.248774\). F-07: el cruce es exactamente \(\phi=0.5\). F-09: \(\beta^*=3/4\), \(\mathbb E\hat\beta=1/2\); Antigravity se rectifica con razón.
- **Cotejo bibliográfico:** todos los localizadores pendientes de Brockwell (pp. 23, 93--94, 184--185, 260--261, 314), Shumway (pp. 28, 319--320, 355) y Seinfeld (pp. 1016--1017) contienen lo citado. Wilks p. 259 respalda climatología/persistencia como referencias, pero no climatología por fase ni cuantiles: **F-04 confirmado**. La entrada `hastie2009c3` es correcta y única. Detalle en `resultados/bibliografia/COTEJO_BIBLIOGRAFICO_C3.md`.

## 4. Hallazgos y clasificación

| ID | Clasificación | Hallazgo | Corrección | Estado |
|---|---|---|---|---|
| F-01 | Sustancial de alcance/interpretación | La composición no advierte que comparar sobre orígenes comunes estima un riesgo condicionado a disponibilidad, ni distingue la disponibilidad al corte (legítima) de la disponibilidad del blanco (no conocida al corte); el orden puede invertirse y el sesgo no tiene signo universal. | Añadir 1--2 frases: comparar sobre orígenes comunes, declarar el estimando condicionado y distinguir ambas disponibilidades; no afirmar sesgo a la baja. | Abierto (requiere edición del manuscrito) |
| F-02 | Menor | Al trasladar \(D_f=v_dC_m\) a \(\lambda=v_d/h\), el display de \(b\) conserva \(D_f\); seguirlo literalmente duplica la pérdida. | Añadir «y se retira de \(b\)» o reescribir \(b\) sin \(D_f\). | Abierto |
| F-03 | Precisión de auditoría | \(\bar f\) pertenece al subespacio afín por el argumento funcional; no se requiere \(\Sigma_X>0\). La condición correcta es integrabilidad de coeficientes y subespacio finito-dimensional/cerrado. | Corregir la auditoría de Antigravity; la composición no necesita cambio. | Aclarado |
| F-04 | Menor | La cita a Wilks p. 259 respalda climatología/persistencia, no climatología por fase ni cuantiles/pinball. | Ajustar el alcance de la cita o marcar la extensión como reconstrucción. | Abierto |
| F-05 | Menor de auditoría | La comparación de escalas del ejemplo de entropía de Codex mezcla \(-\log\) con \(2\operatorname{Cov}\); a igual escala la diferencia es menor. | Corregir el ejemplo en la auditoría; la conclusión no cambia. | Aclarado |
| F-06 | Menor | «\(\mathcal T\) puede complementarse con la aleatoriedad del algoritmo» no distingue el riesgo del procedimiento del riesgo del artefacto con semilla fija. | Una frase aclaratoria. | Abierto (opcional) |
| F-07 | Complementaria | La curva «siguiente origen» cruza el óptimo constante en \(\phi=0.5\); no hay paradoja, pero el pie no lo explicita. | Una frase en el pie. | Opcional |
| F-08 | Editorial | La pieza de ridge es breve y su vínculo con \(\mathrm{PM}_{2{,}5}\) es débil; es preferencia expositiva. | Decisión del autor. | Opcional |
| F-09 | Rectificación propia | La atribución de una tasa \(O(1/N)\) al sesgo en el informe de Antigravity no está respaldada; el contraejemplo \(X\sim U(0,1)\), \(Y=X^2\), \(N=1\) da \(1/2\) frente a \(3/4\). | Dar por retirada la tasa; Codex tiene razón. | Cerrado |

## 5. Dictamen

**Favorable condicionado a correcciones.** No se encontró error matemático material en las fórmulas y ecuaciones de C3; los valores que sustentan las figuras son correctos. Las condiciones son: (i) incorporar la advertencia F-01 sobre orígenes comunes, estimando condicionado y disponibilidad del blanco, sin atribuir un signo universal al sesgo; (ii) corregir F-02 para que la pérdida lineal no se cuente dos veces; (iii) ajustar el alcance de la cita F-04. F-07 y F-06 son mejoras opcionales; F-03, F-05 y F-09 son correcciones a la auditoría o rectificaciones, no al cuerpo de C3. El dictamen pasaría a desfavorable solo si se mantuviera F-02 en una forma que duplique la pérdida o si F-01 se resolviera afirmando un sesgo de signo fijo contrario a V6-D.

## 6. Límites de esta validación

- No se reejecutaron los scripts V0--V5 de Codex ni los de Antigravity; se contrastaron sus resultados con derivaciones y scripts propios. Los puntos no reexaminados se indican en la matriz.
- No se compiló la tesis ni se insertó la composición en el manuscrito. Se comprobó que los `\eqref` que remiten a C1/C2 existen y que los dos nuevos están definidos en la composición, pero no se verificó la numeración final tras la inserción.
- No se reexaminaron visualmente las figuras; se verificaron los valores analíticos que las sustentan y se aceptó la revisión visual previa de Antigravity.
- El cotejo bibliográfico se limita a los localizadores de C3. No se auditó la bibliografía completa de la tesis.
- La comprobación ARMA(1,1) es una derivación complementaria para interpretar la observación promediada; no es una afirmación de C3.
- Las comprobaciones numéricas son de tolerancia finita y no sustituyen una prueba formal.

## 7. Punto de continuación

No hay tareas de validación pendientes. Las correcciones F-01, F-02 y F-04 son condiciones de edición del manuscrito; si el autor decide aplicarlas, el orden recomendado es: F-02 (una frase), F-01 (1--2 frases), F-04 (alcance de cita), F-07 (pie de figura) y, opcionalmente, F-06. Después conviene recompilar la tesis y verificar la numeración definitiva de (2.172)--(2.180) y Figs. 2.22--2.23. Para reproducir: `python3 -s scripts/V6_*.py` y `sha256sum -c SHA256SUMS_C3.txt` desde `IA/C3/CODEX/`.
