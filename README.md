# Prix de l'immobilier en petite couronne parisienne

Prédiction du prix au m² des logements vendus en 2022 à Paris et dans
les départements de la petite couronne (92, 93, 94), à partir des
données DVF enrichies par des données socio-économiques (Filosofi).

Exercice fil rouge du cours de "Mise en production de projets de data science" (ENSAE), guidé sur https://ensae-reproductibilite.github.io/website/chapters/application.html

## Utilisation

<<<<<<< HEAD
=======
<<<<<<< HEAD
=======
<<<<<<< HEAD
=======
<<<<<<< HEAD
>>>>>>> 609fe448b8a99428396837b687f47e45eb680546
>>>>>>> 75f3025f7c184b79e399be2052f32f9f09a0e8be
>>>>>>> f822a206ce12b60d7c57ef62f23a7f074087b970
Créer l'environnement virtuel à partir du `pyproject.toml` et du `uv.lock` avec [`uv`](https://docs.astral.sh/uv/):

```bash
uv sync
<<<<<<< HEAD
=======
<<<<<<< HEAD
=======
<<<<<<< HEAD
=======
=======
Installer les _packages_ nécessaires à partir du fichier `requirements.txt`:

```bash
pip install -r requirements.txt
>>>>>>> 498a0fd3df19f98e43e36abaa293966714fe9f4e
>>>>>>> 609fe448b8a99428396837b687f47e45eb680546
>>>>>>> 75f3025f7c184b79e399be2052f32f9f09a0e8be
>>>>>>> f822a206ce12b60d7c57ef62f23a7f074087b970
```

Pour pouvoir utiliser ce projet, il
est recommandé de créer un fichier `.env`
ayant la structure suivante:

```yaml
JETON_API="####" #renseigner la valeur pertinente
```

Lancer ensuite la chaîne de traitement:

```bash
<<<<<<< HEAD
uv run main.py
```

## Contribuer

Avant chaque _commit_, un _hook_ `pre-commit` vérifie le code avec `ruff`
(_linter_ et _formatter_). Pour l'activer dans votre copie du dépôt:

```bash
uvx pre-commit install
=======
<<<<<<< HEAD
uv run main.py
=======
<<<<<<< HEAD
uv run main.py
=======
<<<<<<< HEAD
uv run main.py
=======
python main.py
>>>>>>> 498a0fd3df19f98e43e36abaa293966714fe9f4e
>>>>>>> 609fe448b8a99428396837b687f47e45eb680546
>>>>>>> 75f3025f7c184b79e399be2052f32f9f09a0e8be
>>>>>>> f822a206ce12b60d7c57ef62f23a7f074087b970
```

## Sources utilisées

* Données DVF récupérées et simplifiées de https://www.data.gouv.fr/datasets/demandes-de-valeurs-foncieres
* Données carroyées Filosofi: https://www.data.gouv.fr/datasets/revenus-pauvrete-et-niveau-de-vie-donnees-carroyees-2019-et-2021-dispositif-fichier-localise-social-et-fiscal-filosofi
* Données agrégées Filosofi récupérées depuis l'API Melodi de l'Insee
