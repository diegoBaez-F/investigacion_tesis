#!/usr/bin/env python3
import glob
import os
import re

TXT_DIR = "/home/dbaez/investigacion_tesis/ESTADO_DEL_ARTE/EA5/ANTIGRAVITY/CARBON/trabajo/textos"
OUT_DIR = "/home/dbaez/investigacion_tesis/ESTADO_DEL_ARTE/EA5/ANTIGRAVITY/CARBON/trabajo/extractos"
os.makedirs(OUT_DIR, exist_ok=True)

KW_METRIC = re.compile(
    r"(Table\s+\d+|Fig(?:ure|\.)\s+\d+|RMSE|MAE|MBE|NMB|R2|R\^2|r\s*=|correlation|bias|persisten|ablation|"
    r"CHIMERE|WRF|CMAQ|GEOS|CAMS|LOTOS|EnKF|4D-Var|3D-Var|AOD|HYSPLIT|FIRMS|smoke|wildfire|"
    r"overestimat|underestimat|degrad|instabil|conserv|emulat|speedup|faster)",
    re.IGNORECASE,
)

index_lines = []
for path in sorted(glob.glob(os.path.join(TXT_DIR, "*.txt"))):
    base = os.path.basename(path)
    with open(path, encoding="utf-8", errors="replace") as f:
        raw = f.read()
    pages = raw.split("\x0c")
    if pages and not pages[-1].strip():
        pages = pages[:-1]
    out_lines = [f"================ {base} ({len(pages)} PDF pages) ================"]
    # Page 1 & 2 header + abstract
    for pidx in range(min(2, len(pages))):
        p_lines = [ln.rstrip() for ln in pages[pidx].splitlines() if ln.strip()]
        out_lines.append(f"--- [PDF p. {pidx+1}] (first 45 non-empty lines) ---")
        out_lines.extend(p_lines[:45])
    # Scan all pages for headings, tables, conclusions, and metric sentences
    for pidx, ptxt in enumerate(pages):
        p_lines = ptxt.splitlines()
        hits = []
        for lno, ln in enumerate(p_lines):
            s = ln.strip()
            if not s:
                continue
            # Section headers or Table/Figure captions or key quantitative lines
            is_sec = bool(re.match(r"^(\d+(\.\d+){0,2}|Abstract|Introduction|Method|Data|Result|Discussion|Conclusion|Limitation)\b", s))
            is_tab = bool(re.match(r"^(Table|TABLE)\s+\d+", s))
            if is_sec or is_tab or KW_METRIC.search(s):
                hits.append(f"  L{lno+1}: {s[:160]}")
        if hits:
            out_lines.append(f"--- [PDF p. {pidx+1}] ({len(hits)} hits) ---")
            # Keep first line of page (often contains printed page number / running header!)
            non_empty = [x.strip() for x in p_lines if x.strip()]
            if non_empty:
                out_lines.append(f"  [HEADER]: {non_empty[0][:140]}")
                if len(non_empty) > 1:
                    out_lines.append(f"  [FOOTER]: {non_empty[-1][:140]}")
            out_lines.extend(hits[:35])
    out_file = os.path.join(OUT_DIR, base)
    with open(out_file, "w", encoding="utf-8") as f:
        f.write("\n".join(out_lines) + "\n")
    index_lines.append(f"{base}\t{len(pages)} pp\t{len(out_lines)} lines")

with open(os.path.join(OUT_DIR, "_INDEX.tsv"), "w", encoding="utf-8") as f:
    f.write("\n".join(index_lines) + "\n")
print("Extractos generados:", len(index_lines))
