#!/usr/bin/env python3
import hashlib
import json
import os
import subprocess
import urllib.request

BIB_ROOT = "/home/dbaez/biblioteca_tesis"
WORK_DIR = "/home/dbaez/investigacion_tesis/ESTADO_DEL_ARTE/EA5/ANTIGRAVITY/CARBON/trabajo"
TXT_DIR = os.path.join(WORK_DIR, "textos")
INV_PATH = os.path.join(WORK_DIR, "inventario_biblioteca_existente.tsv")
REG_DL = os.path.join(WORK_DIR, "registro_descargas_ea5.tsv")

UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) ResearchBot/1.0 (mailto:dbaez@fiuna.edu.py)"

existing_sha = {}
for path in (INV_PATH, REG_DL):
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            next(f, None)
            for line in f:
                parts = line.strip().split("\t")
                sha = parts[-1] if path == INV_PATH else (parts[6] if len(parts) > 6 else "")
                rel = parts[0] if path == INV_PATH else parts[1]
                if len(sha) == 64:
                    existing_sha[sha] = rel

# Find exact DOI for Longo CCATT-BRAMS GMD / ACP South America biomass burning
longo_url = None
longo_doi = None
req = urllib.request.Request(
    "https://api.openalex.org/works?search=CCATT-BRAMS+South+America+biomass+burning+Longo+Freitas&per-page=3",
    headers={"User-Agent": UA},
)
with urllib.request.urlopen(req, timeout=20) as r:
    d = json.loads(r.read().decode("utf-8"))
for w in d.get("results", []):
    doi = (w.get("doi") or "").replace("https://doi.org/", "")
    oa = (w.get("best_oa_location") or {}).get("pdf_url") or ""
    print("Longo candidate:", w.get("publication_year"), doi, w.get("display_name"), oa)
    if oa.endswith(".pdf") and ("copernicus" in oa or "gmd" in oa or "acp" in oa) and not longo_url:
        longo_url = oa
        longo_doi = doi

targets = [
    ("Bertrand2023_CAMS_ML_ACP.pdf", "inteligencia_artificial/08_evaluacion_y_calidad_aire/Bertrand2023_CAMS_ML_ACP.pdf", "10.5194/acp-23-5317-2023", "https://acp.copernicus.org/articles/23/5317/2023/acp-23-5317-2023.pdf"),
    ("IvattEvans2020_GEOSChem_XGB_ACP.pdf", "inteligencia_artificial/08_evaluacion_y_calidad_aire/IvattEvans2020_GEOSChem_XGB_ACP.pdf", "10.5194/acp-20-8063-2020", "https://acp.copernicus.org/articles/20/8063/2020/acp-20-8063-2020.pdf"),
    ("Kelp2022_OnlineChemSolver_EarthArXiv.pdf", "inteligencia_artificial/07_fisica_ia/Kelp2022_OnlineChemSolver_EarthArXiv.pdf", "10.1029/2021MS002926 (preprint EarthArXiv)", "https://eartharxiv.org/repository/object/2886/download/6798/"),
]
if longo_url:
    targets.append(("Longo2013_CCATT_BRAMS_GMD.pdf", "ciencias_atmosfericas/circulacion_regional/Longo2013_CCATT_BRAMS_GMD.pdf", longo_doi, longo_url))

new_rows = []
for fname, rel_dest, doi, url in targets:
    dest = os.path.join(BIB_ROOT, rel_dest)
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=45) as r:
            blob = r.read()
        if not blob.startswith(b"%PDF-"):
            print(f"[SKIP-NO-PDF] {fname}: {blob[:24]}")
            continue
        sha = hashlib.sha256(blob).hexdigest()
        if sha in existing_sha:
            print(f"[DUP] {fname} == {existing_sha[sha]}")
            continue
        with open(dest, "wb") as f:
            f.write(blob)
        existing_sha[sha] = rel_dest
        pinfo = subprocess.run(["pdfinfo", dest], capture_output=True, text=True).stdout
        pages = 0
        for ln in pinfo.splitlines():
            if ln.startswith("Pages:"):
                pages = int(ln.split(":", 1)[1].strip())
        txt_out = os.path.join(TXT_DIR, fname.replace(".pdf", ".txt"))
        subprocess.run(["pdftotext", "-layout", dest, txt_out], check=False)
        new_rows.append([fname, rel_dest, doi, url, str(len(blob)), str(pages), sha, "descargado_verificado"])
        print(f"[OK] {rel_dest} | {pages} pp | {len(blob)} B | {sha[:16]}")
    except Exception as e:
        print(f"[ERR] {fname}: {e}")

with open(REG_DL, "a", encoding="utf-8") as f:
    for row in new_rows:
        f.write("\t".join(row) + "\n")

# Also extract text for pre-existing library PDFs if not already in textos/
preexisting = [
    ("CAMSRegional2025.txt", "ciencias_atmosfericas/CAMSRegional2025.pdf"),
    ("Pachon2024.txt", "ciencias_atmosfericas/circulacion_regional/Pachon2024.pdf"),
    ("Li2020.txt", "ciencias_atmosfericas/circulacion_regional/Li2020.pdf"),
    ("Vu2022.txt", "inteligencia_artificial/08_evaluacion_y_calidad_aire/Vu2022.pdf"),
    ("Karniadakis2021.txt", "inteligencia_artificial/07_fisica_ia/Karniadakis2021.pdf"),
    ("Reichstein2019.txt", "inteligencia_artificial/07_fisica_ia/Reichstein2019.pdf"),
    ("Willard2023.txt", "inteligencia_artificial/07_fisica_ia/Willard2023.pdf"),
    ("Aira2026_NO2_BuenosAires.txt", "inteligencia_artificial/08_evaluacion_y_calidad_aire/Aira2026_NO2_BuenosAires.pdf"),
    ("Recalde2021.txt", "inteligencia_artificial/08_evaluacion_y_calidad_aire/Recalde2021.pdf"),
]
for tname, relp in preexisting:
    outp = os.path.join(TXT_DIR, tname)
    srcp = os.path.join(BIB_ROOT, relp)
    if os.path.exists(srcp) and not os.path.exists(outp):
        subprocess.run(["pdftotext", "-layout", srcp, outp], check=False)
        print(f"[TXT] {tname}")
print("LISTO 02c")
