# CORRECCIONES_EA5 — Registro de revisión correctiva focalizada

**Proyecto:** Memoria de Maestría en Ciencias de la Inteligencia Artificial (FIUNA)  
**Directorio:** `/home/dbaez/investigacion_tesis/ESTADO_DEL_ARTE/EA5/ANTIGRAVITY/CARBON/`  
**Archivos auditados y actualizados:** `INVESTIGACION_EA5.md`, `MATRIZ_EVIDENCIA_EA5.tsv`, `REGISTRO_FUENTES_EA5.tsv` (ajuste puntual en `EA5-32`) y `README.md`.  
**Referencia del manuscrito verificada en modo de solo lectura:** `/home/dbaez/tesis_maestria` (`HEAD 465178c`, `capitulos/02_marco_teorico.aux`, `capitulos/02_*.tex` y `ESTADO_TESIS.md`).

---

## 1. Verificación directa contra el manuscrito (`B1–B7`, `C1–C7`, ecuaciones y figuras) e identificación de `EA1–EA4`

### 1.1. Identificación corregida de `EA1–EA4`
Se cotejaron directamente `EA1/CODEX/INVESTIGACION_EA1.md`, `EA2/CODEX/INVESTIGACION_EA2.md`, `EA3/CODEX/INVESTIGACION_EA3.md` y `EA4/OPENCODE/DEEPSEEK/INVESTIGACION_EA4.md`, corrigiendo la delimitación de §1.1 de `INVESTIGACION_EA5.md` (así como la remisión a `Recalde, 2021` en §4.4 y `REGISTRO_FUENTES_EA5.tsv` fila `EA5-32`):
- **`EA1`:** Procesos atmosféricos y evidencia regional (campañas en Paraguay y Sudamérica, perfiles verticales, corredor del `SALLJ`, inyección de humo y remoción seca/húmeda).
- **`EA2`:** Observación, representatividad y calidad de los datos atmosféricos (operador instrumental, red `FIUNA` `OPC-N2`, referencias, higroscopicidad y relación columna `AOD`–superficie).
- **`EA3`:** Modelación atmosférica y evidencia de desempeño (`WRF–SMOKE–CMAQ`, `WRF–CHIMERE`, `WRF-Chem`, `CATT-BRAMS`, `CAMS`, `GEOS-CF`, `HYSPLIT`, `FLEXPART`; incluye `Recalde, 2021`).
- **`EA4`:** Predicción estadística e inteligencia artificial aplicada a la calidad del aire (pronóstico con modelos estadísticos, aprendizaje automático y profundo sobre series observadas, admisibilidad temporal y auditoría de protocolos como `Carlés et al., 2023, 2024` y `Aira, 2026`).

### 1.2. Correspondencia exacta de secciones, bloques `B1–B7`, bloques `C1–C7`, ecuaciones y figuras
En la versión inicial se habían asignado de memoria contenidos inexactos a `B1–B7` (por ejemplo, atribuyendo activación nubosa Köhler/ARG a `B2`, `PBLH` a `B3`, incendios a `B5` y `AOD` a `B6`) y se habían desplazado en una o dos unidades las ecuaciones finales de `C7` (`2.213`, `2.215`, `2.216`). El cotejo directo de `capitulos/02_marco_teorico.aux` y `capitulos/02_integracion_validacion.tex` estableció y aplicó en todo `INVESTIGACION_EA5.md` y `MATRIZ_EVIDENCIA_EA5.tsv` las correspondencias exactas:

- **Secciones 2.1 y 2.2 (`ecs. 2.1`–`2.41`, `Figs. 2.1`–`2.7`):** balance integral de dominio y promediado temporal (§2.1, `ecs. 2.1`–`2.8`), granulometría, sedimentación, higroscopicidad **subsaturada**, transformaciones y medición gravimétrica/beta/`TEOM` (§2.2, `ecs. 2.9`–`2.41`). Se explicitó que §2.2 **no** incluye activación nubosa sobresaturada tipo Köhler, Twomey o `Abdul-Razzak & Ghan (2000)`, por lo que `Silva et al. (2021)` se conserva únicamente como evidencia metodológica externa sobre la descomposición residual `ec. (2.210)` de `C7`. Tampoco existe un bloque específico de transferencia radiativa/`AOD` en §§2.2–2.3, por lo que los estudios con `AOD` se vincularon al contraste columna–superficie (`EA1–EA2`) y al operador de observación $\mathcal O_t$ de `ec. (2.209)` en `C7`.
- **Sección 2.3 («Meteorología y transporte atmosférico», `ecs. 2.42`–`2.119`, `Figs. 2.8`–`2.15`):**
  - `B1`: transporte, continuidad del portador y balance local de aerosol (`ecs. 2.42`–`2.50`).
  - `B2`: termodinámica de la parcela y estabilidad vertical seca, húmeda no saturada y condicional (`ecs. 2.51`–`2.63`, `Fig. 2.8`).
  - `B3`: formación del viento, viento térmico y circulaciones regionales incluido el `SALLJ` (`ecs. 2.64`–`2.75`, `Fig. 2.9`).
  - `B4`: turbulencia, promedios de Reynolds/Favre y límites de cierres locales (`ecs. 2.76`–`2.84`, `Fig. 2.10`).
  - `B5`: capa límite atmosférica, ciclo diurno, capa residual y caja móvil (`ecs. 2.85`–`2.96`, `Figs. 2.11`–`2.12`).
  - `B6`: dispersión euleriana/lagrangiana, ecuación de advección-difusión, teoría de Taylor y trayectorias (`ecs. 2.97`–`2.107`, `Figs. 2.13`–`2.14`).
  - `B7`: transporte regional, solapamiento vertical viento–aerosol, partición vertical de inyección de incendios (`Freitas et al., 2007`), intercambio entre estratos y remoción seca/húmeda (`ecs. 2.108`–`2.119`, `Fig. 2.15`).
- **Secciones 2.4–2.6 (`C1–C7`, `ecs. 2.120`–`2.214`, `Figs. 2.16`–`2.27`):**
  - `C1` (§2.4, `ecs. 2.120`–`2.143`, `Figs. 2.16`–`2.17`); `C2` (§2.4.1, `ecs. 2.144`–`2.171`, `Figs. 2.18`–`2.21`); `C3` (§2.4.2, `ecs. 2.172`–`2.180`, `Figs. 2.22`–`2.23`); `C4` (§2.5 / §2.5.1, `ecs. 2.181`–`2.188`, `Fig. 2.24`); `C5` (§2.5.2, `ecs. 2.189`–`2.196`, `Fig. 2.25`); `C6` (§2.5.3, `ecs. 2.197`–`2.208`, `Fig. 2.26`).
  - `C7` (§2.6, `capitulos/02_integracion_validacion.tex`, **6 ecuaciones numeradas `2.209`–`2.214`** y `Fig. 2.27`): `ec. (2.209)` cadena física, `ec. (2.210)` descomposición residual aditiva, `ec. (2.211)` pérdida física blanda, **`ec. (2.212)`** ganancia cuadrática $\Delta_{\mathrm{MSE}}$, `Figura 2.27` riesgos óptimo y ajustado, **`ec. (2.213)`** elegibilidad temporal $\tau_{\mathrm{disp}}(u)\le t_{\mathrm{orig}}$ y **`ec. (2.214)`** varianza de diferencias de pérdida pareadas, distinguiendo las expresiones en pantalla sin numerar (corrección multiplicativa, descomposición de emulación $\mathbb E[(Y-\widetilde M)^2]$, $\mathrm{CRPS}_w$, descomposición de Brier, cobertura $C_t=1$ frente a $V_t=1$ e interacción $J(A,B)$).

---

## 2. Alcance exacto del umbral $b^2 < 1/2$ en `C7`

- **Problema detectado:** la versión previa trataba $b^2 < 1/2$ como si constituyera un régimen general donde «caen» o que «verifican» los estudios empíricos (`EXP05-AQI-FIRE01`, `Bertrand et al., 2023`, `Hettige et al., 2024`, `Silva et al., 2021`).
- **Corrección aplicada:** conforme a `02_integracion_validacion.tex` (líneas 75 y 83, pp. 153–154), se precisó en §§3.1, 3.4, 5 y 6.1 y en `MATRIZ_EVIDENCIA_EA5.tsv` que $|b|<1/\sqrt{2}$ ($b^2 < 1/2$) es **exclusivamente el umbral exacto de un ejemplo analítico particular** ($Y=bX+\varepsilon$ con signos simétricos independientes, ruido de varianza unitaria y diseño fijo de $n=2$ casos estimado por mínimos cuadrados ordinarios sin regularización). Los deterioros fuera de muestra reportados en estudios empíricos al agregar predictores ruidosos o débiles **no estiman ni verifican el valor $1/2$**, sino que son **empíricamente compatibles con el principio general** ilustrado por ese ejemplo y por `C3` (`ec. 2.174`): en muestras finitas o clases restringidas, el aumento de varianza de estimación o error de optimización puede superar una reducción pequeña o nula del riesgo óptimo poblacional.

---

## 3. Separación entre contracción de varianza, función de pérdida y desempeño en extremos

- **Problema detectado:** se agrupaban bajo una misma explicación $L^2$ modelos entrenados con `MSE` (`GBM`, `RF`, `SwinIR`), modelos entrenados con `MAE` (`Aurora`) y fallos categóricos en alertas de extremos.
- **Corrección aplicada (§3.2, §5, §6.1 y `MATRIZ_EVIDENCIA_EA5.tsv`):** se separaron explícitamente:
  1. *Propiedad poblacional de la proyección $L^2$ (`C1`, `ec. 2.133`):* $\operatorname{Var}(\mathbb E[Y\mid Z]) = \operatorname{Var}(Y) - \mathbb E[\operatorname{Var}(Y\mid Z)] \le \operatorname{Var}(Y)$ bajo pérdida cuadrática (`ec. 2.156`).
  2. *Funcional inducido por la función de pérdida (`C2`, `ecs. 2.156`–`2.162`):* `MSE` induce la media condicional, mientras `MAE` (`Aurora` en `Bodnar et al., 2024`, `Suppl. C.3`, PDF p. 35) induce la **mediana condicional**, cuyo suavizado espacial y de extremos responde a resumir determinísticamente una distribución condicional incierta mediante un estimador central $L^1$ (y no a una proyección $L^2$), en contraste con pérdidas cuantílicas/*pinball* (`ec. 2.157`), reglas de decisión por razón de costos (`ec. 2.159`) o modelos generativos evaluados con `CRPS` (`ecs. 2.167`–`2.170`, como difusión `EDM` en `d'Hondt et al., 2026`).
  3. *Desempeño efectivo en episodios extremos:* depende además de si los predictores contienen señal física en la cola (p. ej., ausencia de emisiones dinámicas de fuego en `Aurora`, `Berlinghieri et al., 2026`), del acotamiento de clases como bosques aleatorios (`C4`, `ecs. 2.182`–`2.186`) y del compromiso precisión–exhaustividad del umbral (métodos que preservan varianza como `PERS(1)` o `QM` aumentan el `Recall` a costa de multiplicar falsas alarmas, `Petetin et al., 2022`, p. 11617).

---

## 4. Matices sobre herencia de sesgos, conservación física, estabilidad y atribución mecanística

- **Herencia de sesgos:** se reemplazaron expresiones absolutas («hereda íntegramente») por el análisis basado en la identidad exacta de emulación de `C7` (p. 151), $\mathbb E[(Y-\widetilde M)^2] = \mathbb E[(Y-M)^2] + \mathbb E[(M-\widetilde M)^2] + 2\mathbb E[(Y-M)(M-\widetilde M)]$. Se documentó que en `Li et al. (2026)` (`Fig. 3b`, p. 4 / PDF 5) `Aurora` presentó en China anual un **sesgo medio menor ($+3,7\,\mu\text{g\,m}^{-3}$) que su propio maestro `CAMS análisis` ($+4,2\,\mu\text{g\,m}^{-3}$)**, además de divergencias estacionales propias (`Fig. 1a,c`), coexistiendo con sesgos regionales compartidos en verano en Asia Oriental e invierno en Europa. En ensambles multimodelo sin calibrar (`Pachón et al., 2024`; `Berlinghieri et al., 2026`), se precisó que la mediana atenúa valores extremos individuales pero retiene un sesgo sustancial del mismo signo cuando todos los miembros yerran en la misma dirección.
- **Conservación física:** siguiendo `C7` (p. 152), se diferenciaron conservación estequiométrica exacta en un paso químico 0D (`Sturm & Wexler, 2020`, precisando que su paso de $0,1\,\%/\text{h}$ a $72\,\%/\text{mes}$ es un cálculo aritmético ilustrativo bajo sesgo unidireccional constante y no una deriva universal inevitable), preservación local de media en bloques $2\times 2$ (`d'Hondt et al., 2026`), no conservación global de un emulador 2D pese a un submódulo advectivo en flujo (`FastCTM`, `Lyu et al., 2025`, p. 6298) y acotamiento en $[0,1]$ (`Silva et al., 2021`).
- **Estabilidad:** se distinguió el acotamiento empírico de trayectorias en un horizonte, forzamiento y mecanismo concretos (`Kelp et al., 2022` durante 1 año en el mecanismo truncado de 12 especies gaseosas `Super-Fast` conmutando 4 redes estacionales; `Lyu et al., 2025` durante $119\,\text{h}$ con forzamiento externo horario) frente a estabilidad numérica general para mecanismos completos oxidante-aerosol (228 especies).
- **Atribución mecanística:** se explicitó que el contraste modular de `FastCTM` contra `IPR` en `Lyu et al. (2025)` (`Fig. 11`, pp. 6307–6308) mide discrepancias respecto de **tasas internas simuladas por `CMAQ`**, no flujos atmosféricos observados directamente, y que las explicaciones sobre remoción húmeda monzónica o calefacción residencial en `Li et al. (2026)` (p. 7) y sobre inventarios en `Pachón et al. (2024)` son interpretaciones físicas compatibles.

---

## 5. Comparabilidad entre contaminantes en `Díaz-Robles et al. (2026)` y cifras computacionales de `Aurora`

- **`Díaz-Robles et al. (2026)` (`EA5-12`, §3.6, p. 13 / PDF 13 y §4, p. 16 / PDF 16):** se corrigió tanto el informe (§4.2, §5) como la fila `EA5-12` de `MATRIZ_EVIDENCIA_EA5.tsv` para reflejar la advertencia explícita de los propios autores: `Cassmassi-1` pronostica episodios de **$\mathrm{PM}_{10}$ ($\ge 180\,\mu\text{g\,m}^{-3}$)** y `WRF-Chem` pronostica episodios de **$\mathrm{PM}_{2,5}$ ($\ge 80\,\mu\text{g\,m}^{-3}$)**, por lo que la `Table 4` evalúa la fiabilidad operativa separada de dos herramientas regulatorias sobre contaminantes y sensibilidades de emisión distintos, **sin constituir un *benchmark* algorítmico directo que demuestre la superioridad de `WRF-Chem` sobre modelos estadísticos en igualdad de blanco**. Se añadió además que los `GAM` del artículo se aplicaron únicamente con fines explicativos en muestra y sin prueba predictiva fuera de muestra (`p. 16 / PDF 16`).
- **Cifras de cómputo de `Aurora` (`Bodnar et al., 2024/2025`, `EA5-19`, frente a `Li et al., 2026`, `EA5-20`):**
  1. Se corrigió el tiempo de inferencia de `Aurora` para composición `CAMS` en `Bodnar et al. (2024)` (`§3`, p. 5 / PDF 5): es **$\approx 1,1\,\text{s}$ por hora de horizonte en 1 GPU `A100`** ($\approx 132\,\text{s}$ para 5 días, eliminando el valor inexacto previo de `0,6 s/paso`), y se precisó que el factor **$\approx 50\,000\times$** es una estimación de orden de magnitud del costo computacional total extrapolada desde el costo `IFS` de `Buizza et al. (2018, §2.1.5)` multiplicado por el sobrecosto $\approx 10\times$ de los módulos de `CAMS` (`p. 3 / PDF 3`), no una razón de tiempo de reloj.
  2. Se corrigió la cita de `Li et al. (2026)` (`§4`, p. 9 / PDF 10): en el experimento de `Li et al. (2026)`, **`Aurora` tardó $\approx 120\,\text{s}$ ($\approx 0,03\,\text{GPU-h}$) en 1 GPU `NVIDIA A6000`** para un pronóstico global de 5 días, mientras que los **$\approx 50\,\text{s}$ en 1 GPU frente a $\approx 1000\,\text{s}$ en $\approx 8000$ CPUs ($\approx 2,2\times 10^3\,\text{CPU-h}$)** citados allí corresponden a **`Harder et al. (2026)` para `AIFS-COMPO` frente a `IFS-COMPO`**, incorporando la advertencia expresa de los autores de que **horas-CPU y horas-GPU no son directamente intercambiables**.

---

## 6. Separación explícita entre resultados demostrados, interpretaciones compatibles e hipótesis pendientes

- Se incorporó la subsección §2.2 en `INVESTIGACION_EA5.md` definiendo los tres niveles probatorios, se separaron sistemáticamente en el desarrollo de §§3–5 y en las columnas de evidencia y clasificación de `MATRIZ_EVIDENCIA_EA5.tsv`, y se reestructuró §6.2 en tres bloques explícitos: (1) resultados demostrados en la literatura y en los pilotos propios (`E01`, `E08`, `EXP05-AQI-FIRE01`, `EXP_B4`), (2) interpretaciones físicas y estadísticas compatibles y (3) hipótesis pendientes de verificación experimental en la memoria.
