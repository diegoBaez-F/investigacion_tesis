#!/usr/bin/env bash
set -euo pipefail

PROJECT="/opt/apps/chimere/projects/paraguay_fire_2024"

PYTHON="/home/dbaez/env/miniconda3/envs/env_asu/bin/python"

EPISODIC_ROOT="$PROJECT/06_wrf/WRF_EPISODIC_2019_2020"
MANIFEST="$EPISODIC_ROOT/config/episodes.csv"

BASE_RUN="$PROJECT/06_wrf/WRF_FNL_FULL"

REAL="/opt/apps/chimere/src/chimere_v2023r3/WRFV4_cpl/main/real_nO.exe"
WRF="/opt/apps/chimere/src/chimere_v2023r3/WRFV4_cpl/main/wrf_nO.exe"

RESTART_POLL_SECONDS=60

declare -A RESTART_SIZE RESTART_STABLE

export LD_LIBRARY_PATH="/opt/models/WRF_ENV/libs/jasper/lib:${LD_LIBRARY_PATH:-}"


usage() {
    cat <<'EOF'
Uso:
  run_wrf_episode_2019_2020.sh --episode E01 --check
  run_wrf_episode_2019_2020.sh --episode E01 --real
  run_wrf_episode_2019_2020.sh --episode E01 --wrf

Este launcher NO ejecuta WPS.
EOF
}


EPISODE=""
ACTION=""

while [[ $# -gt 0 ]]; do
    case "$1" in
        --episode)
            EPISODE="${2:-}"
            shift 2
            ;;
        --check)
            ACTION="check"
            shift
            ;;
        --real)
            ACTION="real"
            shift
            ;;
        --wrf)
            ACTION="wrf"
            shift
            ;;
        *)
            usage >&2
            exit 2
            ;;
    esac
done

[[ -n "$EPISODE" ]] || {
    echo "ERROR: falta --episode" >&2
    usage >&2
    exit 2
}

[[ -n "$ACTION" ]] || {
    echo "ERROR: falta acción --check, --real o --wrf" >&2
    usage >&2
    exit 2
}


readarray -t EPINFO < <(
    "$PYTHON" - "$MANIFEST" "$EPISODE" <<'PY'
import csv
import sys
from datetime import datetime

manifest = sys.argv[1]
episode = sys.argv[2]

with open(manifest, newline="") as f:
    for row in csv.DictReader(f):
        if row["episode_id"] == episode:
            start = datetime.fromisoformat(row["start_utc"])
            end = datetime.fromisoformat(row["end_utc"])

            print(start.isoformat())
            print(end.isoformat())
            print(f"{episode}_{start:%Y%m%d}_{end:%Y%m%d}")
            raise SystemExit(0)

raise SystemExit(f"episode not found: {episode}")
PY
)

EPISODE_START="${EPINFO[0]}"
EPISODE_END="${EPINFO[1]}"
EPISODE_DIR="${EPINFO[2]}"

ROOT="$EPISODIC_ROOT/$EPISODE_DIR"
RUN="$ROOT/run"
LOGS="$ROOT/logs"


require_prepared() {
    "$PYTHON" \
        "$PROJECT/05_scripts/meteorology/prepare_wrf_episode_2019_2020.py" \
        --episode "$EPISODE" \
        --check
}


link_wrf_runtime_files() {
    mkdir -p "$RUN" "$LOGS" "$ROOT/recovery"

    for item in "$BASE_RUN"/*; do
        name="$(basename "$item")"

        case "$name" in
            namelist.input|wrfout_*|wrfrst_*|wrfinput_d01|wrfbdy_d01|rsl.*|met_em.*)
                continue
                ;;
        esac

        [[ -e "$RUN/$name" || -L "$RUN/$name" ]] || \
            ln -s "$item" "$RUN/$name"
    done
}


real_success_present() {
    if [[ -s "$RUN/real_success.log" ]] && \
       grep -Eiq 'SUCCESS.*COMPLETE.*REAL' "$RUN/real_success.log"; then
        return 0
    fi

    if compgen -G "$RUN/rsl.out.*" >/dev/null && \
       grep -Eiq \
         'SUCCESS[[:space:]]+COMPLETE[[:space:]]+REAL_EM[[:space:]]+INIT|SUCCESS.*COMPLETE.*REAL' \
         "$RUN"/rsl.out.*; then
        return 0
    fi

    return 1
}


real_gate() {
    local rc="$1"

    if [[ "$rc" -ne 0 ]] || \
       [[ ! -s "$RUN/wrfinput_d01" ]] || \
       [[ ! -s "$RUN/wrfbdy_d01" ]]; then

        echo "REAL_GATE_FAIL episode=$EPISODE"
        echo \
          "real_exit=$rc wrfinput=$([[ -s "$RUN/wrfinput_d01" ]] && echo present || echo missing) wrfbdy=$([[ -s "$RUN/wrfbdy_d01" ]] && echo present || echo missing)"
        return 1
    fi

    if ! real_success_present; then
        echo "REAL_GATE_FAIL episode=$EPISODE"
        echo "REAL success marker missing"
        return 1
    fi

    echo "REAL_GATE_PASS episode=$EPISODE"
}


restart_is_valid_observation() {
    local path="$1"
    local size previous

    [[ -f "$path" ]] || return 1

    size="$(stat -c '%s' "$path" 2>/dev/null || echo 0)"
    [[ "$size" -gt 0 ]] || return 1

    previous="${RESTART_SIZE[$path]:-}"

    if [[ "$previous" == "$size" ]]; then
        RESTART_STABLE[$path]=$(( ${RESTART_STABLE[$path]:-1} + 1 ))
    else
        RESTART_SIZE["$path"]="$size"
        RESTART_STABLE["$path"]=1
    fi

    [[ "${RESTART_STABLE[$path]}" -ge 2 ]] || return 1

    if command -v ncdump >/dev/null 2>&1; then
        ncdump -h "$path" >/dev/null 2>&1 || return 1
    fi

    return 0
}


cleanup_restarts() {
    local path name
    local -a valid=()

    while IFS= read -r path; do
        [[ -n "$path" ]] || continue

        if restart_is_valid_observation "$path"; then
            valid+=("$path")
        fi
    done < <(
        find "$RUN" \
            -maxdepth 1 \
            -type f \
            -name 'wrfrst_d01_*' \
            -print |
        sort
    )

    if ((${#valid[@]} <= 2)); then
        return 0
    fi

    local keep_from=$(( ${#valid[@]} - 2 ))

    for ((i=0; i<keep_from; i++)); do
        path="${valid[$i]}"
        name="$(basename "$path")"

        rm -f -- "$path"
        echo "[RESTART] deleted=$name"
    done

    echo "[RESTART] valid=${#valid[@]} retained=2"
}


wrf_gate() {
    local rc="$1"

    if [[ "$rc" -ne 0 ]]; then
        echo "WRF_GATE_FAIL episode=$EPISODE"
        echo "wrf_exit=$rc"
        return 1
    fi

    local success=0

    if compgen -G "$RUN/rsl.out.*" >/dev/null && \
       grep -Eiq \
         'SUCCESS[[:space:]]+COMPLETE([[:space:]]+WRF)?|SUCCESS.*COMPLETE' \
         "$RUN"/rsl.out.*; then
        success=1
    fi

    if [[ "$success" -ne 1 ]]; then
        echo "WRF_GATE_FAIL episode=$EPISODE"
        echo "WRF success marker missing"
        return 1
    fi

    local final_file
    final_file="$RUN/wrfout_d01_${EPISODE_END/T/_}"
    final_file="${final_file/:00:00/:00:00}"

    if [[ ! -s "$final_file" ]]; then
        if ! grep -Fq \
          "${EPISODE_END/T/_}" \
          "$RUN"/rsl.out.* 2>/dev/null; then

            echo "WRF_GATE_FAIL episode=$EPISODE"
            echo "final timestamp not evidenced: $EPISODE_END"
            return 1
        fi
    fi

    echo "WRF_GATE_PASS episode=$EPISODE"
    echo "WRF_EPISODE_COMPLETE episode=$EPISODE window=$EPISODE_START..$EPISODE_END"
}


run_real() {
    require_prepared
    link_wrf_runtime_files

    cd "$RUN"

    if real_gate 0 >/dev/null 2>&1; then
        echo "REAL_ALREADY_COMPLETE episode=$EPISODE"
        echo "REAL_GATE_PASS episode=$EPISODE"
        return 0
    fi

    rm -f rsl.out.* rsl.error.* real.log real_success.log.tmp

    echo "REAL_START episode=$EPISODE window=$EPISODE_START..$EPISODE_END"

    set +e
    /usr/bin/mpirun -np 20 "$REAL" > real.log 2>&1
    rc=$?
    set -e

    if compgen -G "rsl.out.*" >/dev/null; then
        if grep -h \
          'SUCCESS.*COMPLETE.*REAL' \
          rsl.out.* > real_success.log.tmp; then

            mv -f real_success.log.tmp real_success.log
        else
            rm -f real_success.log.tmp
        fi
    fi

    real_gate "$rc"
}


run_wrf() {
    require_prepared
    link_wrf_runtime_files

    cd "$RUN"

    real_gate 0 || {
        echo "ERROR: REAL no está completo para $EPISODE"
        exit 1
    }

    if compgen -G "rsl.out.*" >/dev/null; then
        if grep -h \
          'SUCCESS.*COMPLETE.*REAL' \
          rsl.out.* > real_success.log.tmp; then

            mv -f real_success.log.tmp real_success.log
        else
            rm -f real_success.log.tmp
        fi
    fi

    rm -f rsl.out.* rsl.error.* wrf.log

    echo "WRF_START episode=$EPISODE window=$EPISODE_START..$EPISODE_END"

    /usr/bin/mpirun -np 20 "$WRF" > wrf.log 2>&1 &
    wrf_pid=$!

    while kill -0 "$wrf_pid" 2>/dev/null; do
        cleanup_restarts
        sleep "$RESTART_POLL_SECONDS"
    done

    set +e
    wait "$wrf_pid"
    rc=$?
    set -e

    cleanup_restarts

    sleep "$RESTART_POLL_SECONDS"

    cleanup_restarts

    wrf_gate "$rc"
}


case "$ACTION" in
    check)
        echo "EPISODE=$EPISODE"
        echo "START=$EPISODE_START"
        echo "END=$EPISODE_END"
        echo "ROOT=$ROOT"

        require_prepared
        link_wrf_runtime_files

        echo "EPISODIC_LAUNCHER_CHECK_PASS episode=$EPISODE"
        ;;

    real)
        run_real
        ;;

    wrf)
        run_wrf
        ;;
esac
