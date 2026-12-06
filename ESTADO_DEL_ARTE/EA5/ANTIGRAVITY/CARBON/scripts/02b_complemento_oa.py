#!/usr/bin/env python3
import hashlib
import json
import os
import subprocess
import urllib.parse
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
            header = next(f, "").strip().split("\t")
            for line in f:
                parts = line.strip().split("\t")
                if len(parts) >= 4:
                    sha = parts[-1] if path == INV_PATH else (parts[6] if len(parts) > 6 else "")
                    rel = parts[0] if path == INV_PATH else parts[1]
                    if len(sha) == 64:
                        existing_sha[sha] = rel

queries = [
    ("Bertrand_Petetin_PM_ACP", "https://api.openalex.org/works?search=Petetin+CAMS+PM2.5+machine+learning+post-processing&per-page=5"),
    ("Kelp_2022_JAMES", "https://api.openalex.org/works/https://doi.org/10.1029/2021ms002926"),
    ("Keller_2021_GEOSCF", "https://api.openalex.org/works/https://doi.org/10.1029/2020ms002413"),
    ("Casallas_Bogota_ML_WRF", "https://api.openalex.org/works?search=Casallas+Bogota+PM2.5+WRF+machine+learning&per-page=5"),
    ("SouthAmerica_Smoke_CTM", "https://api.openalex.org/works?search=South+America+biomass+burning+PM2.5+CCATT-BRAMS+OR+WRF-Chem+forecast&per-page=6"),
    ("Ivatt_Evans_2020_ACP", "https://api.openalex.org/works?search=Improving+the+prediction+of+an+atmospheric+chemistry+transport+model+using+gradient-boosted+regression+trees&per-page=3"),
]

found = []
for label, url in queries:
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=20) as r:
            data = json.loads(r.read().decode("utf-8"))
        items = data["results"] if "results" in data else [data]
        print(f"=== {label} ===")
        for w in items:
            doi = w.get("doi") or ""
            yr = w.get("publication_year")
            title = (w.get("display_name") or "").replace("\n", " ")
            oa = (w.get("best_oa_location") or {}).get("pdf_url") or (w.get("open_access") or {}).get("oa_url") or ""
            locs = [loc.get("pdf_url") for loc in (w.get("locations") or []) if loc.get("pdf_url")]
            print(f"  [{yr}] {doi} | {title[:85]} | oa={oa} | locs={locs[:3]}")
            found.append({"label": label, "year": yr, "doi": doi, "title": title, "oa": oa, "locs": locs})
    except Exception as e:
        print(f"Error {label}: {e}")

with open(os.path.join(WORK_DIR, "openalex_complemento.json"), "w", encoding="utf-8") as f:
    json.dump(found, f, indent=2, ensure_ascii=False)
