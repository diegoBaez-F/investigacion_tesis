# Informe de incorporación oficial — Sección 3.2 del Estado del arte

**Fecha:** 2026-12-06  
**Manuscrito base:** `/home/dbaez/tesis_maestria` (`bde73ce`, *Incorpora apertura y sección 3.1 del estado del arte*)  
**Expediente refinado:** `/home/dbaez/investigacion_tesis` (`295e570`, `ESTADO_DEL_ARTE/REDACCION/SECCION_02/ANTIGRAVITY/NEON/`)  
**Carpeta de cierre oficial:** `ESTADO_DEL_ARTE/REDACCION/SECCION_02/ANTIGRAVITY/NEON/INCORPORACION_OFICIAL/HYDROGEN/`

---

## 1. Precisiones localizadas verificadas antes de incorporar

1. **Alcance de la persistencia de `GFAS` en `Colette et al. (2025)` (`ciencias_atmosfericas/CAMSRegional2025.pdf`):**
   - El pasaje general (§2.6.2, p. 6841 / PDF 7) y la Tabla 1 (p. 6843 / PDF 9) indican persistencia en `D+0` y `D+1`, pero las fichas individuales por modelo muestran diferencias operativas: `CHIMERE` (§3.1.5, p. 6846 / PDF 12) y `DEHM` (§3.2.5, p. 6847 / PDF 13) mantienen la persistencia en `D+0` y `D+1` y la anulan después; `LOTOS-EUROS` (§3.6.5, p. 6855 / PDF 21) anula emisiones con más de 3 días; `MATCH` (§3.7.5, p. 6857 / PDF 23) repite el perfil horario diurno a lo largo del pronóstico; y `SILAM` (§3.9.5, p. 6860 / PDF 26) aplica las emisiones de incendios solo en `D+0`.
   - **Cambio aplicado en `capitulos/03_estado_del_arte.tex`:** se sustituyó «en todos los casos, la persistencia de ese ciclo diario se mantiene únicamente en \(D+0\) y \(D+1\), fijándose las emisiones de incendios en cero para el resto del horizonte» por «en el esquema general descrito por los autores (y en modelos como CHIMERE o DEHM), esa persistencia se mantiene únicamente en \(D+0\) y \(D+1\) y se anula en el resto del horizonte, aunque las implementaciones particulares difieren —por ejemplo, limitando las emisiones de incendios a \(D+0\) en SILAM o repitiendo el perfil horario a lo largo del pronóstico en MATCH—».
2. **Denominación de `GDAS` en `Li et al. (2020)` (`ciencias_atmosfericas/Li2020.pdf`):**
   - En §2.2.3 (p. 8 / PDF 8), los autores distinguen el reanálisis regional `NARR` (*North American Regional Reanalysis*) del sistema global de asimilación `GDAS` (*Global Data Assimilation System*), precisando que ambos asimilaron campos meteorológicos observados (*«some of the data set (e.g., GDAS and NARR) assimilated the observed meteorological fields»*).
   - **Cambio aplicado en `capitulos/03_estado_del_arte.tex`:** se sustituyó «la mezcla de meteorologías reanalizadas (NARR y GDAS)» por «la mezcla de meteorologías con asimilación de observaciones o reanálisis (GDAS y NARR)».

---

## 2. Verificación de compilación, numeración, referencias y prueba

| Control | Resultado verificado |
|---|---|
| Integración documental | Se anexó la composición refinada (con las dos precisiones anteriores) al final de `capitulos/03_estado_del_arte.tex` y las 12 entradas bibliográficas nuevas al final de `bibliografia/referencias.bib`, sin alterar los capítulos 1–2 ni la Sección 3.1. |
| PDF compilado | `main.pdf`: 186 páginas A4 (XeLaTeX + Biber vía `latexmk`). |
| Numeración y etiquetas | Cap. 3 Estado del arte y §3.1 en pp. impresas 165–168 / PDF 166–169; **§3.2 (`sec:ea_reconstruccion_pronostico`)** en pp. impresas 168–172 / PDF 169–173; Cap. 4 Metodología (p. 173), Cap. 5 Resultados (p. 174), Cap. 6 Discusión (p. 175), Cap. 7 Conclusiones y trabajo futuro (p. 176) y Referencias bibliográficas (p. 177, con `[86]`–`[97]` en pp. impresas 184–185 / PDF 185–186). |
| Remisiones cruzadas y citas | `\eqref{eq:c7_cadena_fisica}` $\to$ `(2.209)`, `\eqref{eq:c6_regla_procedencia}` $\to$ `(2.208)` y `\eqref{eq:c7_elegibilidad}` $\to$ `(2.213)` resueltas. `main.blg` resuelve las 97 claves en `main.bbl` (incluidas `[86]`–`[97]`). |
| Cotejo con la prueba `295e570` | Texto extraído de PDF 3–168 y de las referencias `[86]`–`[97]` (PDF 185–186) idéntico a `PRUEBA_ESTADO_DEL_ARTE_03_02.pdf`; únicas diferencias en PDF 172–173 corresponden a las dos precisiones documentadas en §1. |
| Registros e inspección visual | `main.log` sin errores, sin citas o referencias indefinidas y sin `Overfull`/`Underfull` (persisten únicamente los avisos preexistentes de Biber 2.17 y `xdvipdfmx`). Inspección visual a 150 ppp de las pp. PDF 172, 173 y 186 confirmada limpia. |

---

## 3. Estado final

- `ESTADO_TESIS.md` actualizado en `/home/dbaez/tesis_maestria`.
- Sin *commits* ni sincronizaciones ejecutadas en ninguno de los dos repositorios.
- Manifiesto de integridad registrado en `SHA256SUMS_INCORPORACION_OFICIAL_EA_03_02.txt`.
