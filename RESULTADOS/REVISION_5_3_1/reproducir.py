#!/usr/bin/env python3
"""Reproduce la comparación de septiembre con archivos locales y tablas del expediente."""
from datetime import timedelta
from hashlib import sha256
from pathlib import Path
import runpy

import eccodes as ec
import matplotlib.pyplot as plt
from matplotlib import patheffects
from matplotlib.colors import ListedColormap, LogNorm
from matplotlib.lines import Line2D
from matplotlib.patches import Patch, Rectangle
import netCDF4 as nc
import numpy as np
import pandas as pd
import shapefile
from shapely import contains_xy
from shapely.geometry import box, shape

OUT = Path(__file__).resolve().parent
DOSSIER = OUT.parents[1] / "CARACTERIZACION_DATOS/GFAS/CARACTERIZACION_INCENDIOS_FIRMS_GFAS"
NATURAL_EARTH = (Path.home() / ".local/share/cartopy/shapefiles/natural_earth/cultural"
                 / "ne_50m_admin_0_countries.shp")
YEARS = (2019, 2020, 2024)
ASUNCION = (-57.60, -25.30)
SECONDS_PER_DAY = 86400
KG_TO_TONNES = .001
SQ_KM_TO_SQ_M = 1e6
FIG_WIDTH = 160 / 25.4


def verify_flux(values, land):
    assert np.isfinite(values[land]).all() and (values[land] >= 0).all()
    return np.where(land, values, np.nan)


def read_month_grib(path, year, latitude, longitude):
    fields = {}
    with path.open("rb") as handle:
        while (message := ec.codes_grib_new_from_file(handle)) is not None:
            try:
                if ec.codes_get(message, "shortName") != "pm2p5fire":
                    continue
                day = pd.Timestamp(str(ec.codes_get(message, "dataDate")))
                assert day.year == year and day.month == 9 and day not in fields
                assert ec.codes_get(message, "dataTime") == ec.codes_get(message, "validityTime") == 0
                assert pd.Timestamp(str(ec.codes_get(message, "validityDate"))) == day + timedelta(days=1)
                assert ec.codes_get(message, "stepType") == "avg" and ec.codes_get(message, "stepRange") == "0-24"
                assert ec.codes_get(message, "units") == "kg m**-2 s**-1"
                assert (ec.codes_get(message, "Nj"), ec.codes_get(message, "Ni")) == (265, 310)
                assert all(ec.codes_get(message, key) == 0 for key in (
                    "iScansNegatively", "jScansPositively", "jPointsAreConsecutive",
                    "alternativeRowScanning", "bitmapPresent", "numberOfMissing"))
                lat = ec.codes_get_array(message, "distinctLatitudes")
                lon = ec.codes_get_array(message, "distinctLongitudes")
                np.testing.assert_allclose(lat[1:264], latitude, atol=1e-3, rtol=0)
                np.testing.assert_allclose(lon[2:308], longitude, atol=1e-3, rtol=0)
                fields[day] = ec.codes_get_values(message).reshape(265, 310)[1:264, 2:308].astype("float32")
            finally:
                ec.codes_release(message)
    assert sorted(fields) == list(pd.date_range(f"{year}-09-01", f"{year}-09-30"))
    return [(day, path, fields[day]) for day in sorted(fields)]


def coordinate_slice(native, target):
    starts = np.flatnonzero(np.isclose(native, target[0], atol=1e-3, rtol=0))
    assert len(starts) == 1
    start = int(starts[0])
    match = slice(start, start + len(target))
    np.testing.assert_allclose(native[match], target, atol=1e-3, rtol=0)
    return match


def read_daily_netcdf(directory, latitude, longitude):
    fields = []
    for day in pd.date_range("2024-09-01", "2024-09-30"):
        path = directory / f"cams_gfas_{day:%Y%m%d}.nc"
        with nc.Dataset(path) as dataset:
            time = dataset["time"]
            expected = nc.date2num(day.to_pydatetime(), time.units, calendar=time.calendar)
            np.testing.assert_array_equal(time[:], [expected])
            lat = coordinate_slice(dataset["latitude"][:], latitude)
            lon_180 = (dataset["longitude"][:] + 180) % 360 - 180
            lon = coordinate_slice(lon_180, longitude)
            pm = dataset["pm2p5fire"]
            assert pm.dimensions == ("time", "latitude", "longitude")
            assert pm.units == "kg m**-2 s**-1"
            fields.append((day, path, np.ma.filled(pm[0, lat, lon], np.nan).astype("float32")))
    return fields


def geography(bounds, longitude, latitude, land):
    region = box(*bounds)
    lon_mesh, lat_mesh = np.meshgrid(longitude, latitude)
    countries = {}
    lines = []
    with shapefile.Reader(str(NATURAL_EARTH), encoding="utf-8") as reader:
        for feature in reader.iterShapeRecords(bbox=bounds):
            geometry = shape(feature.shape.__geo_interface__)
            # Recortar las líneas originales evita dibujar como fronteras los bordes de la ventana.
            clipped = geometry.boundary.intersection(region)
            for line in getattr(clipped, "geoms", [clipped]):
                if line.geom_type == "LineString" and not line.is_empty:
                    lines.append(np.asarray(line.coords))
            mask = contains_xy(geometry, lon_mesh, lat_mesh) & land
            if mask.any():
                countries[feature.record["ADMIN"]] = mask
    # Las pequeñas discrepancias entre litoral/cuerpos de agua y límites no se reasignan.
    assigned = np.sum(list(countries.values()), axis=0)
    assert assigned.max() <= 1
    countries["Sin asignación nacional"] = land & (assigned == 0)
    return lines, countries


def monthly_emissions(source, area, land, wrf, countries, viirs):
    lat, lon = source["LAT_CENTERS"], source["LON_CENTERS"]
    published = pd.read_csv(DOSSIER / "tablas/02_gfas_mensual_anual_2019_2020.tsv", sep="\t")
    published_24 = pd.read_csv(DOSSIER / "tablas/04_episodios_E01_E15_y_202409.tsv", sep="\t").set_index("episodio").loc["2024-09"]
    maps, rows, country_rows, daily_rows = {}, [], [], []
    for year in YEARS:
        if year == 2024:
            fields = read_daily_netcdf(source["GFAS_2024_NC_DIR"], lat, lon)
        else:
            path = source["GFAS_DIR"] / str(year) / f"gfas_v1.2_{year}09_south_america.grib"
            fields = read_month_grib(path, year, lat, lon)
        daily_density = []
        for day, path, field in fields:
            density = verify_flux(field, land).astype("float64") * SECONDS_PER_DAY * KG_TO_TONNES * SQ_KM_TO_SQ_M
            daily_density.append(density)
            mass = density * area / SQ_KM_TO_SQ_M / 1000
            digest = sha256(np.ascontiguousarray(field, dtype="<f4").tobytes()).hexdigest()
            daily_rows.append([day.date(), mass[land].sum(), mass[wrf].sum(), str(path), digest])
        cumulative = np.sum(daily_density, axis=0)
        maps[year] = cumulative
        mass = cumulative * area / SQ_KM_TO_SQ_M / 1000
        total, interior = mass[land].sum(), mass[wrf].sum()
        share = 100 * interior / total
        if year == 2024:
            assert round(total, 3) == published_24.pm2p5_cont_kt
            assert round(share, 2) == published_24.pct_pm2p5_wrf_chimere
        else:
            reference = published.loc[published.periodo.eq(f"{year}-09")].set_index("dominio")
            assert round(total, 3) == reference.loc["cont_comun", "pm2p5_kt"]
            assert round(interior, 3) == reference.loc["wrf_chimere", "pm2p5_kt"]
        vm = viirs.loc[viirs.periodo.eq(f"{year}-09")].set_index("dominio")
        rows.append([year, len(fields), total, interior, total-interior, share,
                     vm.loc["cont_comun","n_dias_validos"], vm.loc["cont_comun","n_det"],
                     vm.loc["cont_comun","sv_diaria_media_MW"]/1000,
                     vm.loc["wrf_chimere","sv_diaria_media_MW"]/1000])
        for country, mask in countries.items():
            emissions = mass[mask].sum()
            country_rows.append([year, country, emissions, 100 * emissions / total])
    summary = pd.DataFrame(rows, columns=["año", "dias_GFAS", "PM25_continental_kt", "PM25_interior_kt",
                           "PM25_exterior_kt", "PM25_interior_pct", "dias_VIIRS", "detecciones_VIIRS",
                           "FRP_media_diaria_continental_GW", "FRP_media_diaria_interior_GW"])
    national = pd.DataFrame(country_rows, columns=["año", "país", "PM25_kt_en_la_extensión", "porcentaje_continental"])
    daily = pd.DataFrame(daily_rows, columns=["fecha", "PM25_continental_kt", "PM25_interior_kt",
                                             "fuente", "sha256_flujo_recortado_float32_le"])
    assert np.allclose(national.groupby("año").PM25_kt_en_la_extensión.sum().values, summary.PM25_continental_kt)
    return maps, summary, national, daily


def plot_maps(maps, land, ring, boundaries, bounds, lon, lat):
    west, south, east, north = bounds
    fig = plt.figure(figsize=(FIG_WIDTH, 3.12))
    axes = [fig.add_axes([.079 + .305*i, .29, .29, .612]) for i in range(3)]
    cmap = plt.get_cmap("YlOrRd").with_extremes(under="#fff4c0", bad=(0, 0, 0, 0))
    maximum = max(float(np.nanmax(array)) for array in maps.values())
    # Cubre el máximo conjunto con un límite redondo. Los positivos menores que 0,01 tienen un color propio.
    vmax = 10 ** np.ceil(np.log10(maximum))
    norm = LogNorm(vmin=.01, vmax=vmax)
    ring_x = np.r_[ring[0], ring[0][0]]
    ring_y = np.r_[ring[1], ring[1][0]]
    domain_line = "#007a81"
    for index, (ax, (year, array)) in enumerate(zip(axes, maps.items())):
        ax.set_facecolor("#e5eef4")
        ax.pcolormesh(lon, lat, np.where(land, 1., np.nan), shading="nearest",
                      cmap=ListedColormap(["#f0f0f0"]), rasterized=True)
        colors = ax.pcolormesh(lon, lat, np.ma.masked_where(~(array > 0), array), shading="nearest",
                               cmap=cmap, norm=norm, rasterized=True)
        for line in boundaries:
            ax.plot(*line.T, color="#55575a", lw=.38, zorder=4)
        domain, = ax.plot(ring_x, ring_y, color=domain_line, ls="--", lw=1.05, zorder=5)
        domain.set_path_effects([patheffects.Stroke(linewidth=1.7, foreground="white"), patheffects.Normal()])
        ax.scatter(*ASUNCION, s=19, facecolor="white", edgecolor="#10191d", marker="*", lw=.65, zorder=6)
        ax.set(xlim=(west,east), ylim=(south,north), xticks=[-70,-60,-50], yticks=[-30,-25,-20,-15])
        ax.set_xticklabels(["70° O", "60° O", "50° O"], fontsize=7.0)
        ax.set_yticklabels(["30° S", "25° S", "20° S", "15° S"], fontsize=7.0)
        ax.tick_params(axis="both", length=2, pad=2, labelleft=index == 0)
        ax.set_aspect(1/np.cos(np.deg2rad((south+north)/2)))
        ax.set_title(f"Septiembre de {year}", fontsize=9, fontweight="bold", pad=5)
        for spine in ax.spines.values():
            spine.set_visible(True)
            spine.set_linewidth(.5)
    cax = fig.add_axes([.17, .203, .66, .028])
    ticks = 10. ** np.arange(-2, int(np.ceil(np.log10(vmax))) + 1)
    bar = fig.colorbar(colors, cax=cax, orientation="horizontal", ticks=ticks, extend="min")
    bar.ax.set_xticklabels([f"{n:g}".replace(".", ",") for n in ticks])
    bar.ax.tick_params(length=2, pad=2, labelsize=7.4)
    bar.set_label("Emisión acumulada de PM₂,₅ (t km⁻²)", size=8, labelpad=2)
    fig.legend(handles=[Line2D([],[],color="#55575a",lw=.7,label="Límites nacionales"),
                         Line2D([],[],color=domain_line,lw=1.1,ls="--",label="WRF–CHIMERE"),
                         Line2D([],[],color="#10191d",marker="*",markerfacecolor="white",ls="",label="Asunción"),
                         Patch(facecolor="#f0f0f0",edgecolor="#bcbcbc",label="Emisión nula")],
               loc="lower center", bbox_to_anchor=(.51,.026), ncol=4, frameon=False,
               fontsize=7.2, handlelength=1.6, columnspacing=.95)
    fig.savefig(OUT / "emisiones_gfas_septiembre.pdf", dpi=380)
    plt.close(fig)
    return maximum, vmax


def plot_viirs(table):
    monthly = table.loc[table.agregacion.eq("mensual") & table.dominio.eq("cont_comun")].copy()
    monthly["año"] = monthly.periodo.str[:4].astype(int)
    monthly["mes"] = monthly.periodo.str[-2:].astype(int)
    pattern = monthly.pivot(index="año", columns="mes", values="sv_diaria_media_MW") / 1000
    gaps = monthly.pivot(index="año", columns="mes", values="n_dias_indet")
    annual = table.loc[table.agregacion.eq("anual")].pivot(index="periodo", columns="dominio", values="sv_diaria_media_MW") / 1000
    annual = annual.loc[pattern.index.astype(str)]
    fig = plt.figure(figsize=(FIG_WIDTH, 3.40))
    heat = fig.add_axes([.08,.245,.53,.572])
    bar = fig.add_axes([.677,.245,.29,.572], sharey=heat)
    ramp = plt.get_cmap("YlGnBu")
    mesh = heat.imshow(pattern, aspect="auto", cmap=ramp, vmin=0, vmax=350, interpolation="nearest")
    assert pattern.max().max() < 350
    heat.set_xticks(range(12), ["Ene","Feb","Mar","Abr","May","Jun","Jul","Ago","Sep","Oct","Nov","Dic"], fontsize=7.1)
    heat.set_yticks(range(len(pattern)), pattern.index, fontsize=8.2)
    heat.tick_params(axis="both", length=0, pad=4)
    for row, col in np.argwhere(gaps.to_numpy() > 0):
        heat.scatter(col+.25, row-.24, marker="o", s=12, fc="white", ec="#252b30", lw=.65, zorder=3)
    heat.add_patch(Rectangle((7.5,-.495),1,6.99,fill=False,ec="#6c3e29",lw=1.0))
    heat.set_title("(a) Media mensual", loc="left", fontsize=9.4, fontweight="bold", pad=24)
    heat.legend(handles=[Line2D([],[],color="#252b30",marker="o",markerfacecolor="white",ls="",
                                label="Mes con días sin registros")],
                loc="lower left", bbox_to_anchor=(-.025,1.01), frameon=False, fontsize=7.8, borderaxespad=0)
    rows = np.arange(len(annual))
    bar.barh(rows, annual.cont_comun, color="#b7cfe1", height=.62, label="Área continental")
    bar.barh(rows, annual.wrf_chimere, color="#287287", height=.31, label="WRF–CHIMERE")
    bar.set(xlim=(0,76), xticks=[0,20,40,60])
    bar.tick_params(axis="y", labelleft=False, left=False)
    bar.set_xlabel("Potencia radiativa (GW)", fontsize=8.3, labelpad=4)
    bar.set_title("(b) Media anual", loc="left", fontsize=9.4, fontweight="bold", pad=24)
    bar.set_axisbelow(True)
    bar.grid(axis="x", color="#d5dadd", lw=.55)
    bar.legend(loc="lower left", bbox_to_anchor=(-.025,.986), frameon=False, fontsize=7.4,
               handlelength=1.4, borderaxespad=0, labelspacing=.25)
    cax = fig.add_axes([.08,.112,.53,.028])
    colorbar = fig.colorbar(mesh, cax=cax, orientation="horizontal", ticks=[0,50,100,150,200,250,300,350])
    colorbar.ax.tick_params(labelsize=7.5, length=2, pad=2)
    colorbar.set_label("Potencia radiativa (GW)", fontsize=8.3, labelpad=3)
    fig.savefig(OUT / "variabilidad_viirs_2019_2025.pdf")
    plt.close(fig)


def main():
    plt.rcParams.update({"font.family":"DejaVu Sans", "font.size":8, "pdf.fonttype":42,
                         "axes.spines.top":False, "axes.spines.right":False})
    source = runpy.run_path(str(DOSSIER / "scripts/01_calcular_tablas.py"))
    lat, lon = source["LAT_CENTERS"], source["LON_CENTERS"]
    bounds = tuple(source[k] for k in ("LON_WEST_EDGE","LAT_SOUTH_EDGE","LON_EAST_EDGE","LAT_NORTH_EDGE"))
    area, land, wrf, ring = source["build_grid_and_masks"]()
    assert land.sum() == 64841 and wrf.sum() == 30707
    borders, countries = geography(bounds, lon, lat, land)
    viirs = pd.read_csv(DOSSIER / "tablas/01_firms_mensual_anual_2019_2025.tsv", sep="\t")
    maps, summary, national, daily = monthly_emissions(source, area, land, wrf, countries, viirs)
    summary.to_csv(OUT / "comparacion_septiembre.tsv", sep="\t", index=False, float_format="%.5f")
    national.to_csv(OUT / "distribucion_nacional.tsv", sep="\t", index=False, float_format="%.5f")
    daily.to_csv(OUT / "integracion_diaria_gfas.tsv", sep="\t", index=False, float_format="%.8f")
    viirs.loc[viirs.dominio.isin(["cont_comun", "wrf_chimere"])].to_csv(
        OUT / "serie_viirs_2019_2025.tsv", sep="\t", index=False)
    np.savez_compressed(OUT / "campos_septiembre.npz", años=YEARS, latitud=lat, longitud=lon,
                        emision_t_km2=np.stack(list(maps.values())), continental=land, interior=wrf,
                        dominio_longitud=ring[0], dominio_latitud=ring[1])
    maximum, limit = plot_maps(maps, land, ring, borders, bounds, lon, lat)
    plot_viirs(viirs)
    print(summary.to_string(index=False))
    print(national.sort_values(["año","PM25_kt_en_la_extensión"], ascending=[True,False])
          .groupby("año").head(5).to_string(index=False))
    print(f"Rango de la figura: 0,01–{limit:g} t/km². Máximo observado: {maximum:.4f} t/km².")


if __name__ == "__main__":
    main()
