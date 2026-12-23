# WRF 2019–2020 continuous pipeline preparation

## Scope

This is an isolated preparation for one continuous atmospheric evolution from
`2019-01-01 00 UTC` through `2021-01-01 00 UTC`.  No WPS, REAL, WRF, MPI,
download, CHIMERE, or historical-file modification was performed.

## Sources and fixed configuration

- FNL regional GDEX: `03_data_raw/fnl_gdex_2019_2020/`, 24 monthly TAR archives,
  cycles every 6 h, plus the standalone `2021/20210101_00` endpoint.
- Frozen subset: `N=-15.00 S=-31.75 W=-69.00 E=-48.00`.
- Domain: `05_domain/WPS_PARAGUAY/geo_em.d01.nc`, mass `219×199`, staggered
  `220×200`, Lambert, `DX=DY=9000 m`, `TRUELAT1=-15`, `TRUELAT2=-30`,
  `STAND_LON=-58.5`.
- Effective WRF base: `06_wrf/WRF_FNL_FULL/namelist.input` and its validated
  offline executables `real_nO.exe`/`wrf_nO.exe`.  The isolated namelist keeps
  `e_vert=45` (44 mass levels), `num_metgrid_levels=34`, `time_step=50 s`,
  `history_interval=60 min`, `physics_suite='CONUS'`, and the same dynamics.

## Staging

`prepare_fnl_staging_2019_2020.py` indexes monthly TAR members and extracts only
the requested cycles.  A January block therefore requests January 1 00 through
February 1 00, with no permanent full-TAR extraction.  The final December block
uses the standalone January 1 00 endpoint.  It rejects gaps and enforces a
6-hour sequence before WPS is allowed to run.

## WPS

`prepare_wps_wrf_2019_2020.py` creates 24 monthly WPS block namelists under
`06_wrf/WRF_FNL_2019_2020/blocks/`.  Each block overlaps its right boundary by
the next 00 UTC cycle.  The block outputs are intended to form one continuous
`met_em` sequence; the WPS executables and tables are the historical WPS 4.1
installation, `Vtable.GFS`, and `METGRID.TBL.ARW`.  WPS is not run by the
preparation command.

## REAL and continuous WRF

The generated `config/namelist.input` uses the complete two-year start/end
dates and `restart=.false.` for the normal run.  A single REAL invocation is
planned after all block `met_em` files are staged, producing one `wrfinput_d01`
and one `wrfbdy_d01`; monthly blocks are WPS organization only, not cold starts
or separate REAL runs.  `wrf_nO.exe` then advances continuously to 2021-01-01.

## Recovery

Normal operation is one continuous run.  Recovery is separate: preserve valid
`wrfrst_d01_*` checkpoints.  The isolated base configuration writes a
checkpoint every `10080` minutes (7 days).  The execution wrapper validates a
new restart as a regular, non-empty, stable file over two polling observations
and, when it can be opened with `ncdump`, retains only the two newest valid
checkpoints.  Recovery is separate: set `restart=.true.` and point WRF at the
last valid checkpoint only when recovering.  Recovery must not regenerate a
new initial state or cold-start at a month/year boundary.

Planned recovery command sequence (not executed): copy the isolated
`config/namelist.input` into `recovery/`, set `restart=.true.` and its start
date to the timestamp of the newest validated `wrfrst_d01_*`, keep the original
continuous end date, then run `mpirun -np 20 /opt/apps/chimere/src/chimere_v2023r3/WRFV4_cpl/main/wrf_nO.exe`
from the isolated run directory.  The checkpoint itself is never deleted by
the recovery preparation.

## Isolated tree and planned commands

```text
06_wrf/WRF_FNL_2019_2020/
  config/namelist.wps
  config/namelist.input
  blocks/YYYYMM/{namelist.wps,staging,wps}/
  staging/  run/  recovery/
```

```bash
05_scripts/meteorology/run_wrf_2019_2020.sh --prepare
05_scripts/meteorology/run_wrf_2019_2020.sh --check
# future explicit execution: stage blocks, run ungrib/metgrid, real_nO.exe,
# then wrf_nO.exe; --run is the explicit future execution path.
```

## Preparation PASS criteria

The calendar contains exactly 2925 timestamps (6 h), all 24 monthly TARs and
the 2021-01-01 00 endpoint exist, the frozen bbox/domain and executables are
present, and the isolated namelists contain the 2019–2021 dates.  The scripts
created here do not invoke any model.
