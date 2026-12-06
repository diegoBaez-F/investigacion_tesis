#!/usr/bin/env python3
"""
01_inventario_y_consulta_api.py
1) Inventaría todos los archivos de /home/dbaez/biblioteca_tesis/ con tamaño y SHA-256.
2) Consulta OpenAlex (API pública oficial) para verificar metadatos, DOIs y enlaces OA PDF
   de los estudios primarios candidatos para EA5 sin duplicar ejemplares existentes.
"""
import hashlib
import json
import urllib.parse
import urllib.request
from pathlib import Path

BIB_DIR = Path("/home/dbaez/biblioteca_tesis")
OUT_DIR = Path("/home/dbaez/investigacion_tesis/ESTADO_DEL_ARTE/EA5/ANTIGRAVITY/CARBON/trabajo")
OUT_DIR.mkdir(parents=True, exist_ok=True)

# 1. Inventario SHA-256 de toda la biblioteca existente
rows = []
for p in sorted(BIB_DIR.rglob("*")):
    if p.is_file():
        h = hashlib.sha256(p.read_bytes()).hexdigest()
        rows.append((str(p.relative_to(BIB_DIR)), p.stat().st_size, h))

inv_path = OUT_DIR / "inventario_biblioteca_existente.tsv"
with inv_path.open("w", encoding="utf-8") as f:
    f.write("rel_path\tsize_bytes\tsha256\n")
    for r in rows:
        f.write(f"{r[0]}\t{r[1]}\t{r[2]}\n")
print(f"Inventariados {len(rows)} archivos en {inv_path}")

# 2. Consultas focalizadas en OpenAlex
QUERIES = [
    ("Bertrand_Petetin_CAMS_MOS", "Model Output Statistics CAMS machine learning PM10 PM2.5"),
    ("Keller_GEOS_CF_ML", "Keller Knowland GEOS-CF machine learning bias"),
    ("Ivatt_Evans_bias_ACP", "Ivatt Evans machine learning bias GEOS-Chem"),
    ("Qiu_Kelp_Smoke_CTM_ML", "Evaluating Chemical Transport and Machine Learning Models for Wildfire Smoke PM2.5"),
    ("Saide_Santiago_WRF_Chem", "Saide Forecasting urban PM10 and PM2.5 Santiago WRF-Chem"),
    ("Saide_Santiago_DA_2016", "Saide Santiago assimilation WRF-Chem PM2.5"),
    ("Lopez_Restrepo_Aburra", "Lopez-Restrepo Aburra Valley LOTOS-EUROS assimilation"),
    ("Diaz_Robles_Santiago_2026", "Evaluating and Optimizing Air Quality Forecasting for Critical Particulate Matter Episodes in the Santiago Metropolitan Region"),
    ("Bocquet_2015_DA_ACP", "Bocquet Data assimilation in atmospheric chemistry models current status"),
    ("Inness_2019_CAMS_ACP", "Inness The CAMS reanalysis of atmospheric composition"),
    ("FastCTM_Lyu_2025", "FastCTM Atmospheric chemical transport modelling with a principle-informed neural network"),
    ("Sturm_Wexler_conserving", "Sturm Wexler mass- and energy-conserving framework machine learning photochemistry"),
    ("Kelp_neural_chemistry", "Kelp neural network atmospheric chemistry solver autoregressive"),
    ("Aurora_Bodnar", "Aurora A Foundation Model of the Atmosphere Bodnar"),
    ("Trajectory_ML_PM25_OA", "HYSPLIT back-trajectory machine learning PM2.5 wildfire smoke forecast"),
    ("SouthAmerica_CTM_ML_PM25", "WRF-Chem OR CHIMERE OR CMAQ machine learning PM2.5 Brazil OR Chile OR Argentina OR Colombia"),
    ("PINN_air_pollution_dispersion", "physics-informed neural network atmospheric dispersion air pollution PM2.5"),
]

results_out = []
for tag, q in QUERIES:
    url = "https://api.openalex.org/works?" + urllib.parse.urlencode({
        "search": q,
        "per-page": 5,
        "mailto": "investigacion@una.py",
    })
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "EA5-Research/1.0"})
        with urllib.request.urlopen(req, timeout=20) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        items = data.get("results", [])
        print(f"\n=== {tag} ({len(items)} hits) ===")
        for w in items:
            doi = w.get("doi") or ""
            title = (w.get("title") or "").replace("\n", " ")
            yr = w.get("publication_year")
            oa = (w.get("open_access") or {})
            oa_url = oa.get("oa_url") or ""
            loc = (w.get("primary_location") or {})
            src = ((loc.get("source") or {}).get("display_name")) or ""
            pdf_url = loc.get("pdf_url") or oa_url
            auths = ", ".join(
                (a.get("author") or {}).get("display_name", "")
                for a in (w.get("authorships") or [])[:4]
            )
            line = f"  [{yr}] {auths} | {title[:95]} | {src} | DOI:{doi} | PDF:{pdf_url}"
            print(line)
            results_out.append({
                "tag": tag, "year": yr, "authors": auths, "title": title,
                "source": src, "doi": doi, "is_oa": oa.get("is_oa"), "pdf_url": pdf_url
            })
    except Exception as e:
        print(f"Error en {tag}: {e}")

(OUT_DIR / "openalex_candidatos_ea5.json").write_text(
    json.dumps(results_out, ensure_ascii=False, indent=2), encoding="utf-8"
)
