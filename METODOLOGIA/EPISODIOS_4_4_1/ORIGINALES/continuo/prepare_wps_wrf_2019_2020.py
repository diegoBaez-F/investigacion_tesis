#!/usr/bin/env python3
"""Create an isolated, non-executing WPS/WRF preparation tree."""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import re
import shutil
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[2]
ROOT = PROJECT / "06_wrf" / "WRF_FNL_2019_2020"
CONFIG = ROOT / "config"
BLOCKS = ROOT / "blocks"
GEO = PROJECT / "05_domain" / "WPS_PARAGUAY" / "geo_em.d01.nc"
WPS = Path("/opt/apps/chimere/src/chimere_v2023r3/WPS4.1")
REAL = Path("/opt/apps/chimere/src/chimere_v2023r3/WRFV4_cpl/main/real_nO.exe")
WRF = Path("/opt/apps/chimere/src/chimere_v2023r3/WRFV4_cpl/main/wrf_nO.exe")
START = dt.datetime(2019, 1, 1, tzinfo=dt.timezone.utc)
END = dt.datetime(2021, 1, 1, tzinfo=dt.timezone.utc)
STEP = dt.timedelta(hours=6)


def fmt(value: dt.datetime) -> str:
    return value.strftime("%Y-%m-%d_%H:%M:%S")


def timestamps() -> list[dt.datetime]:
    out: list[dt.datetime] = []
    current = START
    while current <= END:
        out.append(current)
        current += STEP
    return out


def months() -> list[tuple[dt.datetime, dt.datetime]]:
    out = []
    current = START
    while current < END:
        next_month = (current.replace(day=28) + dt.timedelta(days=4)).replace(day=1)
        out.append((current, min(next_month, END)))
        current = next_month
    return out


def wps_namelist(start: dt.datetime, end: dt.datetime) -> str:
    return f"""&share
 wrf_core = 'ARW',
 max_dom = 1,
 start_date = '{fmt(start)}',
 end_date   = '{fmt(end)}',
 interval_seconds = 21600,
 io_form_geogrid = 2,
/

&geogrid
 parent_id         = 1,
 parent_grid_ratio = 1,
 i_parent_start    = 1,
 j_parent_start    = 1,
 e_we              = 220,
 e_sn              = 200,
 s_we              = 1,
 s_sn              = 1,
 geog_data_res     = 'modis_landuse_20class_30s_with_lakes',
 dx = 9000,
 dy = 9000,
 map_proj = 'lambert',
 ref_lat   = -23.5,
 ref_lon   = -58.5,
 truelat1  = -15.0,
 truelat2  = -30.0,
 stand_lon = -58.5,
 geog_data_path = '/opt/apps/chimere/data/BIGFILES2023/geog_data_v4.1'
/

&ungrib
 out_format = 'WPS',
 prefix = 'FILE',
/

&mod_levs
 press_pa =
   201300, 200100,
   100000, 97500, 95000, 92500, 90000,
   85000, 80000, 75000, 70000,
   65000, 60000, 55000, 50000,
   45000, 40000, 35000, 30000,
   25000, 20000, 15000, 10000,
   7000, 5000, 3000, 2000,
   1000, 700, 500, 300, 200, 100
/

&metgrid
 fg_name = 'FILE',
 io_form_metgrid = 2,
/
"""


def wrf_namelist() -> str:
    return f"""&time_control
 run_days = 0,
 run_hours = 0,
 run_minutes = 0,
 run_seconds = 0,
 start_year = 2019,
 start_month = 01,
 start_day = 01,
 start_hour = 00,
 end_year = 2021,
 end_month = 01,
 end_day = 01,
 end_hour = 00,
 interval_seconds = 21600,
 input_from_file = .true.,
 history_interval = 60,
 frames_per_outfile = 24,
 restart = .false.,
 restart_interval = 10080,
 io_form_history = 2,
 io_form_restart = 2,
 io_form_input = 2,
 io_form_boundary = 2,
/

&domains
 time_step = 50,
 time_step_fract_num = 0,
 time_step_fract_den = 1,
 use_adaptive_time_step = .true.,
 step_to_output_time = .true.,
 target_cfl = 1.2,
 target_hcfl = 0.84,
 max_step_increase_pct = 5,
 starting_time_step = 30,
 max_time_step = 50,
 min_time_step = 10,
 adaptation_domain = 1,
 max_dom = 1,
 e_we = 220,
 e_sn = 200,
 e_vert = 45,
 dzstretch_s = 1.1,
 p_top_requested = 5000,
 num_metgrid_levels = 32,
 num_metgrid_soil_levels = 4,
 dx = 9000,
 dy = 9000,
 grid_id = 1,
 parent_id = 0,
 i_parent_start = 1,
 j_parent_start = 1,
 parent_grid_ratio = 1,
 parent_time_step_ratio = 1,
 nproc_x = 5,
 nproc_y = 4,
 feedback = 1,
 smooth_option = 0,
/

&physics
 physics_suite = 'CONUS',
 mp_physics = -1,
 cu_physics = -1,
 ra_lw_physics = -1,
 ra_sw_physics = -1,
 bl_pbl_physics = -1,
 sf_sfclay_physics = -1,
 sf_surface_physics = -1,
 radt = 10,
 bldt = 0,
 cudt = 0,
 icloud = 1,
 num_land_cat = 21,
 sf_urban_physics = 0,
 fractional_seaice = 1,
/

&fdda
/
&dynamics
 hybrid_opt = 2,
 w_damping = 0,
 diff_opt = 2,
 km_opt = 4,
 diff_6th_opt = 0,
 diff_6th_factor = 0.12,
 base_temp = 290.,
 damp_opt = 3,
 zdamp = 5000.,
 dampcoef = 0.2,
 khdif = 0,
 kvdif = 0,
 non_hydrostatic = .true.,
 moist_adv_opt = 1,
 scalar_adv_opt = 1,
 gwd_opt = 1,
/
&bdy_control
 spec_bdy_width = 5,
 specified = .true.,
/
&grib2
/
&namelist_quilt
 nio_tasks_per_group = 0,
 nio_groups = 1,
/
"""


def prepare() -> None:
    for directory in (ROOT, CONFIG, BLOCKS, ROOT / "run", ROOT / "recovery", ROOT / "staging"):
        directory.mkdir(parents=True, exist_ok=True)
    (CONFIG / "namelist.wps").write_text(wps_namelist(START, END))
    (CONFIG / "namelist.input").write_text(wrf_namelist())
    with (ROOT / "blocks.csv").open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["block", "start_utc", "end_utc", "staging_end_inclusive"])
        for start, end in months():
            block = start.strftime("%Y%m")
            block_dir = BLOCKS / block
            for directory in (block_dir, block_dir / "staging", block_dir / "wps"):
                directory.mkdir(parents=True, exist_ok=True)
            (block_dir / "namelist.wps").write_text(wps_namelist(start, end))
            writer.writerow([block, start.isoformat(), end.isoformat(), end.isoformat()])
    manifest = {
        "start": START.isoformat(), "end": END.isoformat(),
        "timestamps": len(timestamps()), "interval_seconds": 21600,
        "bbox": {"north": -15.0, "south": -31.75, "west": -69.0, "east": -48.0},
        "domain": {"e_we": 220, "e_sn": 200, "mass_x": 219, "mass_y": 199,
                   "e_vert": 45, "mass_vertical_levels": 44, "dx": 9000, "dy": 9000},
        "wps": str(WPS), "real": str(REAL), "wrf": str(WRF), "geo_em": str(GEO),
        "normal_run_restart": False, "restart_interval_minutes": 10080,
        "restart_retention": 2,
    }
    (ROOT / "preparation_manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
    print(f"prepared={ROOT} blocks={len(months())} timestamps={len(timestamps())}")


def check() -> int:
    failures: list[str] = []
    if len(timestamps()) != 2925:
        failures.append("calendar does not contain 2925 timestamps")
    for label, path in (("WPS", WPS), ("real_nO", REAL), ("wrf_nO", WRF), ("geo_em", GEO),
                        ("Vtable", WPS / "ungrib" / "Variable_Tables" / "Vtable.GFS"),
                        ("METGRID.TBL", WPS / "metgrid" / "METGRID.TBL.ARW")):
        if not path.exists():
            failures.append(f"missing {label}: {path}")
    if not (ROOT / "config" / "namelist.input").exists():
        failures.append("isolated namelist.input not prepared")
    if failures:
        print("PREPARATION CHECK FAIL")
        print("\n".join(f"- {failure}" for failure in failures))
        return 1
    print("PREPARATION CHECK PASS")
    print("calendar=2019-01-01T00:00:00Z..2021-01-01T00:00:00Z timestamps=2925 step=6h")
    print("domain=mass_219x199 staggered_220x200 e_vert=45 mass_levels=44 dx=dy=9000")
    print(f"executables=real_nO:{REAL} wrf_nO:{WRF}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prepare", action="store_true")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if not args.prepare and not args.check:
        parser.error("choose --prepare and/or --check")
    if args.prepare:
        prepare()
    return check() if args.check else 0


if __name__ == "__main__":
    raise SystemExit(main())
