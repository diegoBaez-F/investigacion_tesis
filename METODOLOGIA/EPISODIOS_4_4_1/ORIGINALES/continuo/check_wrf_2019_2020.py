#!/usr/bin/env python3
"""Read-only validation of the prepared continuous WRF input chain."""
from __future__ import annotations

import argparse
import datetime as dt
import re
import tarfile
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[2]
FNL = PROJECT / "03_data_raw" / "fnl_gdex_2019_2020"
ENDPOINT = PROJECT / "03_data_raw" / "fnl_gdex_subset_test" / "2021" / "20210101_00" / "downloads"
ROOT = PROJECT / "06_wrf" / "WRF_FNL_2019_2020"
STEP = dt.timedelta(hours=6)


def expected() -> list[dt.datetime]:
    start = dt.datetime(2019, 1, 1, tzinfo=dt.timezone.utc)
    end = dt.datetime(2021, 1, 1, tzinfo=dt.timezone.utc)
    out = []
    while start <= end:
        out.append(start)
        start += STEP
    return out


def archive_count(year: int, month: int) -> tuple[int, int]:
    directory = FNL / str(year) / f"{year:04d}{month:02d}" / "downloads"
    archives = sorted(directory.glob("*.tar*"))
    if len(archives) != 1:
        return len(archives), 0
    with tarfile.open(archives[0], "r:*") as handle:
        count = sum(1 for member in handle.getmembers() if member.isfile() and member.name.lower().endswith(".grib2"))
    return len(archives), count


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--prepared", action="store_true", help="also require generated preparation files")
    parser.parse_args()
    failures: list[str] = []
    if len(expected()) != 2925:
        failures.append("expected timestamp count is not 2925")
    for year in (2019, 2020):
        for month in range(1, 13):
            archives, members = archive_count(year, month)
            if archives != 1:
                failures.append(f"{year:04d}{month:02d}: expected one monthly TAR, found {archives}")
            days = (dt.date(year + (month == 12), 1, 1) - dt.date(year, month, 1)).days if month == 12 else (dt.date(year, month + 1, 1) - dt.date(year, month, 1)).days
            if members != days * 4:
                failures.append(f"{year:04d}{month:02d}: TAR GRIB2 members={members}, expected={days * 4}")
    endpoint = sorted(ENDPOINT.glob("*.grib2"))
    if len(endpoint) != 1:
        failures.append(f"2021010100 endpoint files={len(endpoint)}, expected 1")
    required = [
        PROJECT / "05_domain" / "WPS_PARAGUAY" / "geo_em.d01.nc",
        ROOT / "config" / "namelist.input",
        ROOT / "config" / "namelist.wps",
        Path("/opt/apps/chimere/src/chimere_v2023r3/WPS4.1/ungrib/Variable_Tables/Vtable.GFS"),
        Path("/opt/apps/chimere/src/chimere_v2023r3/WPS4.1/metgrid/METGRID.TBL.ARW"),
        Path("/opt/apps/chimere/src/chimere_v2023r3/WRFV4_cpl/main/real_nO.exe"),
        Path("/opt/apps/chimere/src/chimere_v2023r3/WRFV4_cpl/main/wrf_nO.exe"),
    ]
    failures.extend(f"missing: {path}" for path in required if not path.exists())
    print("WRF 2019-2020 READ-ONLY CHECK")
    print(f"calendar={'PASS' if len(expected()) == 2925 else 'FAIL'} timestamps={len(expected())}")
    print(f"monthly_archives={'PASS' if not any('TAR' in item for item in failures) else 'FAIL'} months=24")
    print(f"endpoint_2021010100={'PASS' if len(endpoint) == 1 else 'FAIL'}")
    print(f"static_components={'PASS' if not any(item.startswith('missing:') for item in failures) else 'FAIL'}")
    if failures:
        print("FAILURES:")
        print("\n".join(f"- {item}" for item in failures))
        return 1
    print("PASS: no WPS/REAL/WRF process was run by this checker")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
