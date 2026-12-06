#!/usr/bin/env python3
"""
02_recuperar_y_extraer_ea5.py
1) Resuelve DOIs exactos adicionales en Crossref/OpenAlex (Petetin/Bertrand CAMS MOS en ACP,
   Saide WRF-Chem Santiago en ACP, Kelp emulador químico autorregresivo).
2) Descarga únicamente PDFs primarios de acceso abierto verificados (cabecera %PDF-),
   comprobando ausencia de duplicados por SHA-256 contra los 155 archivos preexistentes.
3) Extrae texto con pdftotext -layout en trabajo/textos/ para lectura directa localizada
   con bajo consumo de tokens.
"""
import hashlib
import json
import subprocess
import urllib.parse
import urllib.request
from pathlib import Path

BIB_DIR = Path("/home/dbaez/biblioteca_tesis")
WORK_DIR = Path("/home/dbaez/investigacion_tesis/ESTADO_DEL_ARTE/EA5/ANTIGRAVITY/CARBON/trabajo")
TXT_DIR = WORK_DIR / "textos"
TXT_DIR.mkdir(parents=True, exist_ok=True)

# Cargar SHA-256 existentes
existing_hashes = {}
for line in (WORK_DIR / "inventario_biblioteca_existente.tsv").read_text(encoding="utf-8").splitlines()[1:]:
    rel, sz, sha = line.split("\t")
    existing_hashes[sha] = rel

UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 EA5-Academic-Audit/1.0"

def api_get_json(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=25) as r:
        return json.loads(r.read().decode("utf-8"))

# Paso 1: localizar DOIs exactos de Petetin/Bertrand (ACP MOS CAMS), Saide (Santiago WRF-Chem ACP) y Kelp (JAMES solver)
extra_queries = [
    ("Petetin_MOS_ACP", "https://api.crossref.org/works?query.author=Petetin&query.bibliographic=Model+Output+Statistics+CAMS&rows=5"),
    ("Bertrand_MOS_ACP", "https://api.crossref.org/works?query.author=Bertrand&query.bibliographic=CAMS+machine+learning+PM10+PM2.5&rows=5"),
    ("Saide_Santiago_ACP", "https://api.crossref.org/works?query.author=Saide&query.bibliographic=Santiago+WRF-Chem+PM10+PM2.5&rows=5"),
    ("Kelp_Chem_Solver", "https://api.crossref.org/works?query.author=Kelp&query.bibliographic=neural+network+atmospheric+chemistry&rows=6"),
    ("Cobourn_Hung_Traj", "https://api.crossref.org/works?query.author=Hung&query.bibliographic=wildfire+smoke+New+York+machine+learning+HYSPLIT&rows=4"),
]

dynamic_candidates = []
for tag, qurl in extra_queries:
    try:
        data = api_get_json(qurl)
        items = data.get("message", {}).get("items", [])
        print(f"--- Crossref {tag} ---")
        for it in items:
            doi = it.get("DOI", "")
            title = " ".join(it.get("title", [""]))
            yr = (it.get("issued", {}).get("date-parts", [[None]])[0][0])
            cont = " ".join(it.get("container-title", [""]))
            vol = it.get("volume", "")
            page = it.get("page", "")
            print(f"  [{yr}] {doi} | {cont} {vol}:{page} | {title[:90]}")
            if doi.startswith("10.5194/acp-") or doi.startswith("10.5194/gmd-"):
                # Construir URL directa Copernicus
                parts = doi.split("/")[1]  # e.g. acp-23-1234-2023
                j, v, p1, y = parts.split("-")[:4]
                host = "acp.copernicus.org" if j == "acp" else "gmd.copernicus.org"
                pdf_u = f"https://{host}/articles/{v}/{p1}/{y}/{parts}.pdf"
                dynamic_candidates.append((tag, doi, yr, title, pdf_u))
    except Exception as e:
        print(f"Crossref error {tag}: {e}")

with (WORK_DIR / "crossref_extra.json").open("w", encoding="utf-8") as f:
    json.dump(dynamic_candidates, f, ensure_ascii=False, indent=2)

# Lista curada de descargas OA candidatas (sin duplicar ninguno de los 155 archivos locales)
CANDIDATES = [
    # Eje 2: MOS / Corrección de sesgo CTM y comparación CTM vs ML en humo
    ("Qiu2024_Smoke_CTM_ML_EarthArXiv.pdf", "inteligencia_artificial/08_evaluacion_y_calidad_aire",
     "10.1021/acs.est.4c05922 (preprint EarthArXiv)", "https://eartharxiv.org/repository/object/7250/download/13860/"),
    ("Keller2021_GEOS_CF.pdf", "ciencias_atmosfericas",
     "10.1029/2020MS002413", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8244029/pdf/JAME-13-e2020MS002413.pdf"),
    ("Fang2023_Fusion_ML_CTM_GMD.pdf", "inteligencia_artificial/08_evaluacion_y_calidad_aire",
     "10.5194/gmd-16-4867-2023", "https://gmd.copernicus.org/articles/16/4867/2023/gmd-16-4867-2023.pdf"),
    ("dHondt2026_NeuralDownscaling_CTM.pdf", "inteligencia_artificial/08_evaluacion_y_calidad_aire",
     "10.21203/rs.3.rs-10627504/v1", "https://www.researchsquare.com/article/rs-10627504/latest.pdf"),
    # Eje 3: Asimilación de datos y reanálisis químico + Sudamérica (Colombia, Chile)
    ("Bocquet2015_DA_Chem_ACP.pdf", "ciencias_atmosfericas",
     "10.5194/acp-15-5325-2015", "https://acp.copernicus.org/articles/15/5325/2015/acp-15-5325-2015.pdf"),
    ("Inness2019_CAMS_Reanalysis_ACP.pdf", "ciencias_atmosfericas",
     "10.5194/acp-19-3515-2019", "https://acp.copernicus.org/articles/19/3515/2019/acp-19-3515-2019.pdf"),
    ("Saide2013_AOD_DA_WRFChem_ACP.pdf", "ciencias_atmosfericas",
     "10.5194/acp-13-10425-2013", "https://acp.copernicus.org/articles/13/10425/2013/acp-13-10425-2013.pdf"),
    ("LopezRestrepo2021_EnKF_Medellin.pdf", "inteligencia_artificial/08_evaluacion_y_calidad_aire",
     "10.3390/atmos12010091", "https://mdpi-res.com/d_attachment/atmosphere/atmosphere-12-00091/article_deploy/atmosphere-12-00091.pdf"),
    ("Hinestroza2023_WRF_LOTOSEUROS_Medellin.pdf", "ciencias_atmosfericas/circulacion_regional",
     "10.3390/atmos14040738", "https://mdpi-res.com/d_attachment/atmosphere/atmosphere-14-00738/article_deploy/atmosphere-14-00738.pdf"),
    # Sudamérica: Chile WRF-Chem + estadística/ML en episodios críticos
    ("DiazRobles2026_WRFChem_Santiago.pdf", "inteligencia_artificial/08_evaluacion_y_calidad_aire",
     "10.3390/su18083652", "https://mdpi-res.com/d_attachment/sustainability/sustainability-18-03652/article_deploy/sustainability-18-03652.pdf"),
    ("PerezMenares2018_WRF_ML_Santiago.pdf", "inteligencia_artificial/08_evaluacion_y_calidad_aire",
     "10.4209/aaqr.2018.01.0029", "https://aaqr.org/articles/aaqr-18-01-oa-0029.pdf"),
    # Eje 4: Híbridos físicamente guiados y conservación dura de masa
    ("Hettige2024_AirPhyNet_ICLR.pdf", "inteligencia_artificial/07_fisica_ia",
     "arXiv:2402.03784", "https://arxiv.org/pdf/2402.03784"),
    ("Dimri2026_TransNet_PM25.pdf", "inteligencia_artificial/07_fisica_ia",
     "10.1038/s44407-026-00052-x", "https://www.nature.com/articles/s44407-026-00052-x.pdf"),
    ("SturmWexler2020_ConservingML_GMD.pdf", "inteligencia_artificial/07_fisica_ia",
     "10.5194/gmd-13-4435-2020", "https://gmd.copernicus.org/articles/13/4435/2020/gmd-13-4435-2020.pdf"),
    # Eje 5: Emulación de CTM, microfísica regularizada y modelos fundacionales atmosféricos (Aurora)
    ("Lyu2025_FastCTM_GMD.pdf", "inteligencia_artificial/07_fisica_ia",
     "10.5194/gmd-18-6295-2025", "https://gmd.copernicus.org/articles/18/6295/2025/gmd-18-6295-2025.pdf"),
    ("Silva2021_AerosolEmulator_GMD.pdf", "inteligencia_artificial/07_fisica_ia",
     "10.5194/gmd-14-3067-2021", "https://gmd.copernicus.org/articles/14/3067/2021/gmd-14-3067-2021.pdf"),
    ("Bodnar2024_Aurora_arXiv.pdf", "inteligencia_artificial/07_fisica_ia",
     "arXiv:2405.13063 (Nature 2025, 10.1038/s41586-025-09005-y)", "https://arxiv.org/pdf/2405.13063"),
    ("Li2026_Aurora_PM25_ERL.pdf", "inteligencia_artificial/08_evaluacion_y_calidad_aire",
     "10.1088/1748-9326/ae90c2", "https://iopscience.iop.org/article/10.1088/1748-9326/ae90c2/pdf"),
]

# Añadir automáticamente Saide Santiago ACP y Petetin/Bertrand ACP si aparecieron en Crossref
for tag, doi, yr, title, pdf_u in dynamic_candidates:
    if tag == "Saide_Santiago_ACP" and "Santiago" in title or ("PM10" in title and "WRF" in title):
        CANDIDATES.append(("Saide2011_WRFChem_Santiago_ACP.pdf", "ciencias_atmosfericas/circulacion_regional", doi, pdf_u))
        break
for tag, doi, yr, title, pdf_u in dynamic_candidates:
    if tag in ("Petetin_MOS_ACP", "Bertrand_MOS_ACP") and ("CAMS" in title or "Model Output Statistics" in title or "bias" in title.lower() or "post-processing" in title.lower()):
        CANDIDATES.append((f"PetetinBertrand_{yr}_MOS_ACP.pdf", "inteligencia_artificial/08_evaluacion_y_calidad_aire", doi, pdf_u))
        break

dl_log = []
for fname, subdir, ident, url in CANDIDATES:
    dest_dir = BIB_DIR / subdir
    dest = dest_dir / fname
    rel_dest = f"{subdir}/{fname}"
    if dest.exists():
        data = dest.read_bytes()
        sha = hashlib.sha256(data).hexdigest()
        status = "preexistente_mismo_nombre"
    else:
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/pdf,*/*"})
            with urllib.request.urlopen(req, timeout=35) as resp:
                data = resp.read()
            if not data.startswith(b"%PDF-"):
                print(f"[SKIP-NO-PDF] {fname} desde {url} (primeros bytes: {data[:20]!r})")
                dl_log.append((fname, rel_dest, ident, url, 0, 0, "", "no_pdf_bloqueado_o_html"))
                continue
            sha = hashlib.sha256(data).hexdigest()
            if sha in existing_hashes:
                print(f"[DUPLICADO-EVITADO] {fname} coincide con {existing_hashes[sha]}")
                dl_log.append((fname, existing_hashes[sha], ident, url, len(data), 0, sha, "duplicado_evitado"))
                continue
            dest.write_bytes(data)
            existing_hashes[sha] = rel_dest
            status = "descargado_verificado"
        except Exception as e:
            print(f"[ERROR-DL] {fname} ({url}): {e}")
            dl_log.append((fname, rel_dest, ident, url, 0, 0, "", f"error:{type(e).__name__}"))
            continue

    # pdfinfo pages + pdftotext
    pages = 0
    try:
        info = subprocess.check_output(["pdfinfo", str(dest)], text=True, stderr=subprocess.DEVNULL)
        for ln in info.splitlines():
            if ln.startswith("Pages:"):
                pages = int(ln.split(":")[1].strip())
        txt_out = TXT_DIR / (dest.stem + ".txt")
        if not txt_out.exists():
            subprocess.run(["pdftotext", "-layout", str(dest), str(txt_out)], check=True)
    except Exception as e:
        print(f"pdfinfo/pdftotext warn {fname}: {e}")

    print(f"[{status}] {rel_dest} | {pages} pp | {len(data)} B | {sha[:16]}...")
    dl_log.append((fname, rel_dest, ident, url, len(data), pages, sha, status))

# Extraer texto también de los ejemplares preexistentes clave para EA5
PREEXISTING_FOR_EA5 = [
    BIB_DIR / "ciencias_atmosfericas/CAMSRegional2025.pdf",
    BIB_DIR / "ciencias_atmosfericas/circulacion_regional/Pachon2024.pdf",
    BIB_DIR / "ciencias_atmosfericas/Li2020.pdf",
    BIB_DIR / "medicion_atmosferica/Vu2022.pdf",
    BIB_DIR / "inteligencia_artificial/07_fisica_ia/Karniadakis2021.pdf",
    BIB_DIR / "inteligencia_artificial/07_fisica_ia/Reichstein2019.pdf",
    BIB_DIR / "inteligencia_artificial/07_fisica_ia/Willard2023.pdf",
    BIB_DIR / "inteligencia_artificial/08_evaluacion_y_calidad_aire/Aira2026_NO2_BuenosAires.pdf",
]
for p in PREEXISTING_FOR_EA5:
    if p.exists():
        txt_out = TXT_DIR / (p.stem + ".txt")
        if not txt_out.exists():
            subprocess.run(["pdftotext", "-layout", str(p), str(txt_out)], check=False)

with (WORK_DIR / "registro_descargas_ea5.tsv").open("w", encoding="utf-8") as f:
    f.write("archivo\truta_relativa\tidentificador\turl\tbytes\tpaginas_pdf\tsha256\testado\n")
    for r in dl_log:
        f.write("\t".join(map(str, r)) + "\n")
print("Finalizado 02_recuperar_y_extraer_ea5.py")
