"""
Data validation functions
"""

import logging

import duckdb
import pandas as pd

logger = logging.getLogger(__name__)


def check_code_commune_formatting(
    connection: duckdb.DuckDBPyConnection,
<<<<<<< HEAD
    table: str = "dvf",
=======
<<<<<<< HEAD
    table: str = "dvf",
=======
<<<<<<< HEAD
    table: str = "dvf",
=======
<<<<<<< HEAD
    table: str = "dvf",
=======
<<<<<<< HEAD
    table: str = "dvf",
=======
<<<<<<< HEAD
    table: str = "dvf",
=======
<<<<<<< HEAD
    table: str = "dvf",
=======
<<<<<<< HEAD
    table: str = "dvf",
=======
<<<<<<< HEAD
    table: str = "dvf",
=======
    df: pd.DataFrame,
>>>>>>> 5ce063f45bf4c387c4a471fc6550b52602455fa0
>>>>>>> 498a0fd3df19f98e43e36abaa293966714fe9f4e
>>>>>>> 609fe448b8a99428396837b687f47e45eb680546
>>>>>>> 75f3025f7c184b79e399be2052f32f9f09a0e8be
>>>>>>> f822a206ce12b60d7c57ef62f23a7f074087b970
>>>>>>> bb21623c0ff7a2635d8474a0680b1468a7cc7904
>>>>>>> 85c0b00f439f19549768e04ee0916ab4c8894013
>>>>>>> d78e9698ea9cff49453611cd64e8260ea6a44a50
>>>>>>> 1290b6a9da81394f4953c1987a69fb1edf7a86ec
):
    """Check that code_commune has 5 characters and starts with the department"""

    query = (
        "SELECT COUNT(*) AS n_bad "
<<<<<<< HEAD
        f"FROM {table} "
=======
<<<<<<< HEAD
        f"FROM {table} "
=======
<<<<<<< HEAD
        f"FROM {table} "
=======
<<<<<<< HEAD
        f"FROM {table} "
=======
<<<<<<< HEAD
        f"FROM {table} "
=======
<<<<<<< HEAD
        f"FROM {table} "
=======
<<<<<<< HEAD
        f"FROM {table} "
=======
<<<<<<< HEAD
        f"FROM {table} "
=======
<<<<<<< HEAD
        f"FROM {table} "
=======
        "FROM df "
>>>>>>> 5ce063f45bf4c387c4a471fc6550b52602455fa0
>>>>>>> 498a0fd3df19f98e43e36abaa293966714fe9f4e
>>>>>>> 609fe448b8a99428396837b687f47e45eb680546
>>>>>>> 75f3025f7c184b79e399be2052f32f9f09a0e8be
>>>>>>> f822a206ce12b60d7c57ef62f23a7f074087b970
>>>>>>> bb21623c0ff7a2635d8474a0680b1468a7cc7904
>>>>>>> 85c0b00f439f19549768e04ee0916ab4c8894013
>>>>>>> d78e9698ea9cff49453611cd64e8260ea6a44a50
>>>>>>> 1290b6a9da81394f4953c1987a69fb1edf7a86ec
        "WHERE length(code_commune) <> 5 "
        "OR NOT starts_with(code_commune, code_departement)"
    )

    bad = connection.sql(query).fetchall()[0][0]

    if bad == 0:
        logger.info(
            "Test OK: code_commune always has 5 characters starting with the department"
        )
    else:
        logger.warning(f"Issue in code_commune: {bad} malformed codes")


def check_missing_values(
    connection: duckdb.DuckDBPyConnection,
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
    variable: str = "valeur_fonciere",
    table: str = "dvf",
):
    """Count the missing values of a variable"""

    query = f"SELECT COUNT(*) AS n_missing FROM {table} WHERE {variable} IS NULL"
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
<<<<<<< HEAD
=======
<<<<<<< HEAD
=======
<<<<<<< HEAD
=======
=======
    df: pd.DataFrame,
    variable: str = "valeur_fonciere",
):
    """Count the missing values of a variable"""

    query = f"SELECT COUNT(*) AS n_missing FROM df WHERE {variable} IS NULL"
>>>>>>> 5ce063f45bf4c387c4a471fc6550b52602455fa0
>>>>>>> 498a0fd3df19f98e43e36abaa293966714fe9f4e
>>>>>>> 609fe448b8a99428396837b687f47e45eb680546
>>>>>>> 75f3025f7c184b79e399be2052f32f9f09a0e8be
>>>>>>> f822a206ce12b60d7c57ef62f23a7f074087b970
>>>>>>> bb21623c0ff7a2635d8474a0680b1468a7cc7904
>>>>>>> 85c0b00f439f19549768e04ee0916ab4c8894013
>>>>>>> d78e9698ea9cff49453611cd64e8260ea6a44a50
>>>>>>> 1290b6a9da81394f4953c1987a69fb1edf7a86ec

    n_missing = connection.sql(query).fetchall()[0][0]

    message_ok = f"No missing values for variable {variable}"
    message_warn = f"{n_missing} missing values for variable {variable}"
    if n_missing == 0:
        logger.info(message_ok)
    else:
        logger.warning(message_warn)


def check_unseen_categories(
    train_dataset: pd.DataFrame,
    test_dataset: pd.DataFrame,
    variable: str,
):
    """Check that every test category also appears in the training set

    Unseen categories are encoded as unknown (-1): the model has learned nothing
    about them, so their predictions are unreliable.
    """

    if set(test_dataset[variable].dropna().unique()) - set(
        train_dataset[variable].dropna().unique()
    ):
        logger.warning(f"Categories of {variable} missing from the training set")
    else:
        logger.info(f"All test categories of {variable} are known to the model")
