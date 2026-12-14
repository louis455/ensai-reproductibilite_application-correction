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
=======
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
>>>>>>> bb21623c0ff7a2635d8474a0680b1468a7cc7904
>>>>>>> 85c0b00f439f19549768e04ee0916ab4c8894013
>>>>>>> d78e9698ea9cff49453611cd64e8260ea6a44a50
>>>>>>> 1290b6a9da81394f4953c1987a69fb1edf7a86ec
Créer l'environnement virtuel à partir du `pyproject.toml` et du `uv.lock` avec [`uv`](https://docs.astral.sh/uv/):

```bash
uv sync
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
Installer les _packages_ nécessaires à partir du fichier `requirements.txt`:

```bash
pip install -r requirements.txt
>>>>>>> 498a0fd3df19f98e43e36abaa293966714fe9f4e
>>>>>>> 609fe448b8a99428396837b687f47e45eb680546
>>>>>>> 75f3025f7c184b79e399be2052f32f9f09a0e8be
>>>>>>> f822a206ce12b60d7c57ef62f23a7f074087b970
>>>>>>> bb21623c0ff7a2635d8474a0680b1468a7cc7904
>>>>>>> 85c0b00f439f19549768e04ee0916ab4c8894013
>>>>>>> d78e9698ea9cff49453611cd64e8260ea6a44a50
>>>>>>> 1290b6a9da81394f4953c1987a69fb1edf7a86ec
```

Pour pouvoir utiliser ce projet, il
est recommandé de créer un fichier `.env`
ayant la structure suivante:

```yaml
JETON_API="####" #renseigner la valeur pertinente
```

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
Lancer ensuite l'entraînement du modèle, qui sauvegarde le modèle dans `model.skops`:

```bash
uv run train.py
```

## API

Une fois le modèle entraîné, lancer l'API:

```bash
uv run uvicorn app.api:app
```

Elle estime le prix au m² d'un logement à partir de son adresse (Paris et
petite couronne uniquement). La documentation interactive est disponible sur
http://127.0.0.1:8000/docs. Exemple:

```bash
curl -G "http://127.0.0.1:8000/predict" \
  --data-urlencode "adresse=12 rue de Paris 93100 Montreuil" \
  --data-urlencode "type_local=Appartement" \
  -d surface=65 -d nombre_pieces=3
<<<<<<< HEAD
=======
<<<<<<< HEAD
=======
<<<<<<< HEAD
>>>>>>> d78e9698ea9cff49453611cd64e8260ea6a44a50
>>>>>>> 1290b6a9da81394f4953c1987a69fb1edf7a86ec
```

### Avec Docker

L'API peut aussi être lancée dans un conteneur Docker :

```bash
docker build -t application .
docker run -p 8000:8000 application
```

Au démarrage, le conteneur entraîne d'abord le modèle (`train.py`), puis lance
l'API sur le port 8000 (écoute sur l'adresse `0.0.0.0`).

<<<<<<< HEAD
### Déploiement

L'API est déployée sur Kubernetes avec ArgoCD. Les manifestes de déploiement
ne sont pas dans ce dépôt mais dans le dépôt GitOps `application-deployment`,
que ArgoCD surveille. L'API est disponible à l'adresse
https://<APP_NAME>.lab.sspcloud.fr (à remplacer par votre propre URL).

## Site web

Le projet est présenté par un site Quarto (`index.qmd`, `_quarto.yml`). Le
workflow `.github/workflows/publish.yml` le construit et le publie sur GitHub
Pages, à l'adresse https://<GITHUB_USERNAME>.github.io/application (à remplacer par
votre propre URL).

Pour le prévisualiser en local, après avoir installé
[Quarto](https://quarto.org/docs/get-started/):

```bash
quarto preview
```

=======
<<<<<<< HEAD
### Sur Kubernetes

Le dossier `deployment/` contient les manifestes Kubernetes de l'API. Le jeton
est stocké dans un _secret_, puis les manifestes sont appliqués :

```bash
kubectl create secret generic api-jeton --from-literal=JETON_API='mon_jeton'
kubectl apply -f deployment/
```

L'API est alors accessible à l'URL indiquée dans `deployment/ingress.yaml`
(remplacer `<APP_NAME>` et `<DOCKERHUB_USERNAME>` par les vôtres).

=======
=======
=======
Lancer ensuite la chaîne de traitement:

```bash
<<<<<<< HEAD
uv run main.py
>>>>>>> bb21623c0ff7a2635d8474a0680b1468a7cc7904
```

>>>>>>> 85c0b00f439f19549768e04ee0916ab4c8894013
>>>>>>> d78e9698ea9cff49453611cd64e8260ea6a44a50
>>>>>>> 1290b6a9da81394f4953c1987a69fb1edf7a86ec
## Contribuer

Avant chaque _commit_, un _hook_ `pre-commit` vérifie le code avec `ruff`
(_linter_ et _formatter_). Pour l'activer dans votre copie du dépôt:

```bash
uvx pre-commit install
<<<<<<< HEAD
=======
<<<<<<< HEAD
=======
<<<<<<< HEAD
=======
<<<<<<< HEAD
=======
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
>>>>>>> bb21623c0ff7a2635d8474a0680b1468a7cc7904
>>>>>>> 85c0b00f439f19549768e04ee0916ab4c8894013
>>>>>>> d78e9698ea9cff49453611cd64e8260ea6a44a50
>>>>>>> 1290b6a9da81394f4953c1987a69fb1edf7a86ec
```

## Sources utilisées

* Données DVF récupérées et simplifiées de https://www.data.gouv.fr/datasets/demandes-de-valeurs-foncieres
* Données carroyées Filosofi: https://www.data.gouv.fr/datasets/revenus-pauvrete-et-niveau-de-vie-donnees-carroyees-2019-et-2021-dispositif-fichier-localise-social-et-fiscal-filosofi
* Données agrégées Filosofi récupérées depuis l'API Melodi de l'Insee
