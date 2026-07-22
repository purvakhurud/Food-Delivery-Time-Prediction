"""
Loads the trained pipeline (model.pkl) and exposes predict_delivery_time()
for use by the FastAPI route.
"""
import os
import joblib
import pandas as pd

HERE = os.path.dirname(__file__)
MODEL_PATH = os.path.join(HERE, "model.pkl")

_bundle = None


def _load_bundle():
    global _bundle
    if _bundle is None:
        if not os.path.exists(MODEL_PATH):
            raise FileNotFoundError(
                f"model.pkl not found at {MODEL_PATH}. Run generate_dataset.py "
                "and train.py first."
            )
        _bundle = joblib.load(MODEL_PATH)
    return _bundle


def predict_delivery_time(features: dict) -> dict:
    """
    features keys expected:
        distance_km, traffic, vehicle, weather, time_of_day,
        is_weekend (bool/int), road_type, prep_time_min

    Returns: {"predicted_time_min": float, "confidence": float, "model_name": str}
    """
    bundle = _load_bundle()
    pipeline = bundle["pipeline"]
    metrics = bundle["metrics"][bundle["model_name"]]

    row = {
        "traffic": features["traffic"],
        "vehicle": features["vehicle"],
        "weather": features["weather"],
        "time_of_day": features["time_of_day"],
        "road_type": features["road_type"],
        "distance_km": features["distance_km"],
        "is_weekend": int(features["is_weekend"]),
        "prep_time_min": features["prep_time_min"],
    }
    X = pd.DataFrame([row])
    prediction = float(pipeline.predict(X)[0])

    # simple confidence proxy derived from held-out R^2 of the chosen model
    r2 = max(0.0, min(metrics.get("R2", 0.9), 0.99))
    confidence = round(r2 * 100, 1)

    return {
        "predicted_time_min": round(prediction, 1),
        "confidence": confidence,
        "model_name": bundle["model_name"],
    }
