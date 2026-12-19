# Housing Price Prediction

[![CI](https://github.com/esteban-jgs/housing-prices-ia/actions/workflows/ci.yml/badge.svg)](https://github.com/esteban-jgs/housing-prices-ia/actions/workflows/ci.yml)
![Python 3.11](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-1.8-F7931E?logo=scikitlearn&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.57-FF4B4B?logo=streamlit&logoColor=white)

Regression system that estimates the sale price of a house from 22 features, using the Ames Housing dataset (1,460 records). It compares a Linear Regression with a Random Forest and includes a Streamlit app that explains each prediction with SHAP and a local language model (Ollama).

Built as the final project of the Artificial Intelligence course at Universidad Nacional de Costa Rica (UNA). The app, the notebook and the technical document are in Spanish.

<p align="center">
  <img src="docs/images/app.png" alt="Result screen with the estimated price and the comparison of both models" width="720" />
</p>

## Results

| Model | MAE | RMSE | R² | Cross-validation RMSE |
| --- | --- | --- | --- | --- |
| **Random Forest** (final model) | $17,212 | **$27,308** | **0.903** | $30,007 ± $5,023 |
| Linear Regression with `log1p` | **$16,208** | $28,581 | 0.894 | **$28,600 ± $4,533** |

Random Forest was chosen for its lower RMSE and higher R² on the test set. The difference with Linear Regression is not statistically significant (paired *t*-test, p ≈ 0.13), and the linear model is more stable and overfits less. For that reason, the app shows the estimate of both models and a combined one.

The metrics come from [`reports/metrics_comparison.csv`](reports/metrics_comparison.csv), and the effect of each transformation is in [`reports/ablation_study.csv`](reports/ablation_study.csv).

## Features

- Reproducible cleaning and transformation pipeline with `Pipeline` and `ColumnTransformer`.
- Training, cross-validation (KFold = 5) and hyperparameter tuning with `GridSearchCV`.
- Streamlit app with four tabs: model comparison, most influential variables, performance and AI explanation.
- Command-line predictions.
- Notebook with the exploratory analysis, residuals and overfitting diagnosis.
- 41 automated tests that run on GitHub Actions.

## Getting started

Requires Python 3.11. The scripts create the virtual environment, install the dependencies and open the app. If there are no models in `models/` yet, they train them first.

Windows (PowerShell):

```powershell
.\scripts\setup_env.ps1
.\scripts\run_app.ps1
```

Linux or macOS:

```bash
chmod +x scripts/setup_env.sh scripts/run_app.sh
./scripts/setup_env.sh
./scripts/run_app.sh
```

<details>
<summary>Manual installation</summary>

```bash
python -m venv .venv
source .venv/bin/activate      # on Windows: .\.venv\Scripts\activate
pip install -r requirements.txt
python -m src.train
python -m streamlit run app/streamlit_app.py
```

The notebook also needs the dependencies in `requirements-notebook.txt`.

</details>

## Usage

Train both models (add `--tune` to repeat the hyperparameter tuning):

```bash
python -m src.train
```

Predict from the command line, with the size in square meters, the neighborhood and the number of bedrooms:

```bash
python -m src.predict --tamano 120 --ubicacion NAmes --habitaciones 3
```

Any other variable is filled in with the median or mode of the training data.

Run the tests:

```bash
pip install pytest
python -m pytest tests/ -v
```

Generate the correlation, importance and frequency reports in `reports/diagnostics/`:

```bash
python scripts/feature_diagnostics.py
```

Repeat the ablation study:

```bash
python -m scripts.ablation_study
```

## AI explanation

The app uses SHAP to find the variables that influenced each prediction the most, and a local Ollama model to write the explanation in Spanish. With the default configuration, the data never leaves your computer.

To enable it, run `scripts/init_ollama.ps1` (Windows) or `scripts/init_ollama.sh` (Linux or macOS) and copy `.env.example` to `.env`. If Ollama is not available, the app builds the explanation from a template with the same SHAP factors.

## Project structure

```text
housing-prices-ia/
├── app/                  # Streamlit app
│   └── explainability/   # SHAP and LLM providers
├── src/                  # preprocessing, training and prediction
├── data/                 # dataset and definition of the 22 variables
├── notebooks/            # full analysis
├── reports/              # metrics and ablation study
├── docs/                 # technical document and dataset description
├── scripts/              # setup, execution and diagnostics
└── tests/                # pipeline and explainability tests
```

## Documentation

- [Technical document](docs/document.md), in Spanish
- [Project notebook](notebooks/01_housing_prices_proyecto_final.ipynb), in Spanish
- [Dataset description](docs/dataset/data_description.txt)

## Academic context

- **Course:** Artificial Intelligence, Universidad Nacional de Costa Rica, Brunca Regional Campus, Pérez Zeledón
- **Authors:** Esteban Granados Sibaja, Juan Carlos Camacho Solano, Allan Vargas Torrer and Francisco Mora Cabezas
