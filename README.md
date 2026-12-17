# Predicción de precios de viviendas

[![CI](https://github.com/esteban-jgs/housing-prices-ia/actions/workflows/ci.yml/badge.svg)](https://github.com/esteban-jgs/housing-prices-ia/actions/workflows/ci.yml)
![Python 3.11](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-1.8-F7931E?logo=scikitlearn&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.57-FF4B4B?logo=streamlit&logoColor=white)

Sistema de regresión que estima el precio de venta de una vivienda a partir de 22 características, con el dataset Ames Housing (1460 registros). Compara una Regresión Lineal con un Random Forest e incluye una app en Streamlit que explica cada predicción con SHAP y un modelo de lenguaje local (Ollama).

## Resultados

| Modelo | MAE | RMSE | R² | RMSE en validación cruzada |
| --- | --- | --- | --- | --- |
| **Random Forest** (modelo final) | 17 212 USD | **27 308 USD** | **0.903** | 30 007 ± 5 023 USD |
| Regresión Lineal con `log1p` | **16 208 USD** | 28 581 USD | 0.894 | **28 600 ± 4 533 USD** |

Se eligió Random Forest por tener el menor RMSE y el mayor R² en el conjunto de prueba. La diferencia con la Regresión Lineal no es estadísticamente significativa (prueba *t* pareada, p ≈ 0.13), y esta última es más estable y sobreajusta menos. Por eso la app muestra la estimación de ambos modelos y una combinada.

Las métricas salen de [`reports/metrics_comparison.csv`](reports/metrics_comparison.csv) y el aporte de cada transformación está en [`reports/ablation_study.csv`](reports/ablation_study.csv).

## Qué incluye

- Pipeline reproducible de limpieza y transformación con `Pipeline` y `ColumnTransformer`.
- Entrenamiento, validación cruzada (KFold = 5) y ajuste de hiperparámetros con `GridSearchCV`.
- App en Streamlit con cuatro pestañas: comparación de modelos, variables más influyentes, rendimiento y explicación con IA.
- Predicción por consola.
- Notebook con el análisis exploratorio, los residuos y el diagnóstico de sobreajuste.
- 39 pruebas automatizadas que corren en GitHub Actions.

## Inicio rápido

Requiere Python 3.11. Los scripts crean el entorno virtual, instalan las dependencias y abren la app. Si todavía no hay modelos en `models/`, los entrenan primero.

Windows (PowerShell):

```powershell
.\scripts\setup_env.ps1
.\scripts\run_app.ps1
```

Linux o macOS:

```bash
chmod +x scripts/setup_env.sh scripts/run_app.sh
./scripts/setup_env.sh
./scripts/run_app.sh
```

<details>
<summary>Instalación manual</summary>

```bash
python -m venv .venv
source .venv/bin/activate      # en Windows: .\.venv\Scripts\activate
pip install -r requirements.txt
python -m src.train
python -m streamlit run app/streamlit_app.py
```

Para ejecutar el notebook se necesitan además las dependencias de `requirements-notebook.txt`.

</details>

## Uso

Entrenar los dos modelos (agregar `--tune` para repetir el ajuste de hiperparámetros):

```bash
python -m src.train
```

Predecir desde la consola:

```bash
python -m src.predict --tamano 120 --ubicacion NAmes --habitaciones 3
```

Las variables que no se indican se completan con la mediana o la moda de los datos de entrenamiento.

Correr las pruebas:

```bash
pip install pytest
python -m pytest tests/ -v
```

Generar los reportes de correlación, importancia y frecuencias en `reports/diagnostics/`:

```bash
python scripts/feature_diagnostics.py
```

## Explicación con IA

La app usa SHAP para identificar las variables que más influyeron en cada predicción y un modelo local de Ollama para redactar la explicación en español. Los datos no salen de la computadora.

Para activarlo, se ejecuta `scripts/init_ollama.ps1` (Windows) o `scripts/init_ollama.sh` (Linux o macOS) y se copia `.env.example` como `.env`. Si Ollama no está disponible, la app genera la explicación con una plantilla a partir de los mismos factores SHAP.

## Estructura

```text
housing-prices-ia/
├── app/                  # app en Streamlit
│   └── explainability/   # SHAP y proveedores de LLM
├── src/                  # preprocesamiento, entrenamiento y predicción
├── data/                 # dataset y definición de las 22 variables
├── notebooks/            # análisis completo
├── reports/              # métricas y estudio de ablación
├── docs/                 # documento técnico y descripción del dataset
├── scripts/              # instalación, ejecución y diagnóstico
└── tests/                # pruebas del pipeline y de la explicabilidad
```

## Documentación

- [Documento técnico](docs/document.md) ([PDF](docs/document.pdf))
- [Notebook del proyecto](notebooks/01_housing_prices_proyecto_final.ipynb)
- [Descripción del dataset](docs/dataset/data_description_es.txt)

## Autores

Proyecto final del curso Inteligencia Artificial, Universidad Nacional de Costa Rica, Sede Regional Brunca, Campus Pérez Zeledón.

- Esteban Granados Sibaja
- Juan Carlos Camacho Solano
- Allan Vargas Torrer
- Francisco Mora Cabezas
