#!/usr/bin/env python3
import os

TXT_DIR = "/home/dbaez/investigacion_tesis/ESTADO_DEL_ARTE/EA5/ANTIGRAVITY/CARBON/trabajo/textos"

def show_page(fname, pdf_page, start_line=1, end_line=120):
    p = os.path.join(TXT_DIR, fname)
    with open(p, encoding="utf-8", errors="replace") as f:
        pages = f.read().split("\x0c")
    print(f"*** {fname} | PDF p. {pdf_page} ***")
    if 1 <= pdf_page <= len(pages):
        lines = pages[pdf_page - 1].splitlines()
        for i, ln in enumerate(lines[start_line - 1 : end_line], start=start_line):
            if ln.strip():
                print(f"  L{i}: {ln}")

# 1. Bertrand 2023 Table 1 (p.6) & Table 2-3 (p.9) & upgrade discussion (p.12)
show_page("Bertrand2023_CAMS_ML_ACP.txt", 6, 1, 30)
show_page("Bertrand2023_CAMS_ML_ACP.txt", 9, 1, 45)
show_page("Bertrand2023_CAMS_ML_ACP.txt", 12, 20, 60)

# 2. Ivatt & Evans 2020 Table 4 (p.8)
show_page("IvattEvans2020_GEOSChem_XGB_ACP.txt", 8, 1, 25)

# 3. Lopez-Restrepo 2021 Table 4 (p.13)
show_page("LopezRestrepo2021_EnKF_Medellin.txt", 13, 1, 45)

# 4. Diaz-Robles 2026 Table 1 (p.2/3) & Table 4 (p.13)
show_page("DiazRobles2026_WRFChem_Santiago.txt", 13, 20, 55)

# 5. Qiu 2024 Fig 5 table (p.17) & Fig 6B table (p.18)
show_page("Qiu2024_Smoke_CTM_ML_EarthArXiv.txt", 17, 1, 30)
show_page("Qiu2024_Smoke_CTM_ML_EarthArXiv.txt", 18, 45, 95)

# 6. d'Hondt 2026 Fig 6a table (p.14) & meteorology ablation (p.15-17)
show_page("dHondt2026_NeuralDownscaling_CTM.txt", 14, 1, 75)
show_page("dHondt2026_NeuralDownscaling_CTM.txt", 15, 1, 60)

# 7. Hettige 2024 Table 1 (p.7), Table 2 (p.8), wind degradation (p.15)
show_page("Hettige2024_AirPhyNet_ICLR.txt", 7, 25, 55)
show_page("Hettige2024_AirPhyNet_ICLR.txt", 8, 10, 45)
show_page("Hettige2024_AirPhyNet_ICLR.txt", 15, 30, 60)

# 8. Moreira 2013 Table 4 (p.12) & dry season smoke radiative effect (p.10-12)
show_page("Longo2013_CCATT_BRAMS_GMD.txt", 10, 45, 65)
show_page("Longo2013_CCATT_BRAMS_GMD.txt", 12, 1, 35)
