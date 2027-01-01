"""Figuras de E14/E15 (168 h, UTC−3), adaptadas de los guiones de E13."""
import sys
sys.dont_write_bytecode = True
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.dates as md
import matplotlib.pyplot as plt
from matplotlib.colors import LogNorm
from matplotlib.lines import Line2D
from matplotlib.ticker import FixedLocator, FuncFormatter
import numpy as np
import pandas as pd
import shapefile

from ventana import EP, TZ, H1, HUSO_EJE, fmt_local_corta

R = Path(__file__).resolve().parents[1]
O = R / 'salidas'

plt.rcParams.update({
    'font.size': 9,
    'axes.spines.top': False,
    'axes.spines.right': False,
    'axes.edgecolor': '#888',
    'axes.grid': True,
    'axes.axisbelow': True,
    'grid.color': '#e6e6e3',
    'grid.linewidth': 0.6,
    'legend.frameon': False,
    'pdf.fonttype': 42,
})

BLUE, ORANGE, GRAY = '#236fbd', '#c34e20', '#555550'
COMA = FuncFormatter(lambda val, p: f'{val:g}'.replace('.', ',').replace('-', '−'))
WEST = FuncFormatter(lambda z, p: f'{abs(z):.0f}° O')
SOUTH = FuncFormatter(lambda z, p: f'{abs(z):.0f}° S')
PM = 'PM$_{2{,}5}$ (µg m$^{-3}$)'

x = pd.read_csv(O / 'cronologia_horaria.csv', parse_dates=['utc']).set_index('utc')
m = pd.read_csv(O / 'metar_leido.csv', parse_dates=['utc'])
m = m.loc[m.station.eq('SGAS')].copy()
a = pd.read_csv(O / 'aod_50km.csv', parse_dates=['utc']).query('valida').copy()


def utc_num(idx_or_series):
    return md.date2num(pd.to_datetime(idx_or_series))


def local_from_num(num_val):
    dt_utc = md.num2date(num_val).replace(tzinfo=None)
    return pd.Timestamp(dt_utc, tz='UTC').tz_convert(TZ)


def save(fig, name):
    for ax in fig.axes:
        assert not ax.texts and not ax.get_title() and not ax.get_title(loc='left'), name
    fig.canvas.draw()
    bounds = fig.get_tightbbox(fig.canvas.get_renderer())
    w, h = fig.get_size_inches()
    assert 0 <= bounds.x0 <= bounds.x1 <= w and 0 <= bounds.y0 <= bounds.y1 <= h, (name, bounds, w, h)
    for ext in ('pdf', 'png'):
        fig.savefig(O / f'fig_{EP}_{name}.{ext}', dpi=300)
    plt.close(fig)


def series(ratios, height, width=7.2):
    return plt.subplots(
        len(ratios), 1, figsize=(width, height), sharex=True,
        height_ratios=ratios, layout='constrained',
    )


def date_axis(fig, axes, start_utc=None, end_utc=None, zoom=False):
    for ax in axes:
        ax.yaxis.set_major_formatter(COMA)
    ax = axes[-1]
    t0 = start_utc if start_utc is not None else x.index[0]
    t1 = end_utc if end_utc is not None else (x.index[-1] + H1)
    ax.set_xlim(md.date2num(t0), md.date2num(t1))

    hrs = pd.date_range(t0, t1, freq='h')
    locs = hrs.tz_localize('UTC').tz_convert(TZ)
    if zoom:
        ticks_utc = [u for u, l in zip(hrs, locs) if l.hour in (0, 4, 8, 12, 16, 20)]
        ax.xaxis.set_major_locator(FixedLocator(md.date2num(ticks_utc)))
        ax.xaxis.set_major_formatter(FuncFormatter(lambda v, p: local_from_num(v).strftime('%d/%m\n%H:%M')))
        ax.set_xlabel(f'Hora local ({HUSO_EJE})')
    else:
        ticks_utc = [u for u, l in zip(hrs, locs) if l.hour == 0]
        ax.xaxis.set_major_locator(FixedLocator(md.date2num(ticks_utc)))
        ax.xaxis.set_major_formatter(FuncFormatter(lambda v, p: local_from_num(v).strftime('%d/%m')))
        ax.set_xlabel(f'Fecha local ({HUSO_EJE})')
    fig.align_ylabels(axes)


def pm(fig, ax, all_stations=True):
    tx = utc_num(x.index)
    if all_stations:
        for s in range(2, 11):
            ax.plot(
                tx, x[str(s)], color='#b7b7b0', lw=0.7,
                label='Estaciones 2 a 10' if s == 2 else None,
            )
    ax.plot(tx, x.cerrito, color=ORANGE, lw=1.15, label='Cerrito')
    ax.plot(tx, x.nucleo, color=BLUE, lw=1.7, label='Mediana de las estaciones 2 a 10')
    if all_stations:
        values = x[[str(s) for s in range(2, 11)] + ['nucleo', 'cerrito']]
        low = values.min().min()
        high = values.max().max()
        if low > 0:
            ax.set_yscale('log')
            lower, upper = low * 0.85, high * 1.15
            ticks = [0.1, 0.2, 0.5, 1, 2, 5, 10, 20, 50, 100, 200, 500]
            ax.set_yticks([tick for tick in ticks if lower <= tick <= upper])
            ax.set_ylim(lower, upper)
        else:
            ax.set_yscale('symlog', linthresh=1)
            ax.set_ylim(min(0, low), high * 1.15)
    else:
        ax.set_ylim(bottom=0)
    ax.set_ylabel(PM)
    handles, labels = ax.get_legend_handles_labels()
    fig.legend(handles, labels, loc='outside upper center', ncol=len(handles), fontsize=8)


def wind(ax, window, step, lw=1.1, scale=45):
    tw = utc_num(window.utc)
    ax.plot(tw, window.v, color=BLUE, lw=lw)
    loc_w = window.utc.dt.tz_localize('UTC').dt.tz_convert(TZ)
    exact = loc_w.dt.minute.eq(0)
    at_interval = loc_w.dt.hour.mod(step).eq(0)
    q = window.loc[window.v.gt(0) & window.dir.notna() & exact & at_interval]
    angle = np.radians(q.dir)
    vmax = float(window.v.max()) if window.v.notna().any() else 10.0
    wind_top = max(16.5, vmax * 1.32)
    ax.quiver(
        utc_num(q.utc), np.full(len(q), wind_top * 14 / 16),
        -np.sin(angle), -np.cos(angle),
        scale=scale, width=0.002, color=GRAY,
    )
    ax.set_ylim(0, wind_top)
    ax.set_ylabel('Viento (m s$^{-1}$)')


# 1. Serie observada completa (168 h)
f, ax = series([2.1, 1, 1, 1], 7.5, width=7.2)
pm(f, ax[0], all_stations=True)
wind(ax[1], m, step=4, lw=1.05, scale=45)
ax[2].plot(utc_num(m.utc), m.vis, color=GRAY, lw=1.0)
for target, key in [('FU', 'Humo (FU)'), ('HZ', 'Calima (HZ)')]:
    q = m[m.fu] if target == 'FU' else m[m.fenomenos.fillna('').str.contains(target)]
    if not q.empty:
        ax[2].scatter(
            utc_num(q.utc), q.vis, s=14, marker='x' if target == 'HZ' else 'o',
            color=ORANGE if target == 'HZ' else BLUE, label=key, zorder=3,
        )
if ax[2].get_legend_handles_labels()[0]:
    ax[2].legend(loc='lower right', fontsize=8)
ax[2].set_ylim(0, 11)
ax[2].set_ylabel('Visibilidad (km)')
for satellite, label, marker in [('MOD', 'Terra', 'o'), ('MYD', 'Aqua', 's')]:
    q = a[a.sat.eq(satellite)]
    if not q.empty:
        ax[3].scatter(utc_num(q.utc), q.aod, label=label, marker=marker, color=BLUE if satellite == 'MOD' else ORANGE, s=20)
if not a.empty:
    ax[3].set_ylim(bottom=min(0, float(a.aod.min()) - 0.02))
    ax[3].legend(loc='upper left', ncol=2, fontsize=8)
else:
    ax[3].set_ylim(0, 1)
ax[3].set_ylabel('AOD (550 nm)')
date_axis(f, ax)
save(f, 'series')

# 2. Detalle del máximo del núcleo (24 h)
f, ax = series([1.6, 1, 1, 1, 1, 1], 9.3, width=7.2)
pm(f, ax[0], all_stations=False)
peak_time = x.nucleo.idxmax()
start = max(x.index[0], peak_time - 10 * H1)
end = min(x.index[-1] + H1, peak_time + 14 * H1)
zoom = x.loc[start:end]
ax[0].set_ylim(0, float(zoom[['nucleo', 'cerrito']].max().max()) * 1.15)
mz = m[m.utc.between(start, end)]
wind(ax[1], mz, step=2, lw=1.1, scale=45)
ax[2].plot(utc_num(m.utc), m.temperatura, color=ORANGE, lw=1.1)
ax[2].set_ylabel('Temperatura (°C)')
if mz.temperatura.notna().any():
    ax[2].set_ylim(float(mz.temperatura.min()) - 1.5, float(mz.temperatura.max()) + 1.5)
ax[3].plot(utc_num(m.utc), m.qnh, color=GRAY, lw=1.1)
ax[3].set_ylabel('QNH (hPa)')
if mz.qnh.notna().any():
    ax[3].set_ylim(float(mz.qnh.min()) - 1.5, float(mz.qnh.max()) + 1.5)

hours = utc_num(x.index)
ax[4].bar(hours, x.celda, width=1 / 24, align='edge', color=BLUE)
ax[4].set_ylabel('Lluvia estimada\n(mm h$^{-1}$)')
ax[4].set_ylim(0, max(0.1, float(zoom.celda.max()) * 1.15))

tz_z = utc_num(zoom.index)
ax[5].plot(tz_z, zoom.capa_limite_centro_wrf_m, color=ORANGE, lw=1.1, label='WRF')
ax[5].plot(tz_z, zoom.capa_limite_era5_m, color=BLUE, lw=1.1, label='ERA5')
ax[5].set_ylim(0, 1.25 * float(zoom[['capa_limite_centro_wrf_m', 'capa_limite_era5_m']].max().max()))
ax[5].set_ylabel('Capa límite (m)')
ax[5].legend(loc='upper right', ncol=2, fontsize=8)
date_axis(f, ax, start, end, zoom=True)
save(f, 'detalle')
print('Detalle:', fmt_local_corta(start, True), 'a', fmt_local_corta(end, True))

# 3. Índice de humo y paso por fuegos (168 h)
f, ax = series([1.7, 1, 1], 5.6, width=7.2)
pm(f, ax[0], all_stations=False)
tx = utc_num(x.index)
ax[1].plot(tx, x.indice, color=BLUE, lw=1.35)
ax[1].set_ylabel('Índice de humo\n(0–1)')
ax[1].set_ylim(0, 1.06)
ax[2].plot(tx, x.paso_por_fuegos_h, color=GRAY, lw=1.2)
ax[2].set_ylabel('Paso por fuegos\n(h equivalentes)')
ax[2].set_ylim(bottom=0)
date_axis(f, ax)
save(f, 'indice_humo')

# 4. Imágenes satelitales VIIRS (fechas locales con picos o FU en SGAS)
peak_utc = []
for name in ('picos_nucleo.csv', 'picos_cerrito.csv'):
    peak_utc.extend(pd.read_csv(O / name, parse_dates=['utc']).utc)
fu_utc = list(m.loc[m.fu, 'utc'])
dates = sorted({
    pd.Timestamp(t, tz='UTC').tz_convert(TZ).date()
    for t in [*peak_utc, *fu_utc]
})
local_gibs = R / 'datos/gibs'
gibs = Path.home() / 'historia_fisica_E02_E15_20261231/datos/gibs'
available = []
for date in dates:
    name = f'VIIRS_{date:%Y%m%d}.png'
    for folder in (local_gibs, gibs):
        source = folder / name
        if source.is_file():
            available.append((date, source))
            break

if available:
    ncols = 4 if len(available) > 9 else min(3, len(available))
    nrows = (len(available) + ncols - 1) // ncols
    f, axes = plt.subplots(
        nrows, ncols, figsize=(2.35 * ncols, 2.35 * nrows + 0.35),
        squeeze=False, sharey=True, layout='constrained',
    )
    for idx_ax, (ax, (d, source)) in enumerate(zip(axes.flat, available)):
        ax.imshow(plt.imread(source), extent=(-64, -50, -31, -17), interpolation='antialiased')
        ax.plot(-57.63, -25.29, 'o', mfc='none', mec='#ff3b30', mew=1.2, ms=6)
        ax.grid(False)
        ax.set_xticks([-62, -58, -54])
        ax.set_yticks([-30, -26, -22, -18])
        ax.xaxis.set_major_formatter(WEST)
        ax.yaxis.set_major_formatter(SOUTH)
        ax.set_xlabel(f'Longitud (°) · {d:%d/%m/%Y}')
        if idx_ax % ncols == 0:
            ax.set_ylabel('Latitud (°)')
    for ax in list(axes.flat)[len(available):]:
        ax.set_axis_off()
    f.legend(
        handles=[Line2D([0], [0], marker='o', ls='none', mfc='none', mec='#ff3b30', label='Asunción')],
        loc='outside upper center', fontsize=8,
    )
    save(f, 'viirs')
print('VIIRS:', [str(d) for d, _ in available], 'sin imagen:', [str(d) for d in dates if d not in dict(available)])

# Fronteras políticas para mapas
boundary_file = Path.home() / '.local/share/cartopy/shapefiles/natural_earth/cultural/ne_10m_admin_0_countries.shp'
borders = []
for record in shapefile.Reader(str(boundary_file), encoding='utf-8').iterShapeRecords():
    if record.record['ADMIN'] in {'Paraguay', 'Argentina', 'Bolivia', 'Brazil', 'Uruguay', 'Chile', 'Peru'}:
        points = np.asarray(record.shape.points)
        ends = [*record.shape.parts, len(points)]
        borders += [points[i:j] for i, j in zip(ends, ends[1:])]


def map_axes(ax, limits=(-66, -46, -33, -14)):
    for line in borders:
        ax.plot(*line.T, color='#676761', lw=0.38, zorder=2)
    ax.plot(-57.63, -25.29, 'o', mfc='none', mec=ORANGE, mew=1, ms=5, zorder=3)
    ax.set(xlim=limits[:2], ylim=limits[2:], aspect='equal')
    ax.set_xticks([-65, -60, -55, -50])
    ax.set_yticks([-30, -25, -20, -15])
    ax.xaxis.set_major_formatter(WEST)
    ax.yaxis.set_major_formatter(SOUTH)
    ax.grid(False)


receptor = Line2D([0], [0], marker='o', ls='none', mfc='none', mec=ORANGE, label='Asunción')

# 5. Residencia del aire (HYSPLIT archivado)
cases = [x.nucleo.idxmax(), x.cerrito.idxmax(), x.nucleo.idxmin()]
with np.load(O / 'residencia_hysplit.npz') as saved:
    u_saved = pd.DatetimeIndex(saved['utc'])
    idx_cases = u_saved.get_indexer(cases)
    assert (idx_cases >= 0).all()
    values = saved['horas'][idx_cases]
    lat, lon = saved['lat'], saved['lon']

ncols = min(4, len(cases))
nrows = (len(cases) + ncols - 1) // ncols
f, axes = plt.subplots(
    nrows, ncols, figsize=(9.0, 3.2 * nrows),
    squeeze=False, sharex=True, sharey=True, layout='constrained',
)
for ax in list(axes.flat)[len(cases):]:
    ax.set_axis_off()
for ax, values_at in zip(axes.flat, values):
    field = ax.pcolormesh(
        lon, lat, np.ma.masked_less(values_at, 0.01),
        cmap='Blues', norm=LogNorm(0.01, 15), rasterized=True,
    )
    map_axes(ax)
for ax in list(axes.flat)[max(0, len(cases) - ncols):len(cases)]:
    ax.tick_params(labelbottom=True)
    ax.set_xlabel('Longitud (°)')
for ax in axes[:, 0]:
    ax.set_ylabel('Latitud (°)')
cb = f.colorbar(field, ax=axes, shrink=0.82, format=COMA, ticks=[0.01, 0.1, 1, 10])
cb.set_label('Residencia (h)')
f.legend(handles=[receptor], loc='outside upper center', fontsize=8)
save(f, 'procedencia')
print('Residencia:', [fmt_local_corta(t, True) for t in cases])

# 6. Detecciones de fuego FIRMS
fire = pd.read_csv(O / 'fuegos_region.csv', parse_dates=['utc'], usecols=['utc', 'sat', 'latitude', 'longitude'])
fire = fire.loc[fire.utc.between(x.index[0], x.index[-1] + H1, inclusive='left')]
lat_b, lon_b = np.arange(-33, -14 + 0.5, 0.5), np.arange(-66, -46 + 0.5, 0.5)
hists = {}
for family in ('VIIRS', 'MODIS'):
    q = fire.loc[fire.sat.str.startswith(family)]
    hists[family] = np.histogram2d(q.latitude, q.longitude, bins=(lat_b, lon_b))[0]
max_cell = max(h.max() for h in hists.values())
vmax = 10000 if max_cell > 1000 else 1000
ticks_cb = [1, 10, 100, 1000, 10000] if vmax == 10000 else [1, 10, 100, 1000]

f, axes = plt.subplots(1, 2, figsize=(7.4, 3.55), sharex=True, sharey=True, layout='constrained')
for ax, family, color in zip(axes, ('VIIRS', 'MODIS'), ('Blues', 'Purples')):
    data = hists[family]
    field = ax.pcolormesh(
        lon_b, lat_b, np.ma.masked_less(data, 1),
        cmap=color, norm=LogNorm(1, vmax), rasterized=True,
    )
    cb = f.colorbar(field, ax=ax, shrink=0.81, ticks=ticks_cb, format=COMA)
    cb.set_label(f'{family} (detecciones/celda)')
    map_axes(ax)
    ax.set_xlabel('Longitud (°)')
axes[0].set_ylabel('Latitud (°)')
f.legend(handles=[receptor], loc='outside upper center', fontsize=8)
save(f, 'focos')
print('Focos max celda:', {k: int(v.max()) for k, v in hists.items()}, 'vmax:', vmax)
