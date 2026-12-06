#!/usr/bin/env python3
"""EA6: genera REGISTRO_FUENTES_EA6.tsv.

Toma los datos bibliográficos de los registros de EA1–EA5 (recogidos por
01_recolectar_registros_previos.py), recalcula páginas y SHA-256 sobre los
archivos de /home/dbaez/biblioteca_tesis/ y añade las altas y la documentación
de EA6. No modifica ningún registro de origen.
"""
import csv
import hashlib
import json
import os
import re
import subprocess

AQUI = os.path.dirname(os.path.abspath(__file__))
SALIDA = os.path.abspath(os.path.join(AQUI, "..", "REGISTRO_FUENTES_EA6.tsv"))
BIB = "/home/dbaez/biblioteca_tesis"
FECHA = "2026-12-06"
IA8 = "inteligencia_artificial/08_evaluacion_y_calidad_aire/"


def sha256(ruta):
    h = hashlib.sha256()
    with open(ruta, "rb") as fh:
        for bloque in iter(lambda: fh.read(1 << 20), b""):
            h.update(bloque)
    return h.hexdigest()


def paginas(ruta):
    try:
        out = subprocess.run(["pdfinfo", ruta], capture_output=True, text=True, timeout=60).stdout
        m = re.search(r"^Pages:\s+(\d+)", out, flags=re.M)
        return m.group(1) if m else ""
    except Exception:
        return ""


# (ID_EA6, ID_origen, ruta relativa o None, función en EA6, ejes, localizadores verificados en EA6, observaciones)
REUTILIZADAS = [
    # --- EA1 y EA2: observación, representatividad y evidencia regional
    ("EA6-R01", "EA1-02", "medicion_atmosferica/Recalde2026.pdf", "Procedencia del producto publicado (interpolación, corrección por humedad, media centrada) y cobertura 2019–2021", "1; 3; 4", "Contenido según EA1 §1 y EA2 §1; no relectura en EA6", ""),
    ("EA6-R02", "EA1-01", "medicion_atmosferica/CentroMarioMolinaChile2015_Asuncion.pdf", "Antecedente de superficie integrado 24 h; contraste de soportes temporales", "2", "Según EA1 §1 y EA2 §1", ""),
    ("EA6-R03", "EA1-P01", None, "Soportes mensuales distintos y períodos desiguales por sitio en Asunción", "1; 3", "Texto HTML según EA1 §1 y EA2 §1", "Sin PDF local"),
    ("EA6-R04", "EA1-04", "ciencias_atmosfericas/circulacion_regional/Crino2014_AsuncionClorinda.pdf", "Antecedente fuente–receptor sin PM2,5 superficial", "2; 6", "Según EA1 §1", ""),
    ("EA6-R05", "EA2-09", "medicion_atmosferica/Crilley2018.pdf", "Mismo contador que la red FIUNA; sensibilidad a humedad", "3; 4", "Según EA2 §2", ""),
    ("EA6-R06", "EA2-10", "medicion_atmosferica/Crilley2020.pdf", "Ajuste local frente a parámetro común de higroscopicidad", "3; 4", "Según EA2 §2", ""),
    ("EA6-R07", "EA2-11", "medicion_atmosferica/Barkjohn2021.pdf", "Validación de corrección por bloques temporales o estados (ejemplo de retención)", "1; 4", "Según EA2 §2", ""),
    ("EA6-R08", "EA2-12", "medicion_atmosferica/Toth2014.pdf", "Filtros de calidad reducen la cobertura de pares AOD–PM2,5", "3; 4", "Según EA2 §2", ""),
    ("EA6-R09", "EA2-13 / EA5-27", "medicion_atmosferica/Vu2022.pdf", "Fusión contemporánea; RMSE fuera de bolsa 10,44 frente a CV espacial 12,36 y temporal 14,88", "1; 3; 4", "Resumen, PDF 1 (cifras 0,92/10,44; 0,84/12,36; 0,85/14,88); restricción a horas diurnas despejadas según EA5 EA5-27", "Los tres valores proceden de diseños de evaluación distintos"),
    ("EA6-R10", "EA2-07", "medicion_atmosferica/Gramsch2020.pdf", "Transferencia de calibración entre sitios", "2", "Según EA2 §2", ""),
    ("EA6-R11", "EA2-08", "medicion_atmosferica/Gramsch2021.pdf", "Asociación alta no equivale a ausencia de sesgo", "2", "Según EA2 §2", ""),
    # --- EA3: modelación y desempeño
    ("EA6-R12", "EA3-01", "ciencias_atmosfericas/circulacion_regional/Recalde2021_Tesis_WRF_SMOKE_CMAQ.pdf", "Antecedente local de CTM sin evaluación pareada con la red", "2; 6", "Según EA3 §2", ""),
    ("EA6-R13", "EA3-18", None, "Separación entre reconstrucción y plazos de 1–5 días", "4", "Según EA3 §4 (versión completa en PMC)", "Sin PDF local"),
    ("EA6-R14", "EA3-22", None, "Sistema regional de pronóstico de humo verificado en AOD", "1; 2", "Según EA3 §4", "Sin PDF local"),
    ("EA6-R15", "EA3-24", "ciencias_atmosfericas/circulacion_regional/Pachon2024.pdf", "Intercomparación sin Asunción; sesgo compartido; días faltantes de CHIMERE", "1; 3; 6", "Según EA3 §2 y EA5 EA5-25", ""),
    ("EA6-R16", "EA3-07", "ciencias_atmosfericas/circulacion_regional/Lapere2021.pdf", "Sensibilidad a emisiones prescritas sin blanco observacional directo", "2", "Según EA3 §2", ""),
    # --- EA4: predicción estadística y aprendizaje automático
    ("EA6-R17", "EA4-01", IA8 + "Carles2023_CLEI.pdf", "Antecedente local; errores de procedimiento; sin referencia trivial", "1; 2; 5", "Según auditoría EA4 §3.1", ""),
    ("EA6-R18", "EA4-02", IA8 + "Carles2024_AMARU.pdf", "Antecedente local; definición del blanco no documentada", "2; 4", "Según auditoría EA4 §3.2", ""),
    ("EA6-R19", "EA4-04", IA8 + "Hoyos2021_ANN_Lima.pdf", "Métricas por estación y componente irregular", "1; 3", "EA4 §4.2; MAE 41,514 verificado en texto", ""),
    ("EA6-R20", "EA4-05", IA8 + "Montalvo2022_IoT_Lima.pdf", "Persistencia como referencia a 6 h", "2", "RMSE 13,62 y 15,74 verificados en texto", ""),
    ("EA6-R21", "EA4-06", IA8 + "Mamani2026_ML44_Arequipa.pdf", "Horizonte de 10 minutos; validación externa a otra ciudad", "1; 2", "Según EA4 §4.2", ""),
    ("EA6-R22", "EA4-07", IA8 + "Peralta2022_LSTM_Santiago.pdf", "Validación espacial con estación objetivo enmascarada; referencia débil", "1; 2", "R² 0,741; 0,657; 0,38; referencia 0,002 verificados en texto", ""),
    ("EA6-R23", "EA4-08", IA8 + "PenaAncavil2026_PM25_Santiago.pdf", "Partición anual explícita y horizontes de 1 a 28 días", "1; 2", "Según EA4 §4.3", ""),
    ("EA6-R24", "EA4-09", IA8 + "Aira2026_NO2_BuenosAires.pdf", "Protocolo causal regional; ERA5 en el origen; filas válidas no coincidentes", "1; 2; 3; 4; 5", "PDF 4 (ERA5), 5–6 (purga, DM), 10 (asimetría de información), 11 (persistencia), 16 (porcentajes descriptivos), 20–21 (alcance)", "Las cifras se refieren a NO2 horario en tres estaciones"),
    ("EA6-R25", "EA4-11", None, "Reserva de EA4 ya cubierta por EA5-10", "4", "—", "EA4 lo lista como pendiente; el artículo de 2021 está en la biblioteca"),
    ("EA6-R26", "EA4-12", IA8 + "Wang2020_PM25GNN.pdf", "Brecha entre reanálisis de entrenamiento y pronóstico de operación", "1; 4", "Según EA4 §5.2 y EA5 EA5-23", ""),
    ("EA6-R27", "EA4-13", IA8 + "Chabalala2026_STGNN_PM25.pdf", "Mejora marginal por índices de teledetección", "2; 5", "Según EA4 §5.2", ""),
    ("EA6-R28", "EA4-14", IA8 + "Bharadwaj2026_AQA_TSFM.pdf", "Benchmark multirred; dificultad en redes muy contaminadas", "1; 5", "Según EA4 §5.1 y corrección C-24", ""),
    ("EA6-R29", "EA4-15", IA8 + "Berlinghieri2026_PM25_decision.pdf", "Detección de umbrales frente a temporización intradiaria; persistencia causal", "1; 3; 4", "Precisión 0,908 y exhaustividad 0,315; 0,082 y 0,772 verificados en texto", ""),
    ("EA6-R30", "EA4-16", IA8 + "Milli2026_Leakage_TS.pdf", "Optimismo por definición del blanco; autocorrelación 0,96 en el retardo 1", "2; 3; 4", "Autocorrelación 0,96 verificada en texto", ""),
    ("EA6-R31", "EA4-19", IA8 + "Tashman2000.pdf", "Estructura de las pruebas fuera de muestra", "1", "Resumen y secciones 4.1–4.3 (PDF 1–4)", ""),
    ("EA6-R32", "EA4-17", IA8 + "Bergmeir2018.pdf", "Alcance de la validación cruzada en modelos autorregresivos", "1", "Resumen; supuestos A1–A3", ""),
    ("EA6-R33", "EA4-18", IA8 + "Diebold1995.pdf", "Contraste de igualdad de pérdida esperada", "3", "Sección 1.1, según cita en C7", ""),
    ("EA6-R34", "EA4-20", IA8 + "Gneiting2007.pdf", "Reglas propias", "2; 3", "Secciones 2, 3.1, 4.2 y 6.1, según citas en C2 y C7", ""),
    # --- EA5: integración
    ("EA6-R35", "EA5-01", IA8 + "PetetinBertrand_2022_MOS_ACP.pdf", "Compromiso entre puntuaciones continuas y categóricas", "2; 3", "nRMSE 38 % y 36 % a D+1 verificados en texto", ""),
    ("EA6-R36", "EA5-02", IA8 + "Bertrand2023_CAMS_ML_ACP.pdf", "MOS con ventana corta; reducción del 37 % en media diaria", "1; 2; 4", "«37 %» verificado en texto", ""),
    ("EA6-R37", "EA5-03", IA8 + "IvattEvans2020_GEOSChem_XGB_ACP.pdf", "Degradación fuera del dominio de calibración", "1; 5", "Según EA5 EA5-03", ""),
    ("EA6-R38", "EA5-04", IA8 + "Qiu2024_Smoke_CTM_ML_EarthArXiv.pdf", "Comparación CTM–ML con el mismo blanco", "2; 3; 5", "Según EA5 EA5-04", "Preprint; publicado luego en Environ. Sci. Technol."),
    ("EA6-R39", "EA5-06", IA8 + "dHondt2026_NeuralDownscaling_CTM.pdf", "Retención geográfica por cuadrantes", "1; 5", "Según EA5 EA5-06", "Preprint"),
    ("EA6-R40", "EA5-07", "ciencias_atmosfericas/Bocquet2015_DA_Chem_ACP.pdf", "Disipación de la condición inicial asimilada en 10–24 h", "4", "Según EA5 EA5-07", ""),
    ("EA6-R41", "EA5-08", "ciencias_atmosfericas/Inness2019_CAMS_Reanalysis_ACP.pdf", "Reanálisis frente a producto casi en tiempo real; saltos por versiones", "4", "Según EA5 EA5-08", ""),
    ("EA6-R42", "EA5-09", "ciencias_atmosfericas/Saide2013_AOD_DA_WRFChem_ACP.pdf", "Asimilación de AOD: mejora media y degradación por especie", "2; 5", "Según EA5 EA5-09", ""),
    ("EA6-R43", "EA5-10", IA8 + "LopezRestrepo2021_EnKF_Medellin.pdf", "Caída de la habilidad al pasar de análisis a pronóstico", "1; 3; 4", "92,0 %; 57,8 %; 7,9 %; 23,6 % verificados en texto", ""),
    ("EA6-R44", "EA5-12", IA8 + "DiazRobles2026_WRFChem_Santiago.pdf", "Evaluación operativa de alertas con umbrales por contaminante", "1; 2; 3", "64,5 verificado en texto; resto según EA5 EA5-12", ""),
    ("EA6-R45", "EA5-14", "inteligencia_artificial/07_fisica_ia/Hettige2024_AirPhyNet_ICLR.pdf", "Viento concatenado sin estructura degrada ocho de nueve modelos", "2; 5", "Según EA5 EA5-14", ""),
    ("EA6-R46", "EA5-19", "inteligencia_artificial/07_fisica_ia/Bodnar2024_Aurora_arXiv.pdf", "Evaluación frente al análisis y no frente a estaciones", "3; 4", "Según EA5 EA5-19", ""),
    ("EA6-R47", "EA5-20", IA8 + "Li2026_Aurora_PM25_ERL.pdf", "Evaluación independiente frente a estaciones; subestimación de episodios", "3; 4; 5", "Según EA5 EA5-20", ""),
    ("EA6-R48", "EA5-21", IA8 + "Glahn1972.pdf", "MOS frente a Perfect Prog; obsolescencia de la calibración", "4", "Según EA5 EA5-21", ""),
    ("EA6-R49", "EA5-24", "ciencias_atmosfericas/CAMSRegional2025.pdf", "Emisiones de fuego de D−2 mantenidas constantes; análisis frente a pronóstico", "1; 4", "PDF 7: retardo de 8 h de GFAS y día completo D−2; PDF 12 y 15: emisiones de D−2", ""),
    ("EA6-R50", "EA5-26", "ciencias_atmosfericas/Li2020.pdf", "Ensamble de 112 configuraciones; subestimación en la segunda semana", "1; 3", "Según EA3 §4 y EA5 EA5-26", ""),
]

# Fuentes preexistentes en la biblioteca, usadas por el marco teórico y sin registro EA1–EA5
MARCO = [
    ("EA6-M01", "ClarkWest2005.pdf", "Clark y West (2005)", "Approximately normal tests for equal predictive accuracy in nested models",
     "Federal Reserve Bank of Kansas City, Working Paper RWP 05-05", "Versión del 15 de noviembre de 2005",
     "Corrección por ruido de estimación en modelos anidados", "3", "Resumen", ""),
    ("EA6-M02", "Gneiting2011.pdf", "Gneiting (2011)", "Making and evaluating point forecasts",
     "JASA 106(494), 746–762; ejemplar local arXiv:0912.0902v2", "arXiv:0912.0902v2 (7 de marzo de 2010)",
     "La puntuación debe corresponder al funcional elicitado", "2; 3", "Resumen, PDF 1",
     "El archivo lleva el nombre del año de publicación, pero contiene la versión arXiv; no es el artículo sobre CRPS ponderado por umbrales"),
    ("EA6-M03", "Jolliffe2003.pdf", "Jolliffe y Stephenson (eds.) (2003)", "Forecast Verification: A Practitioner's Guide in Atmospheric Science",
     "John Wiley & Sons", "Libro", "Muestreo y remuestreo bajo correlación serial en verificación", "3",
     "PDF 78, 109 y 209", ""),
    ("EA6-M04", "Lerch2017.pdf", "Lerch, Thorarinsdottir, Ravazzolo y Gneiting (2017)", "Forecaster's dilemma: extreme events and forecast evaluation",
     "Statistical Science 32(1), 106–127", "Artículo publicado; DOI 10.1214/16-STS588",
     "Evaluación condicionada a resultados extremos", "1; 3", "Resumen, PDF 1", ""),
    ("EA6-M05", "Shmueli2010.pdf", "Shmueli (2010)", "To explain or to predict?",
     "Statistical Science 25(3), 289–310", "Artículo publicado; DOI 10.1214/10-STS330",
     "Distinción entre explicación y predicción", "5", "Resumen", ""),
    ("EA6-M06", "Wilks2006.pdf", "Wilks (2006)", "Statistical Methods in the Atmospheric Sciences, 2.ª ed.",
     "Academic Press", "Libro", "Tamaño efectivo de muestra y verificación", "3",
     "pp. 144 y 363–364, según citas en C3", ""),
]

NUEVAS = [
    ("EA6-01", IA8 + "Cerqueira2020_PerformanceEstimation_TimeSeries_arXiv.pdf", "Cerqueira, Torgo y Mozetič (2020)",
     "Evaluating time series forecasting models: an empirical study on performance estimation methods",
     "Machine Learning 109, 1997–2028 (versión publicada); ejemplar local arXiv:1905.11744v1",
     "10.1007/s10994-020-05910-7; arXiv:1905.11744v1 (28 de mayo de 2019)",
     "Comparación empírica de once métodos de estimación del desempeño", "1",
     "Resumen y secciones de resultados y conclusiones, PDF 23–24",
     "Carencia: EA1–EA5 no contenían un estudio empírico que comparara protocolos bajo dependencia y no estacionaridad. El ejemplar local es la versión arXiv v1; la versión publicada incorporó revisiones. Alcance declarado: series univariadas, un paso adelante con realimentación inmediata"),
    ("EA6-02", IA8 + "Roberts2017_BlockCrossValidation_Ecography.pdf", "Roberts et al. (2017)",
     "Cross-validation strategies for data with temporal, spatial, hierarchical, or phylogenetic structure",
     "Ecography 40(8), 913–929", "Artículo publicado; DOI 10.1111/ecog.02881",
     "Bloqueo por dependencia y su interacción con la extrapolación", "1",
     "Resumen, PDF 1; distancia mínima de bloqueo, PDF 8; imposibilidad de independencia, PDF 14",
     "Carencia: faltaba una fuente primaria sobre bloqueo espacial y temporal y sobre sus efectos no deseados. Ámbito: ecología; su transferencia a calidad del aire es interpretativa"),
    ("EA6-03", IA8 + "PolitisWhite2004_BlockLength_EconometricReviews.pdf", "Politis y White (2004)",
     "Automatic block-length selection for the dependent bootstrap",
     "Econometric Reviews 23(1), 53–70", "Artículo publicado; DOI 10.1081/ETC-120028836",
     "Selección de la longitud de bloqueo en el remuestreo de series dependientes", "3",
     "PDF 5 (el tamaño óptimo no se conoce en la práctica); PDF 10 (algoritmo y examen del correlograma)",
     "Carencia: los experimentos propios y Aira (2026) usan bloques de 168 h y 7 d sin fuente que justifique la elección"),
    ("EA6-04", IA8 + "ElYanivWiener2010_SelectiveClassification_JMLR.pdf", "El-Yaniv y Wiener (2010)",
     "On the foundations of noise-free selective classification",
     "Journal of Machine Learning Research 11, 1605–1641", "Artículo publicado",
     "Compromiso entre riesgo y cobertura al abstenerse", "3",
     "Resumen y definiciones, PDF 1 y 3",
     "Carencia: faltaba una fuente primaria sobre evaluación con abstención o cobertura parcial. Los resultados son para clasificación sin ruido; su uso en EA6 es conceptual"),
]

DOCUMENTACION = [
    ("EA6-D01", "NASA Earthdata (s. f.)", "Fire Information for Resource Management System (FIRMS)",
     "Página oficial de la herramienta", "https://www.earthdata.nasa.gov/data/tools/firms", FECHA,
     "Latencia declarada del producto global de focos; fin de observaciones de Terra", "4",
     "«Global data are available within 3 hours of satellite observation; some U.S. and Canada active fire detections are available in real-time»; alerta «New Terra Observations Ended on December 1, 2026»",
     "La página consultada corresponde a la versión actual del sitio; no documenta la latencia histórica de 2019–2020"),
    ("EA6-D02", "ECMWF (2026)", "ERA5: data documentation",
     "Copernicus Knowledge Base, página actualizada el 23 de abril de 2026",
     "https://confluence.ecmwf.int/display/CKB/ERA5%3A+data+documentation", FECHA,
     "Retardo y calendario de publicación de ERA5 y ERA5T", "4",
     "«daily updates for ERA5T are available about 5 days behind real time»; «the D-5 data are typically available by 12UTC»; «no more than three months behind real time, is called ERA5T»; pronósticos cortos de 18 h desde 06 y 18 UTC",
     ""),
    ("EA6-D03", "NCEP (2024)", "NCEP Products Inventory: Global Forecast System and Global Data Assimilation System",
     "Inventario de productos, actualizado el 6 de febrero de 2024",
     "https://www.nco.ncep.noaa.gov/pmb/products/gfs/", FECHA,
     "Consulta del calendario de disponibilidad de GDAS", "4",
     "En el texto extraído de la página no se encontró una declaración explícita de latencia; solo el inventario de archivos",
     "Latencia de GDAS1 sin verificar"),
    ("EA6-D04", "Springer (2020)", "Ficha del artículo de Cerqueira et al. (2020) en la revista Machine Learning",
     "Página editorial", "https://link.springer.com/article/10.1007/s10994-020-05910-7", FECHA,
     "Resumen y resultados publicados de EA6-01", "1",
     "Resumen y secciones 4.2 y 5 consultados en la página editorial; el PDF editorial no se descargó",
     ""),
]

PROPIAS = [
    ("EA6-P01", "README del repositorio experimental pm25_ml_experiment (sin fecha)",
     "/home/dbaez/pm25_ml_experiment/README.md", "Formulación, dominios instrumentales, estado de bloques B0–B4", "2; 4; 5"),
    ("EA6-P02", "Notas de decisiones del repositorio experimental pm25_ml_experiment (sin fecha)",
     "/home/dbaez/pm25_ml_experiment/00_docs/notas_decisiones.md", "Blanco regional por mediana horaria; cobertura de septiembre de 2024; reglas de no interpolación", "1; 3; 4"),
    ("EA6-P03", "summary_exp02_models.md (EXP02)", "/home/dbaez/pm25_ml_experiment/04_features/experiments/exp02_pm25_meteo/models/summary_exp02_models.md",
     "Métricas por horizonte y partición; persistencia", "1; 2; 3"),
    ("EA6-P04", "summary_exp_fire01.md (EXP_FIRE01)", "/home/dbaez/pm25_ml_experiment/04_features/experiments/exp_fire01/results/summary_exp_fire01.md",
     "Contraste con siete predictores radiales de FRP", "2; 5"),
    ("EA6-P05", "summary_exp05_aqi_fire01_h24.md", "/home/dbaez/pm25_ml_experiment/04_features/experiments/exp05_aqi_fire01_ridge_h24/summary_exp05_aqi_fire01_h24.md",
     "Blanco de AQI móvil a 24 h; remuestreo pareado por bloques", "1; 2; 3; 5"),
    ("EA6-P06", "summary_exp_b4.md (EXP_B4)", "/home/dbaez/pm25_ml_experiment/04_features/experiments/exp_b4/results/summary_exp_b4.md",
     "Descriptores de trayectorias; estabilidad entre ventanas; sensibilidad a episodios", "1; 3; 5"),
    ("EA6-P07", "diagnostic_summary.md y error_by_target_bin.csv (EXP01)", "/home/dbaez/pm25_ml_experiment/04_features/experiments/exp01_pm25_only/diagnostics/",
     "Error por estrato de concentración; concentración de los mayores errores", "2; 3"),
    ("EA6-P08", "PILOT_ASSESSMENT.md (WRF–CHIMERE)", "/home/dbaez/wrf_chimere_scientific_products/docs/PILOT_ASSESSMENT.md",
     "Ciclo diurno como factor de confusión; emparejamiento AOD–MODIS sin control de calidad", "3; 6"),
    ("EA6-P09", "INVENTORY.md (WRF–CHIMERE)", "/home/dbaez/wrf_chimere_scientific_products/docs/INVENTORY.md",
     "Presencia de archivos y diagnóstico PM2.5 no validado", "4; 6"),
    ("EA6-P10", "Manuscrito: 02_fundamentos_probabilisticos_pronostico.tex, 02_generalizacion_modelos_referencia.tex y 02_integracion_validacion.tex (commit 465178c)",
     "/home/dbaez/tesis_maestria/capitulos/", "Criterios teóricos de relojes, dependencia, cobertura y extremos", "1; 2; 3; 4"),
]


def principal():
    previas = json.load(open(os.path.join(AQUI, "registros_ea1_a_ea5.json"), encoding="utf-8"))
    por_id = {}
    for o in previas:
        d = dict(zip(o["cabecera"], o["valores"]))
        por_id[o["valores"][0]] = d

    filas = []
    cab = ["ID_EA6", "Tipo", "ID_origen", "Autores_anio", "Titulo", "Fuente_o_repositorio", "DOI_o_identificador",
           "Version", "Estado_en_biblioteca", "Ruta_relativa_biblioteca_tesis", "Paginas_PDF", "Bytes", "SHA256",
           "Procedencia_URL", "Fecha_acceso", "Estado_lectura_EA6", "Funcion_en_EA6", "Ejes", "Localizadores_verificados_EA6", "Observaciones"]

    def medida(ruta_rel):
        if not ruta_rel:
            return "", "", ""
        ruta = os.path.join(BIB, ruta_rel)
        if not os.path.isfile(ruta):
            raise SystemExit("Falta en la biblioteca: " + ruta)
        return paginas(ruta), str(os.path.getsize(ruta)), sha256(ruta)

    for id6, id0, ruta_rel, funcion, ejes, loc, obs in REUTILIZADAS:
        d = por_id.get(id0, {})
        ref = (d.get("Referencia") or d.get("Autores_anio") or "").strip()
        titulo = (d.get("Titulo") or "").strip()
        doi = (d.get("DOI_o_identificador") or d.get("Identificador") or d.get("DOI o identificador") or "").strip()
        url = (d.get("Procedencia_URL") or d.get("Procedencia") or "").strip()
        pag, byt, sh = medida(ruta_rel)
        sha_reg = next((x for x in (d.values() if d else []) if re.fullmatch(r"[0-9a-f]{64}", (x or "").strip())), "")
        nota = obs
        if sh and sha_reg and sh != sha_reg:
            nota = (nota + " " if nota else "") + "ATENCIÓN: el SHA-256 recalculado difiere del registro de origen."
        filas.append([id6, "Reutilizada de EA1–EA5", id0, ref, titulo, "", doi, (d.get("Version") or d.get("Versión") or "").strip(), "Preexistente" if ruta_rel else "Sin ejemplar local",
                      ruta_rel, pag, byt, sh, url, "", "Contenido según el bloque de origen; lectura dirigida en EA6 solo donde indica la columna de localizadores",
                      funcion, ejes, loc, nota])

    for id6, arch, aut, tit, fuente, ver, funcion, ejes, loc, obs in MARCO:
        pag, byt, sh = medida(IA8 + arch)
        filas.append([id6, "Preexistente (marco teórico)", "", aut, tit, fuente, "", ver, "Preexistente", IA8 + arch, pag, byt, sh, "", "",
                      "Pasajes indicados leídos en EA6", funcion, ejes, loc, obs])

    for id6, ruta_rel, aut, tit, fuente, doi, funcion, ejes, loc, obs in NUEVAS:
        pag, byt, sh = medida(ruta_rel)
        url = {"EA6-01": "https://arxiv.org/pdf/1905.11744",
               "EA6-02": "https://www.biom.uni-freiburg.de/mitarbeiter/dormann/roberts-et-al-2017-ecography.pdf",
               "EA6-03": "https://public.econ.duke.edu/~ap172/Politis_White_2004.pdf",
               "EA6-04": "https://www.jmlr.org/papers/volume11/el-yaniv10a/el-yaniv10a.pdf"}[id6]
        filas.append([id6, "Alta nueva en EA6", "", aut, tit, fuente, doi, ver, "Incorporada en EA6", ruta_rel, pag, byt, sh, url, FECHA,
                      "Texto completo recuperado; lectura dirigida a los pasajes citados", funcion, ejes, loc, obs])

    for id6, aut, tit, fuente, url, fecha, funcion, ejes, loc, obs in DOCUMENTACION:
        filas.append([id6, "Documentación oficial o editorial", "", aut, tit, fuente, url, "Página web vigente en la fecha de acceso", "No aplica (recurso en línea)", "", "", "", "", url, fecha,
                      "Texto de la página consultado en línea", funcion, ejes, loc, obs])

    for id6, aut, ruta, funcion, ejes in PROPIAS:
        existe = os.path.exists(ruta)
        filas.append([id6, "Documento propio (solo lectura)", "", aut, "", "Repositorio local del investigador", "", "Estado a la fecha de acceso", "Externo a la biblioteca", ruta, "", "", "", "", FECHA,
                      "Leído en modo de solo lectura", funcion, ejes, "", "" if existe else "Ruta no encontrada"])

    with open(SALIDA, "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, delimiter="\t", lineterminator="\n", quoting=csv.QUOTE_MINIMAL)
        w.writerow(cab)
        for f in filas:
            w.writerow([str(x).replace("\t", " ").replace("\n", " ") for x in f])
    print("filas:", len(filas), "->", SALIDA)
    for f in filas:
        if "ATENCIÓN" in f[-1] or "Ruta no encontrada" in f[-1] or f[12] == "" and f[1].startswith(("Reutilizada", "Preexistente", "Alta")):
            print("REVISAR", f[0], f[-1])


if __name__ == "__main__":
    principal()
