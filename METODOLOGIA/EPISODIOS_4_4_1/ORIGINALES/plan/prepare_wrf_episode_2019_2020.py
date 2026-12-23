#!/usr/bin/env python3

"""
Prepara una corrida episódica REAL/WRF reutilizando los met_em ya generados
para 2019-2020.

Este script NO ejecuta WPS, REAL ni WRF.

Funciones:
- lee episodes.csv;
- crea estructura aislada por episodio;
- verifica cobertura met_em cada 6 h;
- enlaza únicamente los met_em necesarios;
- genera namelist.input específico del episodio;
- verifica la preparación.
"""

from __future__ import annotations

import argparse
import csv
import sys
from datetime import datetime, timedelta
from pathlib import Path


PROJECT = Path("/opt/apps/chimere/projects/paraguay_fire_2024")

SOURCE_ROOT = PROJECT / "06_wrf/WRF_FNL_2019_2020"
SOURCE_MET = SOURCE_ROOT / "run"

EPISODIC_ROOT = PROJECT / "06_wrf/WRF_EPISODIC_2019_2020"
MANIFEST = EPISODIC_ROOT / "config/episodes.csv"

INTERVAL = timedelta(hours=6)


def read_episode(episode_id: str) -> dict[str, str]:
    if not MANIFEST.is_file():
        raise RuntimeError(f"manifest missing: {MANIFEST}")

    with MANIFEST.open(newline="") as handle:
        for row in csv.DictReader(handle):
            if row["episode_id"] == episode_id:
                return row

    raise RuntimeError(f"episode not found in manifest: {episode_id}")


def parse_episode(row: dict[str, str]) -> tuple[datetime, datetime]:
    start = datetime.fromisoformat(row["start_utc"])
    end = datetime.fromisoformat(row["end_utc"])

    if end <= start:
        raise RuntimeError(
            f"invalid interval: start={start.isoformat()} end={end.isoformat()}"
        )

    seconds = (end - start).total_seconds()
    if seconds % INTERVAL.total_seconds() != 0:
        raise RuntimeError("episode boundaries are not aligned to 6-hour intervals")

    return start, end


def episode_name(episode_id: str, start: datetime, end: datetime) -> str:
    return (
        f"{episode_id}_"
        f"{start:%Y%m%d}_"
        f"{end:%Y%m%d}"
    )


def episode_root(episode_id: str, start: datetime, end: datetime) -> Path:
    return EPISODIC_ROOT / episode_name(episode_id, start, end)


def timestamps(start: datetime, end: datetime):
    current = start
    while current <= end:
        yield current
        current += INTERVAL


def met_name(timestamp: datetime) -> str:
    return f"met_em.d01.{timestamp:%Y-%m-%d_%H:%M:%S}.nc"


def expected_met_files(start: datetime, end: datetime) -> list[tuple[datetime, Path]]:
    return [
        (timestamp, SOURCE_MET / met_name(timestamp))
        for timestamp in timestamps(start, end)
    ]


def validate_source_met(start: datetime, end: datetime) -> list[tuple[datetime, Path]]:
    expected = expected_met_files(start, end)

    missing: list[Path] = []
    broken: list[Path] = []

    for _, path in expected:
        if path.is_symlink():
            try:
                path.resolve(strict=True)
            except FileNotFoundError:
                broken.append(path)
        elif not path.is_file():
            missing.append(path)

    if missing or broken:
        lines = [
            "SOURCE_MET_GATE_FAIL",
            f"expected={len(expected)}",
            f"missing={len(missing)}",
            f"broken={len(broken)}",
        ]

        lines.extend(f"MISSING {path}" for path in missing)
        lines.extend(f"BROKEN {path}" for path in broken)

        raise RuntimeError("\n".join(lines))

    return expected


def wrf_namelist(start: datetime, end: datetime) -> str:
    return f"""&time_control
 run_days = 0,
 run_hours = 0,
 run_minutes = 0,
 run_seconds = 0,
 start_year = {start.year:04d},
 start_month = {start.month:02d},
 start_day = {start.day:02d},
 start_hour = {start.hour:02d},
 end_year = {end.year:04d},
 end_month = {end.month:02d},
 end_day = {end.day:02d},
 end_hour = {end.hour:02d},
 interval_seconds = 21600,
 input_from_file = .true.,
 history_interval = 60,
 frames_per_outfile = 24,
 restart = .false.,
 restart_interval = 1440,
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


def prepare_episode(episode_id: str) -> Path:
    row = read_episode(episode_id)
    start, end = parse_episode(row)

    expected = validate_source_met(start, end)

    root = episode_root(episode_id, start, end)
    config = root / "config"
    run = root / "run"
    recovery = root / "recovery"
    logs = root / "logs"

    for directory in (root, config, run, recovery, logs):
        directory.mkdir(parents=True, exist_ok=True)

    # El namelist canónico queda en config/.
    namelist = config / "namelist.input"
    namelist.write_text(wrf_namelist(start, end))

    # run/ usa el mismo namelist mediante enlace simbólico.
    run_namelist = run / "namelist.input"
    if run_namelist.is_symlink():
        current = run_namelist.resolve(strict=False)
        wanted = namelist.resolve()
        if current != wanted:
            raise RuntimeError(
                f"unexpected existing namelist symlink: {run_namelist} -> {current}"
            )
    elif run_namelist.exists():
        raise RuntimeError(
            f"refusing to overwrite existing regular file: {run_namelist}"
        )
    else:
        run_namelist.symlink_to(namelist)

    # Enlazar directamente al met_em real situado dentro de blocks/YYYYMM/wps/.
    # Así evitamos una cadena de symlinks run episódico -> run continuo -> block.
    for _, source_link in expected:
        source_real = source_link.resolve(strict=True)
        destination = run / source_link.name

        if destination.is_symlink():
            existing = destination.resolve(strict=False)
            if existing != source_real:
                raise RuntimeError(
                    f"unexpected existing met_em symlink:\n"
                    f"  {destination}\n"
                    f"  existing={existing}\n"
                    f"  wanted={source_real}"
                )
            continue

        if destination.exists():
            raise RuntimeError(
                f"refusing to overwrite existing file: {destination}"
            )

        destination.symlink_to(source_real)

    print(f"EPISODE_PREPARE_PASS episode={episode_id}")
    print(f"root={root}")
    print(f"start={start.isoformat()}")
    print(f"end={end.isoformat()}")
    print(f"met_em_expected={len(expected)}")
    print(f"namelist={namelist}")
    print("restart_interval_minutes=1440")
    print("WRF_NOT_EXECUTED")
    print("REAL_NOT_EXECUTED")

    return root


def check_episode(episode_id: str) -> int:
    row = read_episode(episode_id)
    start, end = parse_episode(row)

    expected = validate_source_met(start, end)

    root = episode_root(episode_id, start, end)
    config = root / "config"
    run = root / "run"

    failures: list[str] = []

    for directory in (
        root,
        config,
        run,
        root / "recovery",
        root / "logs",
    ):
        if not directory.is_dir():
            failures.append(f"missing directory: {directory}")

    namelist = config / "namelist.input"

    if not namelist.is_file():
        failures.append(f"missing namelist: {namelist}")
    else:
        text = namelist.read_text()

        required = [
            f"start_year = {start.year:04d},",
            f"start_month = {start.month:02d},",
            f"start_day = {start.day:02d},",
            f"start_hour = {start.hour:02d},",
            f"end_year = {end.year:04d},",
            f"end_month = {end.month:02d},",
            f"end_day = {end.day:02d},",
            f"end_hour = {end.hour:02d},",
            "interval_seconds = 21600,",
            "history_interval = 60,",
            "frames_per_outfile = 24,",
            "restart = .false.,",
            "restart_interval = 1440,",
            "use_adaptive_time_step = .true.,",
            "starting_time_step = 30,",
            "max_time_step = 50,",
            "min_time_step = 10,",
            "num_metgrid_levels = 32,",
            "nproc_x = 5,",
            "nproc_y = 4,",
        ]

        for marker in required:
            if marker not in text:
                failures.append(f"namelist missing marker: {marker}")

    run_namelist = run / "namelist.input"
    if not run_namelist.is_symlink():
        failures.append(f"run namelist is not symlink: {run_namelist}")
    else:
        try:
            if run_namelist.resolve(strict=True) != namelist.resolve(strict=True):
                failures.append(
                    f"run namelist points to wrong target: {run_namelist}"
                )
        except FileNotFoundError:
            failures.append(f"broken run namelist symlink: {run_namelist}")

    actual_met = sorted(run.glob("met_em.d01.*.nc"))

    if len(actual_met) != len(expected):
        failures.append(
            f"met_em count mismatch: actual={len(actual_met)} "
            f"expected={len(expected)}"
        )

    expected_names = {source.name for _, source in expected}
    actual_names = {path.name for path in actual_met}

    missing_names = sorted(expected_names - actual_names)
    extra_names = sorted(actual_names - expected_names)

    failures.extend(f"missing episode met_em: {name}" for name in missing_names)
    failures.extend(f"unexpected episode met_em: {name}" for name in extra_names)

    for path in actual_met:
        if not path.is_symlink():
            failures.append(f"met_em is not symlink: {path.name}")
            continue

        try:
            target = path.resolve(strict=True)
        except FileNotFoundError:
            failures.append(f"broken met_em symlink: {path.name}")
            continue

        if not target.is_file() or target.stat().st_size <= 0:
            failures.append(f"invalid met_em target: {path.name}")

    if failures:
        print(f"EPISODE_CHECK_FAIL episode={episode_id}")
        for failure in failures:
            print(f"- {failure}")
        return 1

    print(f"EPISODE_CHECK_PASS episode={episode_id}")
    print(f"root={root}")
    print(f"window={start.isoformat()}..{end.isoformat()}")
    print(f"met_em={len(expected)}")
    print(
        f"first={met_name(start)}"
    )
    print(
        f"last={met_name(end)}"
    )
    print("interval=6h")
    print("num_metgrid_levels=32")
    print("restart_interval_minutes=1440")
    print("adaptive_time_step=true")
    print("mpi_layout=5x4")
    print("SIMULATION_NOT_STARTED")

    return 0


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Prepare/check episodic WRF runs using existing met_em files."
    )
    parser.add_argument(
        "--episode",
        required=True,
        help="episode ID from episodes.csv, e.g. E01",
    )
    parser.add_argument(
        "--prepare",
        action="store_true",
        help="create episode structure, links and namelist",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="validate prepared episode",
    )

    args = parser.parse_args()

    if not args.prepare and not args.check:
        parser.error("specify --prepare and/or --check")

    try:
        if args.prepare:
            prepare_episode(args.episode)

        if args.check:
            return check_episode(args.episode)

    except RuntimeError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
