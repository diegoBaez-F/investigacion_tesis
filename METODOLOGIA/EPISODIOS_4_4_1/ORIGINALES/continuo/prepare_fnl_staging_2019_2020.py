#!/usr/bin/env python3
"""Materialize only the FNL cycles needed by one requested interval.

Monthly GDEX archives are never extracted wholesale.  The script indexes each
archive and extracts only matching GRIB2 members into the caller's staging
directory.  It also supports the standalone 2021-01-01 00 UTC closing cycle.
"""
from __future__ import annotations

import argparse
import datetime as dt
import re
import shutil
import tarfile
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[2]
FNL_ROOT = PROJECT / "03_data_raw" / "fnl_gdex_2019_2020"
ENDPOINT_ROOT = PROJECT / "03_data_raw" / "fnl_gdex_subset_test" / "2021" / "20210101_00" / "downloads"
STEP = dt.timedelta(hours=6)
NAME_RE = re.compile(r"gdas1\.fnl0p25\.(\d{10})(?:[-_.].*)?\.grib2$", re.I)


def parse_time(value: str) -> dt.datetime:
    return dt.datetime.strptime(value, "%Y-%m-%dT%H:%M:%S").replace(tzinfo=dt.timezone.utc)


def expected_times(start: dt.datetime, end: dt.datetime) -> list[dt.datetime]:
    if start > end or start.minute or start.second or start.hour % 6:
        raise ValueError("interval must be UTC 6-hour cycles with start <= end")
    out: list[dt.datetime] = []
    current = start
    while current <= end:
        out.append(current)
        current += STEP
    return out


def archive_for(timestamp: dt.datetime) -> list[Path]:
    if timestamp == dt.datetime(2021, 1, 1, tzinfo=dt.timezone.utc):
        return sorted(ENDPOINT_ROOT.glob("*.grib2"))
    month = timestamp.strftime("%Y%m")
    directory = FNL_ROOT / timestamp.strftime("%Y") / month / "downloads"
    return sorted(directory.glob("*.tar*")) + sorted(directory.glob("*.grib2"))


def member_index(archive: Path) -> dict[dt.datetime, tarfile.TarInfo]:
    index: dict[dt.datetime, tarfile.TarInfo] = {}
    with tarfile.open(archive, "r:*") as handle:
        for member in handle.getmembers():
            match = NAME_RE.search(Path(member.name).name)
            if member.isfile() and match:
                timestamp = dt.datetime.strptime(match.group(1), "%Y%m%d%H").replace(tzinfo=dt.timezone.utc)
                index[timestamp] = member
    return index


def locate(timestamp: dt.datetime) -> tuple[Path, tarfile.TarInfo | None]:
    candidates = archive_for(timestamp)
    for candidate in candidates:
        if candidate.suffix.lower() == ".grib2":
            match = NAME_RE.search(candidate.name)
            if match and dt.datetime.strptime(match.group(1), "%Y%m%d%H").replace(tzinfo=dt.timezone.utc) == timestamp:
                return candidate, None
        else:
            indexed = member_index(candidate)
            if timestamp in indexed:
                return candidate, indexed[timestamp]
    raise FileNotFoundError(f"FNL cycle not found: {timestamp:%Y-%m-%d %H:%M} UTC")


def materialize(start: dt.datetime, end: dt.datetime, output: Path, extract: bool) -> int:
    times = expected_times(start, end)
    output.mkdir(parents=True, exist_ok=True)
    missing: list[str] = []
    found = 0
    for timestamp in times:
        try:
            source, member = locate(timestamp)
        except FileNotFoundError:
            missing.append(timestamp.strftime("%Y%m%d%H"))
            continue
        found += 1
        target_name = f"gdas1.fnl0p25.{timestamp:%Y%m%d%H}.f00.grib2"
        target = output / target_name
        if extract and not target.exists():
            if member is None:
                shutil.copy2(source, target)
            else:
                with tarfile.open(source, "r:*") as handle, handle.extractfile(member) as stream:
                    if stream is None:
                        raise RuntimeError(f"Cannot read TAR member {member.name}")
                    with target.open("wb") as destination:
                        shutil.copyfileobj(stream, destination)
    if missing:
        raise RuntimeError("Missing FNL cycles: " + ", ".join(missing))
    print(f"cycles={found} expected={len(times)} output={output}")
    return found


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--start", required=True, help="UTC YYYY-MM-DDTHH:MM:SS")
    parser.add_argument("--end", required=True, help="UTC YYYY-MM-DDTHH:MM:SS")
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--extract", action="store_true", help="Extract/copy only requested cycles")
    args = parser.parse_args()
    materialize(parse_time(args.start), parse_time(args.end), args.output, args.extract)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
