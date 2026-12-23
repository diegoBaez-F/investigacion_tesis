#!/usr/bin/env bash
set -euo pipefail

# Operational entry point.  This file is intentionally not invoked by the
# preparation task.  --run is the explicit future execution path.
PROJECT="/opt/apps/chimere/projects/paraguay_fire_2024"
PYTHON="/home/dbaez/env/miniconda3/envs/env_asu/bin/python"
PREP="$PROJECT/05_scripts/meteorology/prepare_wps_wrf_2019_2020.py"
CHECK="$PROJECT/05_scripts/meteorology/check_wrf_2019_2020.py"
STAGE="$PROJECT/05_scripts/meteorology/prepare_fnl_staging_2019_2020.py"
ROOT="$PROJECT/06_wrf/WRF_FNL_2019_2020"
WPS_ROOT="/opt/apps/chimere/src/chimere_v2023r3/WPS4.1"
BASE_RUN="$PROJECT/06_wrf/WRF_FNL_FULL"
STAGING_SCRIPT="$PYTHON $STAGE"
REAL="/opt/apps/chimere/src/chimere_v2023r3/WRFV4_cpl/main/real_nO.exe"
WRF="/opt/apps/chimere/src/chimere_v2023r3/WRFV4_cpl/main/wrf_nO.exe"
RESTART_POLL_SECONDS=60
declare -A RESTART_SIZE RESTART_STABLE
export LD_LIBRARY_PATH="/opt/models/WRF_ENV/libs/jasper/lib:${LD_LIBRARY_PATH:-}"

wps_gate() {
  "$PYTHON" - "$ROOT/run" <<'PY'
import datetime as dt
import re
import sys
from pathlib import Path

run_dir = Path(sys.argv[1])
pattern = re.compile(r"^met_em\.d01\.(\d{4}-\d{2}-\d{2}_\d{2}:\d{2}:\d{2})\.nc$")
records = []
failures = []
for path in sorted(run_dir.glob("met_em.d01.*.nc")):
    if not path.is_file() or path.stat().st_size <= 0:
        failures.append(f"non-regular-or-empty:{path.name}")
        continue
    match = pattern.match(path.name)
    if not match:
        failures.append(f"invalid-name:{path.name}")
        continue
    try:
        timestamp = dt.datetime.strptime(match.group(1), "%Y-%m-%d_%H:%M:%S")
    except ValueError:
        failures.append(f"invalid-timestamp:{path.name}")
        continue
    records.append((timestamp, path.name))

timestamps = [timestamp for timestamp, _ in records]
duplicates = sorted({value for value in timestamps if timestamps.count(value) > 1})
expected_start = dt.datetime(2019, 1, 1, 0)
expected_end = dt.datetime(2021, 1, 1, 0)
expected = []
current = expected_start
while current <= expected_end:
    expected.append(current)
    current += dt.timedelta(hours=6)
if len(records) != 2925:
    failures.append(f"count={len(records)} expected=2925")
if timestamps and timestamps[0] != expected_start:
    failures.append(f"first={timestamps[0]} expected={expected_start}")
if timestamps and timestamps[-1] != expected_end:
    failures.append(f"last={timestamps[-1]} expected={expected_end}")
if duplicates:
    failures.append(f"duplicates={len(duplicates)}")
if timestamps != expected:
    failures.append("sequence-gaps-or-order-mismatch")
if failures:
    print("WPS_GATE_FAIL")
    for failure in failures:
        print(f"  {failure}")
    raise SystemExit(1)
print("WPS_GATE_PASS")
print("met_em_count=2925")
print("missing=0")
print("gaps=0")
print("duplicates=0")
print("WPS_SEQUENCE_PASS")
PY
}

real_gate() {
  local rc="$1" log="$ROOT/run/real.log"
  local rsl_success=0

  if { compgen -G "$ROOT/run/rsl.out.*" >/dev/null && \
       grep -Eiq 'SUCCESS[[:space:]]+COMPLETE[[:space:]]+REAL_EM[[:space:]]+INIT|SUCCESS.*COMPLETE.*REAL' \
         "$ROOT/run"/rsl.out.*; } || \
     { [[ -s "$ROOT/run/real_success.log" ]] && \
       grep -Eiq 'SUCCESS.*COMPLETE.*REAL' "$ROOT/run/real_success.log"; }; then
    rsl_success=1
  fi

  if [[ "$rc" -ne 0 ]] || [[ ! -s "$ROOT/run/wrfinput_d01" ]] || [[ ! -s "$ROOT/run/wrfbdy_d01" ]]; then
    echo "REAL_GATE_FAIL"
    echo "real_exit=$rc wrfinput=$([[ -s "$ROOT/run/wrfinput_d01" ]] && echo present || echo missing) wrfbdy=$([[ -s "$ROOT/run/wrfbdy_d01" ]] && echo present || echo missing)"
    return 1
  fi

  if { [[ ! -s "$log" ]] || ! grep -Eiq 'SUCCESS.*COMPLETE.*REAL' "$log"; } && \
     [[ "$rsl_success" -ne 1 ]]; then
    echo "REAL_GATE_FAIL"
    echo "REAL success marker missing from real.log and rsl.out.*"
    return 1
  fi

  echo "REAL_GATE_PASS"
}

wrf_gate() {
  local rc="$1" log="$ROOT/run/wrf.log"
  local initial="$ROOT/run/wrfout_d01_2019-01-01_00:00:00"
  local final="$ROOT/run/wrfout_d01_2021-01-01_00:00:00"
  local rsl_success=0
  if compgen -G "$ROOT/run/rsl.out.*" >/dev/null && grep -Eiq 'SUCCESS[[:space:]]+COMPLETE([[:space:]]+WRF)?|SUCCESS.*COMPLETE' "$ROOT/run"/rsl.out.*; then
    rsl_success=1
  fi
  if [[ "$rc" -ne 0 ]] || { [[ ! -s "$log" ]] || ! grep -Eiq 'SUCCESS[[:space:]]+COMPLETE([[:space:]]+WRF)?|SUCCESS.*COMPLETE' "$log" && [[ "$rsl_success" -ne 1 ]]; }; then
    echo "WRF_GATE_FAIL"
    echo "wrf_exit=$rc success_marker=$([[ "$rsl_success" -eq 1 ]] && echo present || echo missing)"
    return 1
  fi
  if [[ ! -s "$initial" ]]; then
    echo "WRF_GATE_FAIL"
    echo "initial wrfout missing"
    return 1
  fi
  if [[ ! -s "$final" ]] && ! grep -Eiq '2021-01-01[_ ]00:00:00' "$log" "$ROOT/run"/rsl.out.* 2>/dev/null; then
    echo "WRF_GATE_FAIL"
    echo "final timestamp 2021-01-01_00:00:00 not evidenced"
    return 1
  fi
  echo "WRF_GATE_PASS"
  echo "WRF_2019_2020_CONTINUOUS_RUN_COMPLETE"
}

restart_is_valid_observation() {
  local path="$1" size previous
  [[ -f "$path" ]] || return 1
  size="$(stat -c '%s' "$path" 2>/dev/null || echo 0)"
  [[ "$size" -gt 0 ]] || return 1
  previous="${RESTART_SIZE[$path]:-}"
  if [[ "$previous" == "$size" ]]; then
    RESTART_STABLE[$path]=$(( ${RESTART_STABLE[$path]:-1} + 1 ))
  else
    RESTART_SIZE[$path]="$size"
    RESTART_STABLE[$path]=1
  fi
  [[ "${RESTART_STABLE[$path]}" -ge 2 ]] || return 1
  if command -v ncdump >/dev/null 2>&1; then
    ncdump -h "$path" >/dev/null 2>&1 || return 1
  fi
  return 0
}

cleanup_restarts() {
  local dry_run="${1:-0}" path name
  local -a valid=()
  while IFS= read -r path; do
    [[ -n "$path" ]] || continue
    if restart_is_valid_observation "$path"; then
      valid+=("$path")
    fi
  done < <(find "$ROOT/run" -maxdepth 1 -type f -name 'wrfrst_d01_*' -print | sort)
  if ((${#valid[@]} <= 2)); then
    return 0
  fi
  # Lexical order is chronological for WRF's YYYY-MM-DD_HH:MM:SS names.
  local keep_from=$((${#valid[@]} - 2))
  for ((i=0; i<keep_from; i++)); do
    path="${valid[$i]}"
    name="$(basename "$path")"
    if [[ "$dry_run" == 1 ]]; then
      echo "[RESTART] DRY_RUN delete=$name"
    else
      rm -f -- "$path"
      echo "[RESTART] deleted=$name"
    fi
  done
  echo "[RESTART] valid=${#valid[@]} retained=2"
}

retention_dry_run() {
  local -a fictitious=(
    wrfrst_d01_2019-01-01_00:00:00
    wrfrst_d01_2019-01-08_00:00:00
    wrfrst_d01_2019-01-15_00:00:00
    wrfrst_d01_2019-01-22_00:00:00
  )
  echo "[RESTART] DRY_RUN candidates=${#fictitious[@]}"
  echo "[RESTART] DRY_RUN retain=${fictitious[2]} ${fictitious[3]}"
  echo "[RESTART] DRY_RUN delete=${fictitious[0]} ${fictitious[1]}"
}

MAX_WPS_WORKERS=4

classify_wps_block() {
  "$PYTHON" - "$1" "$2" "$3" <<'PY'
import datetime as dt
import re
import sys
from pathlib import Path

block_dir = Path(sys.argv[1])
start = dt.datetime.strptime(sys.argv[2], "%Y-%m-%dT%H:%M:%S")
end = dt.datetime.strptime(sys.argv[3], "%Y-%m-%dT%H:%M:%S")
pattern = re.compile(r"^met_em\.d01\.(\d{4}-\d{2}-\d{2}_\d{2}:\d{2}:\d{2})\.nc$")
expected = []
current = start
while current <= end:
    expected.append(current)
    current += dt.timedelta(hours=6)
records = []
invalid = []
for path in sorted((block_dir / "wps").glob("met_em.d01.*.nc")):
    if not path.is_file() or path.stat().st_size <= 0:
        invalid.append(path.name)
        continue
    match = pattern.match(path.name)
    if not match:
        invalid.append(path.name)
        continue
    records.append(dt.datetime.strptime(match.group(1), "%Y-%m-%d_%H:%M:%S"))
duplicates = len(records) != len(set(records))
state = "BLOCK_COMPLETE" if (
    not invalid and not duplicates and len(records) == len(expected)
    and sorted(records) == expected
) else ("BLOCK_NOT_STARTED" if not records and not invalid else "BLOCK_PARTIAL")
print(f"{state} met_em={len(records)} expected={len(expected)}")
PY
}

netcdf_equivalent() {
  local left="$1" right="$2"
  "$PYTHON" - "$left" "$right" <<'PY'
import sys
import numpy as np
from netCDF4 import Dataset

left, right = sys.argv[1:]
try:
    with Dataset(left) as a, Dataset(right) as b:
        if set(a.dimensions) != set(b.dimensions):
            raise ValueError("dimensions")
        for name in a.dimensions:
            if len(a.dimensions[name]) != len(b.dimensions[name]):
                raise ValueError("dimension-size:" + name)
        if set(a.variables) != set(b.variables):
            raise ValueError("variables")
        for name in a.variables:
            va, vb = a.variables[name], b.variables[name]
            if va.dimensions != vb.dimensions or va.shape != vb.shape:
                raise ValueError("variable-structure:" + name)
            xa, xb = va[:], vb[:]
            if np.issubdtype(va.dtype, np.number) and np.issubdtype(vb.dtype, np.number):
                if not np.array_equal(np.asarray(xa), np.asarray(xb), equal_nan=True):
                    raise ValueError("numeric-values:" + name)
            elif np.asarray(xa).tobytes() != np.asarray(xb).tobytes():
                raise ValueError("values:" + name)
except Exception as exc:
    print(f"DIFFERENT {exc}")
    raise SystemExit(1)
print("EQUIVALENT")
PY
}

publish_wps_block() {
  local block="$1" block_dir="$ROOT/blocks/$1" source target temp timestamp
  local lock="$ROOT/.wps_publish.lock"
  while ! mkdir "$lock" 2>/dev/null; do sleep 0.2; done
  for source in "$block_dir/wps"/met_em.d01.*.nc; do
    [[ -f "$source" ]] || continue
    timestamp="${source##*met_em.d01.}"
    target="$ROOT/run/met_em.d01.$timestamp"
    if [[ -e "$target" || -L "$target" ]]; then
      if ! netcdf_equivalent "$source" "$target"; then
        echo "WPS_BLOCK_COLLISION_FAIL block=$block timestamp=$timestamp" >&2
        rmdir "$lock"
        return 1
      fi
      echo "[$block] COLLISION_EQUIVALENT timestamp=$timestamp"
      echo "[$block] KEEP_EXISTING"
      continue
    fi
    temp="$target.tmp.$$"
    ln -s "$source" "$temp"
    mv -T "$temp" "$target"
  done
  rmdir "$lock"
}

block_fully_published() {
  local block="$1" source target
  for source in "$ROOT/blocks/$block/wps"/met_em.d01.*.nc; do
    [[ -f "$source" ]] || return 1
    target="$ROOT/run/$(basename "$source")"
    [[ -e "$target" || -L "$target" ]] || return 1
    netcdf_equivalent "$source" "$target" || return 1
  done
  return 0
}

remove_block_publications() {
  local block="$1" target resolved prefix="$ROOT/blocks/$1/wps/"
  for target in "$ROOT/run"/met_em.d01.*.nc; do
    [[ -L "$target" ]] || continue
    resolved="$(readlink -f "$target" 2>/dev/null || true)"
    if [[ "$resolved" == "$prefix"* ]]; then
      rm -f -- "$target"
    fi
  done
}

clean_partial_wps_block() {
  local block_dir="$ROOT/blocks/$1"
  echo "[$1] CLEAN_PARTIAL"
  mkdir -p "$block_dir/staging" "$block_dir/wps"
  find "$block_dir/staging" -mindepth 1 -maxdepth 1 -exec rm -rf -- {} +
  find "$block_dir/wps" -mindepth 1 ! -name namelist.wps -exec rm -rf -- {} +
}

run_wps_block() {
  local block="$1" start="$2" end="$3" block_dir="$ROOT/blocks/$1" state
  echo "[$block] START"
  "$PYTHON" "$STAGE" --start "$start" --end "$end" --output "$block_dir/staging" --extract
  ln -sf "$block_dir/namelist.wps" "$block_dir/wps/namelist.wps"
  ln -sf "$PROJECT/05_domain/WPS_PARAGUAY/geo_em.d01.nc" "$block_dir/wps/geo_em.d01.nc"
  ln -sf "$WPS_ROOT/ungrib/Variable_Tables/Vtable.GFS" "$block_dir/wps/Vtable"
  mkdir -p "$block_dir/wps/metgrid"
  ln -sf "$WPS_ROOT/metgrid/METGRID.TBL.ARW" "$block_dir/wps/metgrid/METGRID.TBL"
  (
    cd "$block_dir/wps"
    "$WPS_ROOT/link_grib.csh" "$block_dir/staging"/*.grib2
    "$WPS_ROOT/ungrib/src/ungrib.exe"

    : > mod_levs.log
    for f in FILE:*; do
      "$WPS_ROOT/util/mod_levs.exe" "$f" "${f}.mod" >> mod_levs.log 2>&1
      mv -f -- "${f}.mod" "$f"
    done

    "$WPS_ROOT/metgrid/src/metgrid.exe"
  )
  state="$(classify_wps_block "$block_dir" "$start" "$end")"
  [[ "${state%% *}" == BLOCK_COMPLETE ]] || { echo "[$block] FAIL $state"; return 1; }
  publish_wps_block "$block"
  echo "[$block] PASS"
}

wps_scheduler() {
  local -a pending=() blocks=() starts=() ends=()
  local complete=0 partial=0 not_started=0 state block start end next=0 active=0 failed=0
  declare -A PIDS STATES
  while IFS=, read -r block start end _; do
    [[ "$block" == "block" ]] && continue
    start="${start%%+*}"; end="${end%%+*}"
    state="$(classify_wps_block "$ROOT/blocks/$block" "$start" "$end")"
    echo "[$block] ${state}"
    blocks+=("$block"); starts+=("$start"); ends+=("$end")
    STATES[$block]="${state%% *}"
    case "${state%% *}" in
      BLOCK_COMPLETE)
        complete=$((complete + 1))
        missing_publication=0
        while IFS= read -r path; do
          name="$(basename "$path")"
          if [[ ! -e "$ROOT/run/$name" ]]; then
            missing_publication=1
            break
          fi
        done < <(find "$ROOT/blocks/$block/wps" -maxdepth 1 -type f           -name 'met_em.d01.*.nc' -print)

        if (( missing_publication == 0 )); then
          echo "[$block] BLOCK_COMPLETE_SKIP met_em=${state#*met_em=}"
        else
          publish_wps_block "$block" || return 1
          echo "[$block] BLOCK_COMPLETE_SKIP met_em=${state#*met_em=}"
        fi
        ;;
      BLOCK_PARTIAL)
        partial=$((partial + 1)); pending+=("$block")
        ;;
      BLOCK_NOT_STARTED)
        not_started=$((not_started + 1)); pending+=("$block")
        ;;
    esac
  done < "$ROOT/blocks.csv"
  echo "[WPS_STATE] complete=$complete partial=$partial not_started=$not_started"
  mkdir -p "$ROOT/run"
  for block in "${pending[@]}"; do
    if [[ "${STATES[$block]}" == BLOCK_PARTIAL ]]; then
      remove_block_publications "$block"
      clean_partial_wps_block "$block"
    fi
  done

  while ((next < ${#pending[@]} || active > 0)); do
    while ((active < MAX_WPS_WORKERS && next < ${#pending[@]} && failed == 0)); do
      block="${pending[$next]}"; next=$((next + 1))
      for i in "${!blocks[@]}"; do
        [[ "${blocks[$i]}" == "$block" ]] && start="${starts[$i]}" end="${ends[$i]}" && break
      done
      run_wps_block "$block" "$start" "$end" >"$ROOT/blocks/$block/wps_block.log" 2>&1 &
      PIDS[$block]=$!
      active=$((active + 1))
    done
    echo "[WPS_WINDOW] active=$active pending=$((${#pending[@]} - next))"
    for block in "${!PIDS[@]}"; do
      pid="${PIDS[$block]}"
      if kill -0 "$pid" 2>/dev/null; then continue; fi
      set +e; wait "$pid"; rc=$?; set -e
      unset "PIDS[$block]"; active=$((active - 1))
      if [[ "$rc" -ne 0 ]]; then
        echo "[$block] FAIL"
        failed=1
      else
        echo "[$block] PASS"
        if ((failed == 0 && next < ${#pending[@]})); then
          block="${pending[$next]}"; next=$((next + 1))
          for i in "${!blocks[@]}"; do
            [[ "${blocks[$i]}" == "$block" ]] && start="${starts[$i]}" end="${ends[$i]}" && break
          done
          run_wps_block "$block" "$start" "$end" >"$ROOT/blocks/$block/wps_block.log" 2>&1 &
          PIDS[$block]=$!; active=$((active + 1))
          echo "[WPS_WINDOW] refill=$block"
        fi
      fi
    done
    if ((failed)); then
      for block in "${!PIDS[@]}"; do set +e; wait "${PIDS[$block]}"; set -e; done
      return 1
    fi
    if ((active > 0)); then sleep 1; fi
  done
}

wps_dry_run() {
  local -a pending=() blocks=() starts=() ends=() states=()
  local block start end state complete=0 partial=0 not_started=0
  echo "wps_workers=$MAX_WPS_WORKERS"
  echo "wps_scheduling=SLIDING_WINDOW"
  while IFS=, read -r block start end _; do
    [[ "$block" == "block" ]] && continue
    start="${start%%+*}"; end="${end%%+*}"
    state="$(classify_wps_block "$ROOT/blocks/$block" "$start" "$end")"
    case "${state%% *}" in
      BLOCK_COMPLETE) echo "[$block] BLOCK_COMPLETE_SKIP ${state#* }";;
      *) echo "[$block] ${state}";;
    esac
    blocks+=("$block"); starts+=("$start"); ends+=("$end"); states+=("${state%% *}")
    case "${state%% *}" in
      BLOCK_COMPLETE) complete=$((complete + 1));;
      BLOCK_PARTIAL) partial=$((partial + 1)); pending+=("$block");;
      BLOCK_NOT_STARTED) not_started=$((not_started + 1)); pending+=("$block");;
    esac
  done < "$ROOT/blocks.csv"
  echo "[WPS_STATE] complete=$complete partial=$partial not_started=$not_started"
  echo "initial_window:"
  printf '%s\n' "${pending[@]:0:4}"
  echo "fictitious_refill: if 201904 PASS -> next=201907"
}

wps_publication_dry_run() {
  local timestamp="2019-07-01_00:00:00"
  local candidate="$ROOT/blocks/201907/wps/met_em.d01.$timestamp.nc"
  local existing="$ROOT/run/met_em.d01.$timestamp.nc"
  if [[ ! -f "$candidate" || ! -e "$existing" ]]; then
    echo "WPS_BLOCK_COLLISION_FAIL missing boundary candidate or existing publication"
    return 1
  fi
  if netcdf_equivalent "$candidate" "$existing"; then
    echo "[201907] COLLISION_EQUIVALENT timestamp=$timestamp"
    echo "[201907] KEEP_EXISTING"
  else
    echo "WPS_BLOCK_COLLISION_FAIL timestamp=$timestamp"
    return 1
  fi
  wps_gate
}

case "${1:-}" in
  --prepare)
    exec "$PYTHON" "$PREP" --prepare --check
    ;;
  --check)
    exec "$PYTHON" "$CHECK" --prepared
    ;;
  --run)
    wps_scheduler || { echo "WPS_BLOCK_FAIL"; exit 1; }
    wps_gate
    ln -sf "$ROOT/config/namelist.input" "$ROOT/run/namelist.input"
    # Reuse the exact WRF physics tables/data files without modifying the
    # historical directory.  Existing run products are not linked over.
    for item in "$BASE_RUN"/*; do
      name="$(basename "$item")"
      case "$name" in
        namelist.input|wrfout_*|wrfrst_*|wrfinput_d01|wrfbdy_d01|rsl.*|met_em.*) continue ;;
      esac
      [[ -e "$ROOT/run/$name" ]] || ln -s "$item" "$ROOT/run/$name"
    done
    (
      cd "$ROOT/run"
      if real_gate 0 >/dev/null 2>&1; then
        echo "REAL_ALREADY_COMPLETE"
        echo "REAL_GATE_PASS"
      else
        rm -f rsl.out.* rsl.error.* real.log
        set +e
        /usr/bin/mpirun -np 20 "$REAL" > real.log 2>&1
        real_rc=$?
        set -e
        real_gate "$real_rc" || exit 1
      fi

      # Preserve REAL completion evidence before WRF reuses rsl.* names.
      if compgen -G "rsl.out.*" >/dev/null; then
        if grep -h 'SUCCESS.*COMPLETE.*REAL' rsl.out.* > real_success.log.tmp; then
          mv -f real_success.log.tmp real_success.log
        else
          rm -f real_success.log.tmp
        fi
      fi

      rm -f rsl.out.* rsl.error.*

      /usr/bin/mpirun -np 20 "$WRF" > wrf.log 2>&1 &
      wrf_pid=$!
      while kill -0 "$wrf_pid" 2>/dev/null; do
        cleanup_restarts 0
        sleep "$RESTART_POLL_SECONDS"
      done
      set +e
      wait "$wrf_pid"
      wrf_rc=$?
      set -e
      cleanup_restarts 0
      sleep "$RESTART_POLL_SECONDS"
      cleanup_restarts 0
      wrf_gate "$wrf_rc" || exit 1
    )
    ;;
  --dry-run-retention)
    retention_dry_run
    ;;
  --dry-run-wps)
    wps_dry_run
    ;;
  --dry-run-wps-publication)
    wps_publication_dry_run
    ;;
  *)
    echo "usage: $0 --prepare | --check | --run | --dry-run-retention | --dry-run-wps | --dry-run-wps-publication" >&2
    exit 2
    ;;
esac
