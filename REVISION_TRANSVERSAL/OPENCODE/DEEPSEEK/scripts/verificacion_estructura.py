#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Verificación estructural del capítulo 2 (marco teórico) y de su bibliografía.
Comprueba etiquetas, referencias cruzadas, numeración de ecuaciones, figuras,
cobertura de citas y uniformidad notacional. Solo lee: no modifica el manuscrito.
Salida: resultados/verificacion_estructura.txt
"""
import re, glob, os, collections, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import parsear_citas

RAIZ = "/home/dbaez/tesis_maestria"
CAP = sorted(glob.glob(os.path.join(RAIZ, "capitulos", "*.tex")))
CAP2 = [p for p in CAP if os.path.basename(p).startswith("02_")]
BIB = os.path.join(RAIZ, "bibliografia", "referencias.bib")
AUX = os.path.join(RAIZ, "capitulos", "02_marco_teorico.aux")

def leer(p):
    with open(p, encoding="utf-8") as f:
        return f.read()

out = []
def emite(s=""):
    out.append(s)

def contar(patron, textos):
    n = 0; donde = collections.Counter()
    for p, t in textos:
        k = len(re.findall(patron, t))
        if k: donde[os.path.basename(p)] = k
        n += k
    return n, donde

textos = [(p, leer(p)) for p in CAP]
textos2 = [(p, leer(p)) for p in CAP2]
bib = leer(BIB)

emite("=" * 78)
emite("1. Archivos examinados")
emite("=" * 78)
for p, t in textos2:
    emite(f"  {os.path.basename(p):48s} {len(t.splitlines()):5d} líneas  {len(t):7d} caracteres")
emite(f"  Total capítulo 2: {sum(len(t.splitlines()) for _, t in textos2)} líneas, "
      f"{sum(len(t) for _, t in textos2)} caracteres")

# ---------------------------------------------------------------- etiquetas
emite()
emite("=" * 78)
emite("2. Etiquetas y referencias cruzadas (todos los capítulos)")
emite("=" * 78)
labels = collections.OrderedDict()
for p, t in textos:
    for m in re.finditer(r"\\label\{([^}]*)\}", t):
        labels.setdefault(m.group(1), []).append(os.path.basename(p))
dup = {k: v for k, v in labels.items() if len(v) > 1}
refs = collections.Counter()
for p, t in textos:
    for m in re.finditer(r"\\(?:eqref|ref|autoref|cref|Cref|pageref|vref)\{([^}]*)\}", t):
        for k in m.group(1).split(","):
            refs[k.strip()] += 1
faltan = sorted(k for k in refs if k not in labels)
sinuso = [k for k in labels if k not in refs]
sec_sin_uso = [k for k in sinuso if k.startswith(("sec:", "subsec:", "cap:", "chap:"))]
eq_sin_uso = [k for k in sinuso if k.startswith("eq:")]
fig_sin_uso = [k for k in sinuso if k.startswith(("fig:", "tab:"))]
emite(f"  Etiquetas definidas en capitulos/*.tex: {len(labels)}")
emite(f"  Etiquetas duplicadas: {len(dup)} {dup if dup else ''}")
emite(f"  Claves referenciadas distintas: {len(refs)}; referencias totales: {sum(refs.values())}")
emite(f"  Referencias sin etiqueta definida: {len(faltan)} {faltan if faltan else ''}")
emite(f"  Etiquetas definidas y nunca referenciadas: {len(sinuso)}")
emite(f"    de sección/subsección: {len(sec_sin_uso)} -> {sec_sin_uso}")
emite(f"    de ecuación: {len(eq_sin_uso)}")
emite(f"    de figura/tabla: {len(fig_sin_uso)} -> {fig_sin_uso}")
emite(f"    otras: {len(sinuso) - len(sec_sin_uso) - len(eq_sin_uso) - len(fig_sin_uso)}")

# ------------------------------------------------- numeración de ecuaciones
emite()
emite("=" * 78)
emite("3. Numeración de ecuaciones (capitulos/02_marco_teorico.aux)")
emite("=" * 78)
aux = leer(AUX)
eqs = []
for m in re.finditer(r"\\newlabel\{(eq:[^}]*)\}\{\{(\d+)\.(\d+)\}\{(\d+)\}\{[^}]*\}\{equation\.\d+\.\d+\}", aux):
    eqs.append((m.group(1), int(m.group(2)), int(m.group(3)), int(m.group(4))))
nums = [(c, n) for _, c, n, _ in eqs]
esperado = [(2, i) for i in range(1, len(nums) + 1)]
huecos = sorted(set(range(1, max(n for _, n in nums) + 1)) - set(n for _, n in nums))
repe = [k for k, v in collections.Counter(nums).items() if v > 1]
emite(f"  Ecuaciones con etiqueta en el aux: {len(eqs)}")
emite(f"  Secuencia: ({nums[0][0]}.{nums[0][1]}) a ({nums[-1][0]}.{nums[-1][1]})")
emite(f"  Continua desde 2.1: {nums == esperado}; números ausentes: {huecos}; repetidos: {repe}")
entornos = sum(len(re.findall(r"\\begin\{equation\}", t)) for _, t in textos2)
alineadas = sum(len(re.findall(r"\\begin\{aligned\}", t)) for _, t in textos2)
emite(f"  Entornos equation en las fuentes: {entornos}; bloques aligned internos: {alineadas}")

# ----------------------------------------------------- referencias a mano
emite()
emite("=" * 78)
emite("4. Referencias numéricas escritas a mano del tipo (2.nnn)")
emite("=" * 78)
conj = set(nums)
mano = []
for p, t in textos2:
    for i, linea in enumerate(t.splitlines(), 1):
        for m in re.finditer(r"(?<![\\(eqref{])\((\d+)\.(\d+)\)", linea):
            if (int(m.group(1)), int(m.group(2))) in conj:
                mano.append((os.path.basename(p), i, m.group(0)))
for f, i, s in mano:
    emite(f"  {f}:{i}  {s}")
emite(f"  Total: {len(mano)}")
emite("  Nota: los números (a.b) entre paréntesis que citan ecuaciones de libros se excluyeron")
emite("  automáticamente salvo coincidencia casual con una ecuación propia.")

# ------------------------------------------------------------ figuras
emite()
emite("=" * 78)
emite("5. Figuras y tablas")
emite("=" * 78)
figs_def = collections.OrderedDict()
for p, t in textos2:
    for m in re.finditer(r"\\includegraphics(?:\[[^\]]*\])?\{([^}]*)\}", t):
        figs_def.setdefault(m.group(1), []).append(os.path.basename(p))
emite(f"  \\includegraphics en el capítulo 2: {len(figs_def)}")
for f, usos in figs_def.items():
    ruta = os.path.join(RAIZ, f)
    emite(f"    {'OK ' if os.path.exists(ruta) else 'FALTA'} {f}  {usos}")
emite(f"  Archivos PDF en figuras/: {len(glob.glob(os.path.join(RAIZ, 'figuras', '*.pdf')))}")
emite(f"  Entornos figure: {sum(len(re.findall(r'\\begin\{figure\}', t)) for _, t in textos2)}; "
      f"table: {sum(len(re.findall(r'\\begin\{table\}', t)) for _, t in textos2)}")

# --------------------------------------------------------- notación PM2.5
emite()
emite("=" * 78)
emite("6. Variantes de notación para PM2.5 en el capítulo 2")
emite("=" * 78)
variantes = [
    (r"\\text\{PM\}_\{2\{,\}5\}", r"\text{PM}_{2{,}5}"),
    (r"\\mathrm\{PM\}_\{2\{,\}5\}", r"\mathrm{PM}_{2{,}5}"),
    (r"\\mathrm\{PM\}_\{2,5\}", r"\mathrm{PM}_{2,5}"),
    (r"PM\$_\{2\{,\}5\}\$", "PM$_{2{,}5}$"),
    (r"PM\$_\{2,5\}\$", "PM$_{2,5}$"),
]
total_pm = 0
for pat, nombre in variantes:
    n, donde = contar(pat, textos2)
    total_pm += n
    det = ", ".join(f"{k.replace('02_', '')}:{v}" for k, v in sorted(donde.items()))
    emite(f"  {nombre:22s} {n:3d}   ({det})")
emite(f"  Total de ocurrencias: {total_pm}")
for p, t in textos2:
    for i, linea in enumerate(t.splitlines(), 1):
        if re.search(r"PM[_\\]", linea) and not re.search(r"\\text\{PM\}_\{2\{,\}5\}", linea):
            pass
lineas_raras = []
for p, t in textos2:
    for i, linea in enumerate(t.splitlines(), 1):
        for m in re.finditer(r"PM", linea):
            ctx = linea[m.start(): m.start() + 22]
            if "PM" in ctx and not re.match(r"\\text\{PM\}_\{2\{,\}5\}", ctx):
                lineas_raras.append((os.path.basename(p).replace("02_", ""), i, ctx.replace("\n", " ")))
emite("  Ocurrencias que no usan \\text{PM}_{2{,}5} (archivo:línea, contexto):")
for f, i, c in lineas_raras:
    emite(f"    {f}:{i}  {c}")

# --------------------------------------------------------- porcentaje
emite()
emite("=" * 78)
emite("7. Espaciado antes del signo de porcentaje en el capítulo 2")
emite("=" * 78)
for pat, nombre in [(r"~\\%", "~\\%"), (r"\\,\\%", "\\,\\%"), (r"\\%", "total \\%")]:
    n, donde = contar(pat, textos2)
    det = ", ".join(f"{k.replace('02_', '')}:{v}" for k, v in sorted(donde.items()))
    emite(f"  {nombre:10s} {n:3d}   ({det})")
n_t, _ = contar(r"~\\%", textos2); n_c, _ = contar(r"\\,\\%", textos2); n_all, _ = contar(r"\\%", textos2)
emite(f"  Sin espacio antes: {n_all - n_t - n_c}")
for p, t in textos2:
    for i, linea in enumerate(t.splitlines(), 1):
        for m in re.finditer(r"(?<=[^~,])\\%", linea):
            emite(f"    sin espacio: {os.path.basename(p).replace('02_', '')}:{i}  ...{linea[max(0, m.start()-40):m.end()+3]}...")

# ---------------------------------------------- delimitadores y citas
emite()
emite("=" * 78)
emite("8. Delimitadores matemáticos y órdenes de cita por archivo")
emite("=" * 78)
for p, t in textos2:
    d = len(re.findall(r"(?<!\\)\$", t)) // 2
    pd = len(re.findall(r"\\\(", t))
    cor = len(re.findall(r"\\\[", t))
    cites = collections.Counter(re.findall(r"\\([A-Za-z]*cite[A-Za-z]*)", t))
    emite(f"  {os.path.basename(p).replace('02_', ''):46s} $..$:{d:4d}  \\(..\\):{pd:4d}  \\[..\\]:{cor:2d}  "
          f"citas:{sum(cites.values()):3d} {dict(cites)}")

emite()
emite("=" * 78)
emite("9. Citas consecutivas no agrupadas en el capítulo 2")
emite("=" * 78)
cons = []
for p, t in textos2:
    for i, linea in enumerate(t.splitlines(), 1):
        for m in re.finditer(r"\}\s+(\\(?:cites?|parencites?|textcites?)\[?[^\n]{0,80}?\{)", linea):
            cons.append((os.path.basename(p).replace("02_", ""), i, m.group(0)[:70]))
for f, i, s in cons:
    emite(f"  {f}:{i}  {s}")
emite(f"  Total: {len(cons)}")

# --------------------------------------------------------- bibliografía
emite()
emite("=" * 78)
emite("10. Cobertura de la bibliografía")
emite("=" * 78)
claves = re.findall(r"@\w+\{([^,\s]+)\s*,", bib)
claves = [c.strip() for c in claves]
tipos = re.findall(r"@(\w+)\{([^,\s]+)\s*,", bib)
emite(f"  Entradas en referencias.bib: {len(claves)}; claves duplicadas: {[k for k, v in collections.Counter(claves).items() if v > 1]}")
citadas = collections.Counter()
cap2 = set()
for p, t in textos:
    for cmd, pos, grupos in parsear_citas(t):
        for pre, post, ks in grupos:
            for k in ks:
                citadas[k] += 1
for p, t in textos2:
    for cmd, pos, grupos in parsear_citas(t):
        for pre, post, ks in grupos:
            cap2.update(ks)
emite(f"  Claves citadas en capitulos/*.tex: {len(citadas)}")
emite(f"  Citadas y ausentes en .bib: {sorted(k for k in citadas if k not in claves)}")
emite(f"  En .bib y nunca citadas: {sorted(k for k in claves if k not in citadas)}")
emite(f"  Citadas solo fuera del capítulo 2: {sorted(k for k in citadas if k not in cap2)}")
emite("  Tipos de entrada: " + str(dict(collections.Counter(t.lower() for t, _ in tipos))))
campos_req = {"article": ["author", "title", "journaltitle", "year"], "book": ["author", "title", "publisher", "year"],
              "incollection": ["author", "title", "year"], "inproceedings": ["author", "title", "year"],
              "techreport": ["author", "title", "year"], "online": ["author", "title", "year", "url"],
              "misc": ["author", "title", "year"], "report": ["author", "title", "year"], "legislation": ["author", "title", "year"]}
entradas = re.split(r"\n(?=@)", bib.strip())
incompletas = []
for e in entradas:
    m = re.match(r"@(\w+)\{([^,\s]+)\s*,", e)
    if not m: continue
    tipo, clave = m.group(1).lower(), m.group(2)
    req = campos_req.get(tipo, ["author", "title", "year"])
    ALIAS = {"journaltitle": "journaltitle|journal", "year": "year|date"}
    falt = [c for c in req if not re.search(r"\n\s*(?:" + ALIAS.get(c, c) + r")\s*=", e, flags=re.I)]
    if falt: incompletas.append((clave, falt))
emite(f"  Entradas sin campos básicos: {incompletas if incompletas else 'ninguna'}")

# ------------------------------------------------------- terminología
emite()
emite("=" * 78)
emite("11. Términos de dependencia temporal en el capítulo 2 (ocurrencias)")
emite("=" * 78)
for term in ["desfase", "rezago", "retardo", "rezag", "lag", "horizonte", "ventana", "erg[oó]dic", "estacionar"]:
    n, donde = contar(term, textos2)
    emite(f"  {term:12s} {n:4d}")

with open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                       "resultados", "verificacion_estructura.txt"), "w", encoding="utf-8") as f:
    f.write("\n".join(out) + "\n")
print("\n".join(out))
