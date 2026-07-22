"""
Trains Linear Regression, Decision Tree, Random Forest, and XGBoost regressors
on the synthetic delivery dataset, compares them on MAE / RMSE / R^2, and
saves the best-performing model (+ preprocessing pipeline) to model.pkl.

Run:
    python generate_dataset.py   # if you haven't already
    python train.py
"""
import os
import joblib
import numpy as np
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

from xgboost import XGBRegressor

CATEGORICAL_FEATURES = ["traffic", "vehicle", "weather", "time_of_day", "road_type"]
NUMERIC_FEATURES = ["distance_km", "is_weekend", "prep_time_min"]
TARGET = "delivery_time_min"

HERE = os.path.dirname(__file__)
DATASET_PATH = os.path.join(HERE, "..", "..", "dataset", "delivery_data.csv")
MODEL_PATH = os.path.join(HERE, "model.pkl")


def build_preprocessor():
    return ColumnTransformer(
        transformers=[
            ("cat", OneHotEncoder(handle_unknown="ignore"), CATEGORICAL_FEATURES),
            ("num", StandardScaler(), NUMERIC_FEATURES),
        ]
    )


def evaluate(model_name, y_true, y_pred):
    mae = mean_absolute_error(y_true, y_pred)
    rmse = np.sqrt(mean_squared_error(y_true, y_pred))
    r2 = r2_score(y_true, y_pred)
    return {"model": model_name, "MAE": mae, "RMSE": rmse, "R2": r2}


def main():
    if not os.path.exists(DATASET_PATH):
        raise FileNotFoundError(
            f"Dataset not found at {DATASET_PATH}. Run generate_dataset.py first."
        )

    df = pd.read_csv(DATASET_PATH)
    X = df[CATEGORICAL_FEATURES + NUMERIC_FEATURES]
    y = df[TARGET]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    candidates = {
        "Linear Regression": LinearRegression(),
        "Decision Tree": DecisionTreeRegressor(max_depth=8, random_state=42),
        "Random Forest": RandomForestRegressor(
            n_estimators=200, max_depth=12, random_state=42, n_jobs=-1
        ),
        "XGBoost": XGBRegressor(
            n_estimators=300,
            max_depth=6,
            learning_rate=0.05,
            random_state=42,
            n_jobs=-1,
        ),
    }

    results = []
    fitted_pipelines = {}

    for name, model in candidates.items():
        pipeline = Pipeline(steps=[
            ("preprocess", build_preprocessor()),
            ("model", model),
        ])
        pipeline.fit(X_train, y_train)
        preds = pipeline.predict(X_test)
        results.append(evaluate(name, y_test, preds))
        fitted_pipelines[name] = pipeline

    results_df = pd.DataFrame(results).sort_values("MAE")
    print("\nModel comparison (sorted by MAE, lower is better):\n")
    print(results_df.to_string(index=False))

    best_name = results_df.iloc[0]["model"]
    best_pipeline = fitted_pipelines[best_name]

    joblib.dump(
        {
            "pipeline": best_pipeline,
            "model_name": best_name,
            "metrics": results_df.set_index("model").to_dict(orient="index"),
            "categorical_features": CATEGORICAL_FEATURES,
            "numeric_features": NUMERIC_FEATURES,
        },
        MODEL_PATH,
    )
    print(f"\nBest model: {best_name} -- saved to {os.path.abspath(MODEL_PATH)}")


if __name__ == "__main__":
    main()
