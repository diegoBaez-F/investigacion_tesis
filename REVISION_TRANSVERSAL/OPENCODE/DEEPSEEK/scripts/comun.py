#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Utilidades compartidas por los scripts de verificación.
Solo lectura: no modifica el manuscrito ni la biblioteca.
"""
import os, re

RAIZ = "/home/dbaez/tesis_maestria"
BIBLIOTECA = "/home/dbaez/biblioteca_tesis"
CAPITULO2 = sorted(
    os.path.join(RAIZ, "capitulos", f)
    for f in os.listdir(os.path.join(RAIZ, "capitulos"))
    if f.startswith("02_") and f.endswith(".tex")
)

# Nombre del ejemplar local asociado a cada clave, también para fichas sin paginación.
# La ruta completa se resuelve indexando BIBLIOTECA, de modo que no depende de
# la organización en subdirectorios.
ARCHIVO = {
    "seinfeld2016": "Seinfeld_Pandis_Atmospheric_Chemistry_and_Physics.pdf",
    "vallero2008": "Vallero_Fundamentals_of_Air_Pollution.pdf",
    "usepa2025appL": "CFR-2025-title40-vol2-part50-appL.html",
    "usepa2016fr": "FR-2016-08-24-2016-18768.htm",
    "finlaysonpitts2000": "Finlayson_Pitts_Chemistry_of_the_Atmosphere.pdf",
    "wmo2016aerosol": "FINAL_GAW_227.pdf",
    "usepa1999io13": "mthd-1-3.pdf",
    "holton2004": "Holton_An_Introduction_to_Dynamic_Meteorology.pdf",
    "jacobson2005": "Jacobson_Fundamentals_of_Atmospheric_Modeling.pdf",
    "wallacehobbs2006": "Wallace_Hobbs_Atmospheric_Science.pdf",
    "stull1988": "Stull_An_Introduction_to_Boundary_Layer_Meteorology.pdf",
    "vera2006salljex": "Vera_et_al_2006_The_South_American_Low_Level_Jet_Experiment.pdf",
    "wangfu2004sallj": "Wang_Fu_2004_Influence_of_Cross_Andes_Flow_on_the_South_American_Low_Level_Jet.pdf",
    "insel2010andes": "Insel_et_al_2010_Influence_of_the_Andes_Mountains_publicacion_anticipada.pdf",
    "aluie2013": "Aluie_2013_Scale_decomposition_arXiv_1012.5877v2.pdf",
    "hanna1982dispersion": "Hanna_Briggs_Hosker_Handbook_on_Atmospheric_Diffusion.pdf",
    "freitas2007plumerise": "Freitas_et_al_2007_Plume_rise_vegetation_fires.pdf",
    "shumway2011": "Shumway2011.pdf",
    "brockwell2016": "Brockwell2016.pdf",
    "durrett2019": "Durrett2019.pdf",
    "williams1991": "Williams1991.pdf",
    "hsieh2023": "Hsieh2023.pdf",
    "vonstorch1999": "VonStorch1999.pdf",
    "brockwell1987": "Brockwell1987.pdf",
    "boydvandenberghe2004": "Boyd2004.pdf",
    "hamilton1994": "Hamilton1994.pdf",
    "lim2020tft": "Lim2021.pdf",
    "gneiting2010point": "Gneiting2011.pdf",
    "wilks2006": "Wilks2006.pdf",
    "gneitingraftery2007": "Gneiting2007.pdf",
    "hastie2009c3": "Hastie2009.pdf",
    "breiman2001rf": "Breiman2001.pdf",
    "friedman2001gbm": "Friedman2001.pdf",
    "chen2016xgboost": "Chen2016.pdf",
    "goodfellow2016c5": "Goodfellow2016.pdf",
    "prince2023c5": "Prince2023.pdf",
    "hochreiter1997c5": "Hochreiter1997.pdf",
    "cho2014c5": "Cho2014.pdf",
    "bai2018c5": "Bai2018.pdf",
    "bahdanau2015c5": "Bahdanau2015.pdf",
    "vaswani2017c5": "Vaswani2017.pdf",
    "nie2023c5": "Nie2023.pdf",
    "liu2024c5": "Liu2024.pdf",
    "kim2022c5": "Kim2022.pdf",
    "zeng2023c5": "Zeng2023.pdf",
    "oreshkin2020c5": "Oreshkin2020.pdf",
    "challu2023c5": "Challu2023.pdf",
    "ba2016c5": "Ba2016.pdf",
    "xiong2020c5": "Xiong2020.pdf",
    "PanYang2010": "Pan2010.pdf",
    "Hu2022LoRA": "Hu2022.pdf",
    "Ansari2024Chronos": "Ansari2024.pdf",
    "Ansari2025Chronos2": "Ansari2025.pdf",
    "Das2024TimesFM": "Das2024.pdf",
    "GoogleTimesFM10Card": "Google2024_TimesFM10.md",
    "Woo2024Moirai": "Woo2024.pdf",
    "Ekambaram2024TTM": "Ekambaram2024.pdf",
    "Goswami2024MOMENT": "Goswami2024.pdf",
    "reichstein2019c7": "Reichstein2019.pdf",
    "menut2021c7": "Menut2021.pdf",
    "glahnlowry1972c7": "Glahn1972.pdf",
    "willard2023c7": "Willard2023.pdf",
    "raissi2019c7": "Raissi2019.pdf",
    "tashman2000c7": "Tashman2000.pdf",
    "bergmeir2018c7": "Bergmeir2018.pdf",
    "dieboldmariano1995c7": "Diebold1995.pdf",
    "clarkwest2005c7": "ClarkWest2005.pdf",
    "lerch2017c7": "Lerch2017.pdf",
    "thorarinschuhen2018c7": "Vannitsem2018.pdf",
    "shmueli2010c7": "Shmueli2010.pdf",
    "strobl2008c7": "Strobl2008.pdf",
}

# Página impresa = página PDF + desplazamiento (determinado por cotejo directo).
DESPLAZAMIENTO = {
    "seinfeld2016": -28, "holton2004": -13, "wallacehobbs2006": -17, "jacobson2005": -16,
    "shumway2011": -13, "hastie2009c3": -19, "wilks2006": -19, "durrett2019": -8,
    "williams1991": -14, "vallero2008": -25, "finlaysonpitts2000": -23, "wmo2016aerosol": -9,
    "hanna1982dispersion": -8,
}

# Comandos de biblatex que emiten citas con grupos [nota]{claves}.
COMANDOS = ("parencites", "textcites", "cites", "parencite", "textcite", "cite",
            "autocites", "autocite", "smartcite", "footcites", "footcite",
            "citeauthor", "citeyear", "citetitle")
_RE_CMD = re.compile(r"\\(" + "|".join(COMANDOS) + r")(?![A-Za-z])")
_RE_GRUPO = re.compile(r"\s*(\[[^\]]*\])?\s*(\[[^\]]*\])?\s*\{([^}]*)\}")


def parsear_citas(texto):
    """Devuelve (comando, posicion, grupos) con grupos = [(prenota, postnota, [claves])]."""
    for m in _RE_CMD.finditer(texto):
        pos = m.end()
        grupos = []
        while True:
            g = _RE_GRUPO.match(texto, pos)
            if not g or (g.group(1) is None and g.group(2) is None and g.group(3) is None):
                break
            grupos.append((g.group(1), g.group(2), [k.strip() for k in g.group(3).split(",") if k.strip()]))
            pos = g.end()
            if pos >= len(texto) or texto[pos] not in "[{":
                break
        yield m.group(1), m.start(), grupos


_INDICE = None


def indice_biblioteca():
    """Nombre de archivo -> ruta completa en la biblioteca."""
    global _INDICE
    if _INDICE is None:
        _INDICE = {}
        for base, _, archivos in os.walk(BIBLIOTECA):
            for a in archivos:
                _INDICE.setdefault(a, os.path.join(base, a))
    return _INDICE


def ruta_pdf(clave):
    return indice_biblioteca().get(ARCHIVO[clave]) if clave in ARCHIVO else None


def estado_documental(clave):
    """Distingue la falta de correspondencia de un archivo esperado no localizado."""
    if clave not in ARCHIVO:
        return "SIN_CATALOGAR"
    ruta = ruta_pdf(clave)
    return "LOCAL" if ruta is not None and os.path.isfile(ruta) else "ARCHIVO_NO_LOCALIZADO"


def claves_bib():
    with open(os.path.join(RAIZ, "bibliografia", "referencias.bib"), encoding="utf-8") as f:
        bib = f.read()
    return [c.strip() for c in re.findall(r"@\w+\{([^,\s]+)\s*,", bib)]
