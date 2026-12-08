"""Shared modelling functions extracted from the original notebooks.
ChatGPT assisted with modularisation and explicit hyperparameter-grid passing.
The original modelling calculations are retained.
"""

import numpy as np
import pandas as pd
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error
from sklearn.model_selection import ParameterGrid
from pathlib import Path

# Anchor paths to this module rather than a machine-specific directory.
ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
FIGURES = ROOT / "figures"
TABLES = ROOT / "tables"


def chronological_split(data):
    train = data[data["Target_Date"] < "2019-01-01"].copy()

    validation = data[
        (data["Target_Date"] >= "2019-01-01") &
        (data["Target_Date"] < "2022-01-01")
    ].copy()

    test = data[
        data["Target_Date"] >= "2022-01-01"
    ].copy()

    return train, validation, test


def evaluate_persistence(data, target, current_value):
    actual = data[target]
    predicted = data[current_value]

    mae = mean_absolute_error(actual, predicted)
    rmse = np.sqrt(mean_squared_error(actual, predicted))

    return mae, rmse


def evaluate_12m_persistence(data, target, current):
    actual = data[target]
    predicted = data[current]

    mae = mean_absolute_error(actual, predicted)
    rmse = np.sqrt(mean_squared_error(actual, predicted))

    return mae, rmse


def evaluate_ols_12m(train, validation, predictors, target):

    features = predictors + ["Country"]

    # Prepare explanatory variables
    X_train = pd.get_dummies(
        train[features],
        columns=["Country"],
        drop_first=True,
        dtype=int
    )

    X_val = pd.get_dummies(
        validation[features],
        columns=["Country"],
        drop_first=True,
        dtype=int
    )

    X_val = X_val.reindex(
        columns=X_train.columns,
        fill_value=0
    )

    # Targets
    y_train = train[target]
    y_val = validation[target]

    # Train OLS
    model = LinearRegression()
    model.fit(X_train, y_train)

    # Predict validation outcomes
    predictions = model.predict(X_val)

    # Evaluate
    mae = mean_absolute_error(y_val, predictions)
    rmse = np.sqrt(mean_squared_error(y_val, predictions))

    return model, mae, rmse


def tune_gb_12m(train, validation, predictors, target, param_grid_12m):

    features = predictors + ["Country"]

    # Create explanatory variables
    X_train = pd.get_dummies(
        train[features],
        columns=["Country"],
        drop_first=True,
        dtype=int
    )

    X_val = pd.get_dummies(
        validation[features],
        columns=["Country"],
        drop_first=True,
        dtype=int
    )

    X_val = X_val.reindex(
        columns=X_train.columns,
        fill_value=0
    )

    y_train = train[target]
    y_val = validation[target]

    results = []

    for params in ParameterGrid(param_grid_12m):

        model = GradientBoostingRegressor(
            **params,
            random_state=42
        )

        model.fit(X_train, y_train)

        predictions = model.predict(X_val)

        results.append({
            **params,
            "MAE": mean_absolute_error(
                y_val, predictions
            ),
            "RMSE": np.sqrt(
                mean_squared_error(y_val, predictions)
            )
        })

    return pd.DataFrame(results).sort_values("MAE")


def prepare_predictions(data, target, persistence, ols, gb,
                        horizon, variable):

    return pd.DataFrame({
        "Target_Date": data["Target_Date"].to_numpy(),
        "Country": data["Country"].to_numpy(),
        "Actual": data[target].to_numpy(),
        "Persistence": np.asarray(persistence),
        "OLS": np.asarray(ols),
        "Gradient Boosting": np.asarray(gb),
        "Horizon": horizon,
        "Variable": variable
    })
