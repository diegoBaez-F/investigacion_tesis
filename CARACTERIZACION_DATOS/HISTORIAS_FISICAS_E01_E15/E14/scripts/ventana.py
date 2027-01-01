"""Parámetros comunes y verificación horaria de E14 (UTC−3)."""
import argparse
from zoneinfo import ZoneInfo

import numpy as np
import pandas as pd

EP = 'E14'
TZ_NAME = 'America/Asuncion'
H1 = pd.Timedelta(hours=1)

parser = argparse.ArgumentParser()
parser.add_argument('--inicio-local', default='2020-10-10 21:00')
parser.add_argument('--fin-local', default='2020-10-17 20:00')
parser.add_argument('--zona', default=TZ_NAME)
args, _ = parser.parse_known_args()

TZ = ZoneInfo(args.zona)
INICIO_LOCAL = pd.Timestamp(args.inicio_local, tz=TZ)
FIN_LOCAL = pd.Timestamp(args.fin_local, tz=TZ)
INICIO_UTC = INICIO_LOCAL.tz_convert('UTC').tz_localize(None)
FIN_UTC = FIN_LOCAL.tz_convert('UTC').tz_localize(None)

T_UTC = pd.date_range(INICIO_UTC, FIN_UTC, freq='h', name='utc')
T_LOCAL = T_UTC.tz_localize('UTC').tz_convert(TZ)
T_LOCAL.name = 'local'
T_LOCAL_ISO = pd.Index([t.isoformat() for t in T_LOCAL], name='local')

_offs = sorted({int(t.utcoffset().total_seconds() // 3600) for t in T_LOCAL})
HUSO_EJE = f'UTC{_offs[0]:+d}'.replace('-', '−') if len(_offs) == 1 else 'UTC−4 / UTC−3'


def a_local(ts):
    if isinstance(ts, pd.Timestamp):
        if pd.isna(ts):
            return pd.NaT
        u = ts.tz_localize('UTC') if ts.tzinfo is None else ts.tz_convert('UTC')
        return u.tz_convert(TZ)
    if isinstance(ts, pd.DatetimeIndex):
        u = ts.tz_localize('UTC') if ts.tz is None else ts.tz_convert('UTC')
        return u.tz_convert(TZ)
    s = pd.to_datetime(ts)
    u = s.dt.tz_localize('UTC') if s.dt.tz is None else s.dt.tz_convert('UTC')
    return u.dt.tz_convert(TZ)


def fmt_local_iso(ts):
    loc = a_local(ts)
    if isinstance(loc, pd.Timestamp):
        return '' if pd.isna(loc) else loc.isoformat()
    return [t.isoformat() if pd.notna(t) else '' for t in loc]


def fmt_local_corta(ts, con_huso=False):
    if pd.isna(ts):
        return '—'
    loc = a_local(pd.Timestamp(ts))
    base = loc.strftime('%d/%m %H:%M')
    if not con_huso:
        return base
    off = int(loc.utcoffset().total_seconds() // 3600)
    huso = f'UTC{off:+d}'.replace('-', '−')
    return f'{base} ({huso})'


def verificar_horario():
    assert len(T_UTC) == 168, f'Esperadas 168 h, obtenidas {len(T_UTC)}'
    diffs = T_UTC.to_series().diff().dropna()
    assert (diffs == H1).all(), 'Existen huecos o saltos en la malla UTC'
    assert not T_UTC.duplicated().any(), 'Duplicados en UTC'
    assert not T_LOCAL.duplicated().any(), 'Duplicados en hora local con desfase'
    local_naive = T_LOCAL.tz_localize(None)
    assert not local_naive.duplicated().any(), 'Duplicados en hora local civil'
    real_off = np.array([int(t.utcoffset().total_seconds() // 3600) for t in T_LOCAL])
    assert (real_off == -3).all(), f'Desfase distinto de UTC-3: {set(real_off)}'
    assert T_LOCAL[0].isoformat() == '2020-10-10T21:00:00-03:00', T_LOCAL[0].isoformat()
    assert T_LOCAL[-1].isoformat() == '2020-10-17T20:00:00-03:00', T_LOCAL[-1].isoformat()
    return {
        'episodio': EP,
        'horas': len(T_UTC),
        'inicio_utc': str(T_UTC[0]),
        'fin_utc': str(T_UTC[-1]),
        'inicio_local': T_LOCAL[0].isoformat(),
        'fin_local': T_LOCAL[-1].isoformat(),
        'horas_utc_m3': int((real_off == -3).sum()),
    }


VERIFICACION_HORARIO = verificar_horario()

if __name__ == '__main__':
    for k, v in VERIFICACION_HORARIO.items():
        print(f'{k}: {v}')
