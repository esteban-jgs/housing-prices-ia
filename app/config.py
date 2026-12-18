"""Configuration constants for the Streamlit housing app."""

from __future__ import annotations

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
MODELS_DIR = PROJECT_ROOT / "models"
DATA_PATH = PROJECT_ROOT / "data" / "raw" / "train.csv"
METRICS_PATH = PROJECT_ROOT / "reports" / "metrics_comparison.csv"

INTEGER_LIKE_FEATURES = {
    "YearBuilt",
    "YearRemodAdd",
    "OverallQual",
    "OverallCond",
    "FullBath",
    "HalfBath",
    "BedroomAbvGr",
    "TotRmsAbvGrd",
    "GarageCars",
    "Fireplaces",
}

NUMERIC_FEATURE_HINTS = {
    "GrLivArea",
    "TotalBsmtSF",
    "1stFlrSF",
    "2ndFlrSF",
    "LotArea",
    "YearBuilt",
    "YearRemodAdd",
    "OverallQual",
    "OverallCond",
    "GarageCars",
    "GarageArea",
    "FullBath",
    "HalfBath",
    "BedroomAbvGr",
    "TotRmsAbvGrd",
    "Fireplaces",
}

FEATURE_GROUP_BLUEPRINT = [
    (
        "Ubicación y mercado",
        ["MSZoning", "Neighborhood", "LotArea"],
    ),
    (
        "Tamaño y distribución",
        [
            "GrLivArea",
            "TotalBsmtSF",
            "1stFlrSF",
            "2ndFlrSF",
            "FullBath",
            "HalfBath",
            "BedroomAbvGr",
            "TotRmsAbvGrd",
            "Fireplaces",
        ],
    ),
    (
        "Calidad y acabados",
        ["OverallQual", "OverallCond", "KitchenQual", "BsmtQual", "ExterQual"],
    ),
    (
        "Estructura y garage",
        ["GarageCars", "GarageArea", "Foundation"],
    ),
    (
        "Tiempo",
        ["YearBuilt", "YearRemodAdd"],
    ),
]

FEATURE_METADATA: dict[str, dict[str, str]] = {
    "MSZoning": {
        "label": "Tipo de zonificación municipal",
        "help": "Define el tipo de uso permitido para el lote (residencial, comercial, etc.).",
    },
    "Neighborhood": {
        "label": "Barrio o zona",
        "help": "Ubicación general de la vivienda dentro de la ciudad.",
    },
    "LotArea": {
        "label": "Tamaño total del lote (ft²)",
        "help": "Superficie total del terreno donde está construida la vivienda.",
    },
    "LotFrontage": {
        "label": "Frente del lote (pies lineales)",
        "help": "Longitud del frente del lote que da a la calle.",
    },
    "YearBuilt": {
        "label": "Año de construcción",
        "help": "Año en que se construyó originalmente la vivienda.",
    },
    "YearRemodAdd": {
        "label": "Año de última remodelación",
        "help": "Año de la remodelación o renovación más reciente.",
    },
    "OverallQual": {
        "label": "Calidad general de materiales y acabados",
        "help": "Puntaje de 1 (muy básica) a 10 (lujo) de materiales y acabados.",
    },
    "OverallCond": {
        "label": "Estado general de conservación",
        "help": "Nivel general de mantenimiento y desgaste de la vivienda.",
    },
    "GrLivArea": {
        "label": "Área habitable sobre nivel del suelo (ft²)",
        "help": "Área útil interior en pisos principales, sin contar sótano.",
    },
    "1stFlrSF": {
        "label": "Área del primer piso (ft²)",
        "help": "Superficie del primer piso en pies cuadrados.",
    },
    "2ndFlrSF": {
        "label": "Área del segundo piso (ft²)",
        "help": "Superficie del segundo piso en pies cuadrados.",
    },
    "TotalBsmtSF": {
        "label": "Área total del sótano (ft²)",
        "help": "Superficie completa del sótano, terminado o no.",
    },
    "BsmtFinSF1": {
        "label": "Área de sótano terminada (ft²)",
        "help": "Parte del sótano que ya tiene acabado utilizable.",
    },
    "BsmtUnfSF": {
        "label": "Área de sótano sin terminar (ft²)",
        "help": "Parte del sótano en obra gris o sin acabados.",
    },
    "FullBath": {
        "label": "Baños completos",
        "help": "Cantidad de baños completos (lavamanos, sanitario y ducha/bañera).",
    },
    "HalfBath": {
        "label": "Medios baños",
        "help": "Cantidad de baños con sanitario y lavamanos.",
    },
    "BedroomAbvGr": {
        "label": "Dormitorios sobre nivel del suelo",
        "help": "Número de dormitorios en pisos principales.",
    },
    "KitchenQual": {
        "label": "Calidad de cocina",
        "help": "Calidad percibida de acabados y equipamiento de cocina.",
    },
    "TotRmsAbvGrd": {
        "label": "Total de habitaciones sobre nivel del suelo",
        "help": "Cantidad total de cuartos habitables, excluyendo baños.",
    },
    "GarageCars": {
        "label": "Capacidad de autos en garage",
        "help": "Número aproximado de autos que caben en el garage.",
    },
    "GarageArea": {
        "label": "Área de garage (ft²)",
        "help": "Superficie del garage en pies cuadrados.",
    },
    "GarageYrBlt": {
        "label": "Año de construcción del garage",
        "help": "Año en que se construyó el garage.",
    },
    "GarageFinish": {
        "label": "Nivel de acabado del garage",
        "help": "Indica si el garage está terminado, semi terminado o sin terminar.",
    },
    "MasVnrArea": {
        "label": "Área de revestimiento de mampostería (ft²)",
        "help": "Superficie de revestimiento decorativo exterior en mampostería.",
    },
    "MasVnrType": {
        "label": "Tipo de revestimiento exterior",
        "help": "Material principal del revestimiento decorativo de fachada.",
    },
    "OpenPorchSF": {
        "label": "Área de porche abierto (ft²)",
        "help": "Superficie de porche sin cerramiento.",
    },
    "WoodDeckSF": {
        "label": "Área de terraza de madera (ft²)",
        "help": "Superficie de deck o terraza de madera.",
    },
    "Fireplaces": {
        "label": "Cantidad de chimeneas",
        "help": "Número de chimeneas en la vivienda.",
    },
    "BsmtQual": {
        "label": "Calidad del sótano",
        "help": "Calidad general percibida del sótano.",
    },
    "SaleCondition": {
        "label": "Condición de venta",
        "help": "Contexto de la venta, por ejemplo normal o urgente.",
    },
    "ExterQual": {
        "label": "Calidad del exterior",
        "help": "Calidad de los materiales y acabados exteriores.",
    },
    "Foundation": {
        "label": "Tipo de cimientos",
        "help": "Sistema estructural de base usado en la vivienda.",
    },
}

CATEGORICAL_OPTION_LABELS_BY_FEATURE: dict[str, dict[str, str]] = {
    "ExterQual": {
        "Ex": "Excelente",
        "Gd": "Buena",
        "TA": "Promedio",
        "Fa": "Regular",
        "Po": "Mala",
        "Missing": "Sin dato",
    },
    "KitchenQual": {
        "Ex": "Excelente",
        "Gd": "Buena",
        "TA": "Promedio",
        "Fa": "Regular",
        "Po": "Mala",
        "Missing": "Sin dato",
    },
    "BsmtQual": {
        "Ex": "Excelente",
        "Gd": "Buena",
        "TA": "Promedio",
        "Fa": "Regular",
        "Po": "Mala",
        "NoBasement": "Sin sótano",
        "Missing": "Sin dato",
    },
    "GarageFinish": {
        "Fin": "Terminado",
        "RFn": "Semi terminado",
        "Unf": "Sin terminar",
        "NoGarage": "Sin garage",
        "Missing": "Sin dato",
    },
    "MasVnrType": {
        "BrkFace": "Ladrillo (frente)",
        "BrkCmn": "Ladrillo común",
        "Stone": "Piedra",
        "None": "Sin revestimiento",
        "NoMasonry": "Sin mampostería",
        "Missing": "Sin dato",
    },
    "SaleCondition": {
        "Normal": "Venta normal",
        "Abnorml": "Venta atípica",
        "AdjLand": "Ajuste por terreno",
        "Alloca": "Asignación entre propiedades",
        "Family": "Venta entre familiares",
        "Partial": "Venta parcial",
        "Missing": "Sin dato",
    },
    "Foundation": {
        "BrkTil": "Ladrillo y baldosa",
        "CBlock": "Bloque de concreto",
        "PConc": "Concreto reforzado",
        "Slab": "Losa",
        "Stone": "Piedra",
        "Wood": "Madera",
        "Missing": "Sin dato",
    },
    "MSZoning": {
        "A": "Agrícola",
        "C": "Comercial",
        "FV": "Residencial flotante",
        "I": "Industrial",
        "RH": "Residencial alta densidad",
        "RL": "Residencial baja densidad",
        "RM": "Residencial media densidad",
        "Missing": "Sin dato",
    },
}
