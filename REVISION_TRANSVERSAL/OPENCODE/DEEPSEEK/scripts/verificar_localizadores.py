#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Verificación automática de localizadores bibliográficos del capítulo 2.

Para cada cita con localizador explícito, y solo cuando la fuente está en la
biblioteca local, comprueba:
  1. que cada número de ecuación citado aparece en alguna de las páginas citadas;
  2. que cada número de sección citado encabeza una sección en alguna página
     citada o en una página anterior próxima (se informa dónde se halló).

Método:
  - correspondencia página impresa <-> página PDF por el número impreso en el
    encabezado o pie de cada página; si falta, por el desplazamiento cotejado;
  - capa de texto (pdftotext) y, cuando no basta, OCR (pdftoppm + tesseract).
No evalúa si el contenido respalda la afirmación de la memoria: eso exige
lectura directa. Solo lectura. Salida: resultados/verificacion_localizadores.txt
"""
import os, re, subprocess, sys, collections, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import CAPITULO2, DESPLAZAMIENTO, estado_documental, ruta_pdf, parsear_citas, claves_bib

AQUI = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = "/tmp/opencode/aud/fuentes"
OCRD = "/tmp/opencode/aud/ocr"
os.makedirs(CACHE, exist_ok=True)
os.makedirs(OCRD, exist_ok=True)

# Publicaciones paginadas por la revista o preimpresiones: página impresa = PDF + valor
# (cotejado con el número impreso en la primera página del archivo).
DESPL_EXTRA = {"gneitingraftery2007": 358, "breiman2001rf": 4, "friedman2001gbm": 1188,
               "reichstein2019c7": 194, "vaswani2017c5": 0, "lim2020tft": 0, "gneiting2010point": 0}

_CARGA = {}


def cargar(clave):
    if clave in _CARGA:
        return _CARGA[clave]
    ruta = ruta_pdf(clave)
    destino = os.path.join(CACHE, clave + ".txt")
    if not os.path.exists(destino):
        if ruta.lower().endswith((".html", ".htm")):
            # documento normativo en HTML: se carga como un único bloque de texto sin páginas
            with open(ruta, encoding="utf-8", errors="replace") as f:
                bruto = f.read()
            texto = re.sub(r"(?is)<(script|style).*?</\1>", " ", bruto)
            texto = re.sub(r"(?s)<[^>]+>", " ", texto)
            texto = re.sub(r"&nbsp;?", " ", texto)
            with open(destino, "w", encoding="utf-8") as f:
                f.write(re.sub(r"[ \t]+", " ", texto))
        else:
            subprocess.run(["pdftotext", ruta, destino], check=True,
                           stderr=subprocess.DEVNULL)
    with open(destino, encoding="utf-8", errors="replace") as f:
        pags = f.read().split("\f")
    if pags and not pags[-1].strip():
        pags.pop()
    con_texto = sum(1 for p in pags if len(p.strip()) > 300)
    # Detección de números aislados en encabezado o pie de cada página. Se acepta un
    # par (PDF i, impresa n) solo si una página vecina (hasta 3 posiciones) muestra el
    # número consecutivo correspondiente; así se descartan índices y páginas de portada.
    det = {}
    for i, s in enumerate(pags, 1):
        L = [l.strip() for l in s.splitlines() if l.strip()]
        for l in L[:3] + L[-3:]:
            if re.fullmatch(r"\d{1,4}", l):
                det.setdefault(i, int(l))
    mapa = {}
    for i, n in det.items():
        if any(det.get(i + k) == n + k for k in (1, 2, 3)) or any(det.get(i - k) == n - k for k in (1, 2, 3)):
            mapa.setdefault(n, i)
    d0 = DESPLAZAMIENTO.get(clave, DESPL_EXTRA.get(clave))
    # entradas robustas del mapa incompatibles con el desplazamiento fijo (0 = offset constante)
    discrepantes = [(n, i) for n, i in mapa.items() if d0 is not None and (i - n) != -d0]
    _CARGA[clave] = (pags, con_texto / max(1, len(pags)), mapa, discrepantes)
    return _CARGA[clave]


def pdf_de(clave, impresa):
    pags, frac, mapa, _ = cargar(clave)
    d = DESPLAZAMIENTO.get(clave, DESPL_EXTRA.get(clave))
    # el número impreso en la cabecera prevalece sobre un desplazamiento constante,
    # que puede derivar entre capítulos (caso de Shumway y Stoffer)
    if frac > 0.5 and impresa in mapa:
        return mapa[impresa]
    if d is not None:
        pdf = impresa - d
        return pdf if 1 <= pdf <= len(pags) else None
    return None


def ocr(clave, pdf):
    destino = os.path.join(OCRD, f"{clave}_{pdf:04d}.txt")
    if os.path.exists(destino):
        return open(destino, encoding="utf-8").read()
    prefijo = os.path.join(OCRD, "pag")
    subprocess.run(["pdftoppm", "-f", str(pdf), "-l", str(pdf), "-r", "140", "-png",
                    ruta_pdf(clave), prefijo], check=True, stderr=subprocess.DEVNULL)
    textos = []
    for png in sorted(glob.glob(prefijo + "-*.png")):
        r = subprocess.run(["tesseract", png, "-", "-l", "eng", "--psm", "3"],
                           capture_output=True, text=True)
        textos.append(r.stdout)
        os.remove(png)
    t = "\n".join(textos)
    with open(destino, "w", encoding="utf-8") as f:
        f.write(t)
    return t


def norm(t):
    return re.sub(r"\s+", "", t)


def textos_pagina(clave, pdf, forzar_ocr=False):
    """(texto_capa, texto_ocr_o_None) de una página PDF."""
    pags, frac, mapa, _ = cargar(clave)
    capa = norm(pags[pdf - 1]) if 1 <= pdf <= len(pags) else ""
    o = norm(ocr(clave, pdf)) if (forzar_ocr or frac < 0.5) else None
    return capa, o


def paginas_del_localizador(loc):
    loc = loc.replace("–", "--").replace("~", " ")
    pags = []
    for m in re.finditer(r"\bpp?\.\s*([\d,\s\-y]+)", loc):
        for tok in re.split(r"[,\s]+", m.group(1).strip()):
            if not tok or tok == "y":
                continue
            r = re.match(r"^(\d+)\s*--\s*(\d+)$", tok)
            if r:
                a, b = int(r.group(1)), int(r.group(2))
                pags.extend(range(a, b + 1) if 0 < b - a <= 40 else [a, b])
            elif tok.isdigit():
                pags.append(int(tok))
    return sorted(set(pags))


def ecuaciones_del_localizador(loc):
    loc = loc.replace("–", "--")
    eqs = []
    for m in re.finditer(r"\((\d+(?:\.\d+)*[a-z]?)\)(?:\s*--\s*\((\d+(?:\.\d+)*[a-z]?)\))?", loc):
        a, b = m.group(1), m.group(2)
        eqs.append(a)
        if b:
            pa, pb = a.split("."), b.split(".")
            if len(pa) == len(pb) == 2 and pa[0] == pb[0] and pa[1].isdigit() and pb[1].isdigit():
                if 0 < int(pb[1]) - int(pa[1]) <= 30:
                    eqs.extend(f"{pa[0]}.{k}" for k in range(int(pa[1]), int(pb[1]) + 1))
            eqs.append(b)
    for m in re.finditer(r"ecuaci[oó]n(?:es)?\s*(\d+(?:\.\d+)+)", loc):
        eqs.append(m.group(1))
    return list(collections.OrderedDict.fromkeys(eqs))


def secciones_del_localizador(loc):
    loc = loc.replace("–", "--").replace("~", " ")
    secs = []
    for m in re.finditer(r"(?:Secci[oó]n(?:es)?|seccs?\.|\\S(?:\\S)?|apartados?|cap(?:[íi]tulo)?\.?)\s*([\d.\-,\sy]+)", loc):
        for tok in re.split(r"[,\s]+", m.group(1).strip()):
            if not tok or tok == "y":
                continue
            r = re.match(r"^(\d+(?:\.\d+){0,2})--(\d+(?:\.\d+){0,2})$", tok)
            if r:
                secs.extend([r.group(1), r.group(2)])
            elif re.match(r"^\d+(\.\d+){0,2}$", tok):
                secs.append(tok)
    return list(collections.OrderedDict.fromkeys(secs))


def patron_seccion(s):
    return re.compile(r"^\s*" + re.escape(s) + r"\.?(\s*$|\s+[A-Z])", re.M)


def main():
    citas = collections.OrderedDict()
    for ruta in CAPITULO2:
        with open(ruta, encoding="utf-8") as f:
            for linea in f.read().splitlines():
                for cmd, pos, grupos in parsear_citas(linea):
                    for pre, post, claves in grupos:
                        nota = (pre or "") + (" | " if pre and post else "") + (post or "")
                        for k in claves:
                            if nota and nota not in citas.setdefault(k, []):
                                citas[k].append(nota)

    sal = []
    emite = sal.append
    emite("=" * 78)
    emite("Verificación automática de localizadores bibliográficos (capítulo 2)")
    emite("=" * 78)
    emite("Comprueba la existencia del localizador citado, no el respaldo de la afirmación.")
    emite("OK      hallado en las páginas citadas (capa de texto)")
    emite("OK-OCR  hallado en las páginas citadas mediante OCR")
    emite("CERCA   la sección encabeza en una página anterior próxima a las citadas")
    emite("DOC     localizador sin páginas: sección hallada en el documento")
    emite("REV     no hallado por este procedimiento: requiere revisión directa")
    emite("MAPA    páginas citadas sin correspondencia con el archivo local")
    emite("")
    resumen = []
    tot = collections.Counter()
    for clave in claves_bib():
        if clave not in citas:
            continue
        emite("-" * 78)
        estado = estado_documental(clave)
        if estado != "LOCAL":
            detalle = ("clave sin correspondencia en ARCHIVO" if estado == "SIN_CATALOGAR"
                       else "nombre catalogado no localizado en la biblioteca")
            emite(f"{clave}  [{estado}]  {detalle}")
        elif ruta_pdf(clave).lower().endswith(".md"):
            estado = "LOCAL_SIN_PAGINACION"
            emite(f"{clave}  [{estado}]  ficha Markdown; requiere comprobación manual")
        if estado != "LOCAL":
            for loc in citas[clave]:
                emite(f"    PENDIENTE  {loc}")
            resumen.append((clave, estado, collections.Counter(), len(citas[clave])))
            tot["PENDIENTE"] += len(citas[clave])
            continue
        try:
            pags_txt, frac, mapa, disc = cargar(clave)
        except Exception as e:  # noqa
            emite(f"{clave}  [ERROR]  {e}")
            resumen.append((clave, "ERROR", collections.Counter(), len(citas[clave])))
            continue
        modo = "OCR" if frac < 0.5 else "texto"
        d = DESPLAZAMIENTO.get(clave, DESPL_EXTRA.get(clave))
        emite(f"{clave}  [LOCAL: {modo}; {len(pags_txt)} págs. PDF; mapa de encabezados: {len(mapa)} págs.; "
              f"desplazamiento fijo: {d if d is not None else 'ninguno'}; encabezados discrepantes: {len(disc)}]")
        c = collections.Counter()
        for loc in citas[clave]:
            pags = paginas_del_localizador(loc)
            eqs = ecuaciones_del_localizador(loc)
            secs = secciones_del_localizador(loc)
            if not (eqs or secs):
                emite(f"    (solo páginas, figuras o tablas) {loc}  -> pp. {pags}")
                continue
            pdfs = {}
            for p in pags:
                q = pdf_de(clave, p)
                if q is not None:
                    pdfs[p] = q
            if pags and not pdfs:
                emite(f"    MAPA  {loc}  -> pp. {pags} sin correspondencia con el PDF local")
                c["MAPA"] += 1
                continue
            for e in eqs:
                bus = "(" + e + ")"
                donde = []
                for p, q in pdfs.items():
                    capa, o = textos_pagina(clave, q)
                    if bus in capa:
                        donde.append((p, "OK"))
                    elif o is not None and bus in o:
                        donde.append((p, "OK-OCR"))
                if not donde:
                    for p, q in pdfs.items():
                        capa, o = textos_pagina(clave, q, forzar_ocr=True)
                        if o and bus in o:
                            donde.append((p, "OK-OCR"))
                if donde:
                    c[donde[0][1]] += 1
                    emite(f"    {donde[0][1]:7s} ec. ({e}) en p. {[x[0] for x in donde]}   {loc}")
                else:
                    c["REV"] += 1
                    emite(f"    REV     ec. ({e}) no hallada en pp. {pags}   {loc}")
            for s in secs:
                pat = patron_seccion(s)
                if pags:
                    donde = []
                    for p, q in pdfs.items():
                        capa, o = textos_pagina(clave, q)
                        if pat.search(pags_txt[q - 1]) or (o and pat.search(o)):
                            donde.append(p)
                    if donde:
                        c["OK" if modo == "texto" else "OK-OCR"] += 1
                        emite(f"    OK      sección {s} encabeza en p. {donde}   {loc}")
                        continue
                    primera = min(pdfs)
                    previa = None
                    for q in range(pdfs[primera] - 1, max(0, pdfs[primera] - 16), -1):
                        if pat.search(pags_txt[q - 1]):
                            previa = q
                            break
                    if previa is not None:
                        c["CERCA"] += 1
                        emite(f"    CERCA   sección {s} encabeza en la página impresa {primera - (pdfs[primera] - previa)}, "
                              f"{pdfs[primera] - previa} páginas antes de p. {primera}   {loc}")
                        continue
                    c["REV"] += 1
                    emite(f"    REV     sección {s} no hallada en ni antes de pp. {pags}   {loc}")
                else:
                    hits = [i + 1 for i, t in enumerate(pags_txt) if pat.search(t)]
                    if not hits and modo == "OCR":
                        pass
                    if hits:
                        c["DOC"] += 1
                        emite(f"    DOC     sección {s} en PDF {hits[:3]}   {loc}")
                    else:
                        c["REV"] += 1
                        emite(f"    REV     sección {s} no hallada como encabezado en el documento   {loc}")
        resumen.append((clave, modo, c, len(citas[clave])))
        tot.update(c)

    emite("=" * 78)
    emite("Resumen por fuente (elementos comprobados: ecuaciones y secciones)")
    emite("=" * 78)
    for clave, modo, c, n in resumen:
        emite(f"  {clave:26s} OK {c['OK']:4d}  OK-OCR {c['OK-OCR']:3d}  CERCA {c['CERCA']:3d}  "
              f"DOC {c['DOC']:3d}  REV {c['REV']:3d}  MAPA {c['MAPA']:2d}   ({n:2d} localizadores)  {modo}")
    emite(f"  {'TOTAL':26s} OK {tot['OK']:4d}  OK-OCR {tot['OK-OCR']:3d}  CERCA {tot['CERCA']:3d}  "
          f"DOC {tot['DOC']:3d}  REV {tot['REV']:3d}  MAPA {tot['MAPA']:2d}  PENDIENTE {tot['PENDIENTE']:2d}")
    with open(os.path.join(AQUI, "resultados", "verificacion_localizadores.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(sal) + "\n")
    print("\n".join(sal[-(len(resumen) + 6):]))


if __name__ == "__main__":
    main()
