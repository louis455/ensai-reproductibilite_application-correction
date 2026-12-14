"""
Data retrieval functions
"""

import logging
<<<<<<< HEAD
=======
<<<<<<< HEAD
=======
<<<<<<< HEAD
=======
<<<<<<< HEAD
>>>>>>> 85c0b00f439f19549768e04ee0916ab4c8894013
>>>>>>> d78e9698ea9cff49453611cd64e8260ea6a44a50
>>>>>>> 1290b6a9da81394f4953c1987a69fb1edf7a86ec

import duckdb
import geopandas as gpd
import numpy as np
<<<<<<< HEAD
=======
<<<<<<< HEAD
=======
<<<<<<< HEAD
=======
=======
<<<<<<< HEAD

import duckdb
=======
<<<<<<< HEAD

import duckdb
=======
<<<<<<< HEAD

import duckdb
=======
<<<<<<< HEAD

import duckdb
=======
<<<<<<< HEAD

import duckdb
=======
from pathlib import Path

>>>>>>> 5ce063f45bf4c387c4a471fc6550b52602455fa0
>>>>>>> 498a0fd3df19f98e43e36abaa293966714fe9f4e
>>>>>>> 609fe448b8a99428396837b687f47e45eb680546
>>>>>>> 75f3025f7c184b79e399be2052f32f9f09a0e8be
>>>>>>> f822a206ce12b60d7c57ef62f23a7f074087b970
import geopandas as gpd
>>>>>>> bb21623c0ff7a2635d8474a0680b1468a7cc7904
>>>>>>> 85c0b00f439f19549768e04ee0916ab4c8894013
>>>>>>> d78e9698ea9cff49453611cd64e8260ea6a44a50
>>>>>>> 1290b6a9da81394f4953c1987a69fb1edf7a86ec
import pandas as pd
import requests

logger = logging.getLogger(__name__)

<<<<<<< HEAD
=======
<<<<<<< HEAD
=======
<<<<<<< HEAD
=======
<<<<<<< HEAD
>>>>>>> 85c0b00f439f19549768e04ee0916ab4c8894013
>>>>>>> d78e9698ea9cff49453611cd64e8260ea6a44a50
>>>>>>> 1290b6a9da81394f4953c1987a69fb1edf7a86ec
# Filosofi columns we keep, raw name -> our name
FILOSOFI_COLUMNS = {
    "men": "nbre_menages",
    "men_pauv": "nbre_menages_pauvres",
    "men_prop": "nbre_menages_prop",
    "ind_snv": "somme_nv_vie",
    "log_soc": "nbre_logements_sociaux",
    "log_av45": "nbre_logements_avant_1945",
    "men_surf": "surface_totale_logements",
}


<<<<<<< HEAD
=======
<<<<<<< HEAD
=======
<<<<<<< HEAD
=======
=======

<<<<<<< HEAD
=======
<<<<<<< HEAD
=======
<<<<<<< HEAD
=======
<<<<<<< HEAD
=======
<<<<<<< HEAD
=======
def download_sources(url_fichier: str, cible: Path) -> None:
    """Download url_fichier and write it to cible"""
    r = requests.get(url_fichier, timeout=120)
    r.raise_for_status()
    with open(cible, "wb") as f:
        f.write(r.content)


>>>>>>> 5ce063f45bf4c387c4a471fc6550b52602455fa0
>>>>>>> 498a0fd3df19f98e43e36abaa293966714fe9f4e
>>>>>>> 609fe448b8a99428396837b687f47e45eb680546
>>>>>>> 75f3025f7c184b79e399be2052f32f9f09a0e8be
>>>>>>> f822a206ce12b60d7c57ef62f23a7f074087b970
>>>>>>> bb21623c0ff7a2635d8474a0680b1468a7cc7904
>>>>>>> 85c0b00f439f19549768e04ee0916ab4c8894013
>>>>>>> d78e9698ea9cff49453611cd64e8260ea6a44a50
>>>>>>> 1290b6a9da81394f4953c1987a69fb1edf7a86ec
def get_melodi_indicator(
    code: str,
    value_name: str,
    jeton_api: str,
    dataset: str = "DS_FILOSOFI_CC",
    dimension: str = "FILOSOFI_MEASURE",
    time_period: int = 2023,
    geo_level: tuple[str, ...] = ("COM", "ARM"),
) -> pd.DataFrame:
    """Fetch a municipality-level indicator from the Insee Melodi API

    DVF codes Paris by arrondissement (75101 to 75120), not as one municipality
    (75056): without the ARM level, Paris sales would get no municipality data.
    """

    url = f"https://api.insee.fr/melodi/data/{dataset}"

    params = {
        "GEO": list(geo_level),
        dimension: code,
        "TIME_PERIOD": time_period,
        "maxResult": 40000,
    }

    headers = {"Authorization": f"Bearer {jeton_api}"}

    response = requests.get(url, params=params, headers=headers, timeout=60)
    response.raise_for_status()
    observations = response.json()["observations"]

    return pd.DataFrame(
        {
            "CODGEO": obs["dimensions"]["GEO"].split("-")[-1],
            value_name: obs["measures"]["OBS_VALUE_NIVEAU"].get("value"),
        }
        for obs in observations
    )


<<<<<<< HEAD
def add_filosofi_carreaux(
    dvf: gpd.GeoDataFrame, connection: duckdb.DuckDBPyConnection, url_filosofi: str
=======
<<<<<<< HEAD
def add_filosofi_carreaux(
    dvf: gpd.GeoDataFrame, connection: duckdb.DuckDBPyConnection, url_filosofi: str
=======
<<<<<<< HEAD
def add_filosofi_carreaux(
    dvf: gpd.GeoDataFrame, connection: duckdb.DuckDBPyConnection, url_filosofi: str
=======
<<<<<<< HEAD
def add_filosofi_carreaux(
    dvf: gpd.GeoDataFrame, connection: duckdb.DuckDBPyConnection, url_filosofi: str
=======
<<<<<<< HEAD
def add_filosofi_carreaux(
    dvf: gpd.GeoDataFrame, connection: duckdb.DuckDBPyConnection, url_filosofi: str
=======
<<<<<<< HEAD
def add_filosofi_carreaux(
    dvf: gpd.GeoDataFrame, connection: duckdb.DuckDBPyConnection, url_filosofi: str
=======
<<<<<<< HEAD
def add_filosofi_carreaux(
    dvf: gpd.GeoDataFrame, connection: duckdb.DuckDBPyConnection, url_filosofi: str
=======
<<<<<<< HEAD
def add_filosofi_carreaux(
    dvf: gpd.GeoDataFrame, connection: duckdb.DuckDBPyConnection, url_filosofi: str
=======
<<<<<<< HEAD
def add_filosofi_carreaux(
    dvf: gpd.GeoDataFrame, connection: duckdb.DuckDBPyConnection, url_filosofi: str
=======
def download_missing_sources(sources: dict[str, str], data_location: Path) -> None:
    """Download each source file that is not already in data_location"""
    data_location.mkdir(parents=True, exist_ok=True)

    for nom_fichier, url_source in sources.items():
        chemin = data_location / nom_fichier
        if chemin.exists():
            taille = chemin.stat().st_size / 1e6
            logger.info(f"{nom_fichier} déjà présent ({taille:.0f} Mo)")
        else:
            logger.info(f"Téléchargement de {nom_fichier} ...")
            download_sources(url_source, chemin)
            logger.info(f"  -> {chemin.stat().st_size / 1e6:.0f} Mo")


def add_filosofi_carreaux(
    dvf: gpd.GeoDataFrame, chemin_filosofi: Path
>>>>>>> 5ce063f45bf4c387c4a471fc6550b52602455fa0
>>>>>>> 498a0fd3df19f98e43e36abaa293966714fe9f4e
>>>>>>> 609fe448b8a99428396837b687f47e45eb680546
>>>>>>> 75f3025f7c184b79e399be2052f32f9f09a0e8be
>>>>>>> f822a206ce12b60d7c57ef62f23a7f074087b970
>>>>>>> bb21623c0ff7a2635d8474a0680b1468a7cc7904
>>>>>>> 85c0b00f439f19549768e04ee0916ab4c8894013
>>>>>>> d78e9698ea9cff49453611cd64e8260ea6a44a50
>>>>>>> 1290b6a9da81394f4953c1987a69fb1edf7a86ec
) -> gpd.GeoDataFrame:
    """Attach to each transaction the Filosofi 200m cell it falls into"""
    filo_cols = [
        "idcar_200m",
        "ind",
<<<<<<< HEAD
        *FILOSOFI_COLUMNS,
        "geometry",
    ]
=======
<<<<<<< HEAD
        *FILOSOFI_COLUMNS,
        "geometry",
    ]
=======
<<<<<<< HEAD
        *FILOSOFI_COLUMNS,
        "geometry",
    ]
=======
<<<<<<< HEAD
        *FILOSOFI_COLUMNS,
        "geometry",
    ]
=======
        "men",
        "men_pauv",
        "men_prop",
        "ind_snv",
        "log_soc",
        "log_av45",
        "men_surf",
        "geometry",
    ]
<<<<<<< HEAD
=======
<<<<<<< HEAD
=======
<<<<<<< HEAD
=======
<<<<<<< HEAD
=======
<<<<<<< HEAD
>>>>>>> 498a0fd3df19f98e43e36abaa293966714fe9f4e
>>>>>>> 609fe448b8a99428396837b687f47e45eb680546
>>>>>>> 75f3025f7c184b79e399be2052f32f9f09a0e8be
>>>>>>> f822a206ce12b60d7c57ef62f23a7f074087b970
>>>>>>> bb21623c0ff7a2635d8474a0680b1468a7cc7904
>>>>>>> 85c0b00f439f19549768e04ee0916ab4c8894013
>>>>>>> d78e9698ea9cff49453611cd64e8260ea6a44a50
>>>>>>> 1290b6a9da81394f4953c1987a69fb1edf7a86ec
    # The GeoParquet bbox column (EPSG:3035) lets us read only the cells that
    # overlap the transactions instead of the whole of France
    xmin, ymin, xmax, ymax = dvf.to_crs("EPSG:3035").total_bounds
    filo = connection.sql(f"""
        SELECT {", ".join(filo_cols)}
        FROM read_parquet('{url_filosofi}')
        WHERE bbox.xmin <= {xmax} AND bbox.xmax >= {xmin}
        AND bbox.ymin <= {ymax} AND bbox.ymax >= {ymin}
    """).to_df()
    # DuckDB returns the geometry as WKB bytearrays
    filo = gpd.GeoDataFrame(
        filo,
        geometry=gpd.GeoSeries.from_wkb(filo["geometry"].apply(bytes)),
        crs="EPSG:3035",
    )
<<<<<<< HEAD
    filo = filo.rename(columns=FILOSOFI_COLUMNS)
=======
<<<<<<< HEAD
    filo = filo.rename(columns=FILOSOFI_COLUMNS)
=======
<<<<<<< HEAD
    filo = filo.rename(columns=FILOSOFI_COLUMNS)
=======
<<<<<<< HEAD
    filo = filo.rename(columns=FILOSOFI_COLUMNS)
=======
<<<<<<< HEAD
=======
<<<<<<< HEAD
=======
<<<<<<< HEAD
=======
<<<<<<< HEAD
=======
=======
    filo = gpd.read_parquet(chemin_filosofi, columns=filo_cols)
>>>>>>> 5ce063f45bf4c387c4a471fc6550b52602455fa0
>>>>>>> 498a0fd3df19f98e43e36abaa293966714fe9f4e
>>>>>>> 609fe448b8a99428396837b687f47e45eb680546
>>>>>>> 75f3025f7c184b79e399be2052f32f9f09a0e8be
>>>>>>> f822a206ce12b60d7c57ef62f23a7f074087b970
    filo = filo.rename(
        columns={
            "men": "nbre_menages",
            "men_pauv": "nbre_menages_pauvres",
            "men_prop": "nbre_menages_prop",
            "ind_snv": "somme_nv_vie",
            "log_soc": "nbre_logements_sociaux",
            "log_av45": "nbre_logements_avant_1945",
            "men_surf": "surface_totale_logements",
        }
    )
>>>>>>> bb21623c0ff7a2635d8474a0680b1468a7cc7904
>>>>>>> 85c0b00f439f19549768e04ee0916ab4c8894013
>>>>>>> d78e9698ea9cff49453611cd64e8260ea6a44a50
>>>>>>> 1290b6a9da81394f4953c1987a69fb1edf7a86ec

    logger.info(
        f"Reprojection de {dvf.shape[0]} transactions immobilières "
        f"du CRS {dvf.crs.to_epsg()} à {filo.crs.to_epsg()}"
    )

    dvf = dvf.to_crs(filo.crs)
    return dvf.sjoin(filo, how="left", predicate="within")


def add_filosofi_communes(dvf: gpd.GeoDataFrame, jeton_api: str) -> gpd.GeoDataFrame:
    """Attach the median income and poverty rate of each municipality"""
    indicateurs = [
        get_melodi_indicator(
            code="MED_SL", value_name="NIVVIE_MEDIAN", jeton_api=jeton_api
        ),
        get_melodi_indicator(
            code="PR_MD60", value_name="TAUX_PAUVRETE", jeton_api=jeton_api
        ),
    ]

    for indicateur in indicateurs:
        dvf = dvf.merge(
            indicateur, left_on="code_commune", right_on="CODGEO", how="left"
        ).drop(columns="CODGEO")

    return dvf
<<<<<<< HEAD
=======
<<<<<<< HEAD
=======
<<<<<<< HEAD
=======
<<<<<<< HEAD
>>>>>>> 85c0b00f439f19549768e04ee0916ab4c8894013
>>>>>>> d78e9698ea9cff49453611cd64e8260ea6a44a50
>>>>>>> 1290b6a9da81394f4953c1987a69fb1edf7a86ec


def get_filosofi_carreau(
    longitude: float,
    latitude: float,
    connection: duckdb.DuckDBPyConnection,
    url_filosofi: str,
) -> pd.DataFrame:
    """Return the Filosofi 200m cell containing a point, as a one-row DataFrame

    Used to describe a single address at prediction time: the same columns as
    add_filosofi_carreaux are returned, with NaN if the point lies in no cell.
    """
    connection.execute("INSTALL spatial")
    connection.execute("LOAD spatial")

    colonnes = ["idcar_200m", "ind", *FILOSOFI_COLUMNS]
    # The point is projected to EPSG:3035, the CRS of the cells, as in
    # add_filosofi_carreaux. The bbox column limits the rows read.
    filo = connection.sql(f"""
        WITH pt AS (
            SELECT ST_Transform(
                ST_Point({longitude}, {latitude}), 'EPSG:4326', 'EPSG:3035',
                always_xy := true
            ) AS p
        ),
        xy AS (SELECT ST_X(p) x, ST_Y(p) y, p FROM pt)
        SELECT {", ".join(colonnes)}
        FROM read_parquet('{url_filosofi}'), xy
        WHERE bbox.xmin <= x AND bbox.xmax >= x AND bbox.ymin <= y AND bbox.ymax >= y
        AND ST_Contains(geometry, p)
    """).to_df()

    if filo.empty:
        filo = pd.DataFrame([{col: np.nan for col in colonnes}])
    return filo.rename(columns=FILOSOFI_COLUMNS)
<<<<<<< HEAD
=======
<<<<<<< HEAD
=======
<<<<<<< HEAD
=======
=======
>>>>>>> bb21623c0ff7a2635d8474a0680b1468a7cc7904
>>>>>>> 85c0b00f439f19549768e04ee0916ab4c8894013
>>>>>>> d78e9698ea9cff49453611cd64e8260ea6a44a50
>>>>>>> 1290b6a9da81394f4953c1987a69fb1edf7a86ec
