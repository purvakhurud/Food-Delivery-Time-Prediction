"""
Generates a synthetic food-delivery dataset based on realistic rules, since no
real dataset is required for this project.

Run:
    python generate_dataset.py

Writes: ../../dataset/delivery_data.csv  (~15,000 rows)
"""
import os
import numpy as np
import pandas as pd

np.random.seed(42)

N_ROWS = 15000

CITIES = ["Mumbai", "Pune", "Delhi", "Bengaluru", "Hyderabad", "Chennai", "Kolkata"]
TRAFFIC_LEVELS = ["Low", "Medium", "High", "Very High"]
VEHICLES = ["Bike", "Scooter", "Car", "Bicycle"]
WEATHERS = ["Sunny", "Cloudy", "Rain", "Storm"]
TIMES_OF_DAY = ["Morning", "Afternoon", "Evening", "Night"]
ROAD_TYPES = ["Highway", "City", "Village"]
PREP_TIMES = [5, 10, 15, 20, 30]

# --- multipliers / additive effects used to build a semi-realistic target ---
TRAFFIC_FACTOR = {"Low": 1.0, "Medium": 1.2, "High": 1.5, "Very High": 1.9}
VEHICLE_SPEED_KMPH = {"Bike": 32, "Scooter": 28, "Car": 35, "Bicycle": 15}
WEATHER_FACTOR = {"Sunny": 1.0, "Cloudy": 1.05, "Rain": 1.3, "Storm": 1.6}
TIME_FACTOR = {"Morning": 1.0, "Afternoon": 1.05, "Evening": 1.25, "Night": 0.95}
ROAD_FACTOR = {"Highway": 0.85, "City": 1.15, "Village": 1.05}


def generate_row():
    pickup_city = np.random.choice(CITIES)
    delivery_city = np.random.choice(CITIES)

    distance_km = np.round(np.random.choice(
        [2, 5, 8, 15, 20], p=[0.15, 0.3, 0.3, 0.15, 0.1]
    ) + np.random.uniform(-1, 1.5), 2)
    distance_km = max(distance_km, 0.5)

    traffic = np.random.choice(TRAFFIC_LEVELS, p=[0.25, 0.35, 0.28, 0.12])
    vehicle = np.random.choice(VEHICLES, p=[0.4, 0.3, 0.2, 0.1])
    weather = np.random.choice(WEATHERS, p=[0.5, 0.25, 0.18, 0.07])
    time_of_day = np.random.choice(TIMES_OF_DAY, p=[0.2, 0.25, 0.35, 0.2])
    is_weekend = np.random.choice([0, 1], p=[0.71, 0.29])
    road_type = np.random.choice(ROAD_TYPES, p=[0.2, 0.6, 0.2])
    prep_time = np.random.choice(PREP_TIMES, p=[0.2, 0.3, 0.25, 0.15, 0.1])

    base_speed = VEHICLE_SPEED_KMPH[vehicle]
    travel_time_min = (distance_km / base_speed) * 60

    travel_time_min *= TRAFFIC_FACTOR[traffic]
    travel_time_min *= WEATHER_FACTOR[weather]
    travel_time_min *= TIME_FACTOR[time_of_day]
    travel_time_min *= ROAD_FACTOR[road_type]

    weekend_bump = 1.08 if is_weekend else 1.0
    travel_time_min *= weekend_bump

    noise = np.random.normal(0, 3.5)
    total_time = prep_time + travel_time_min + noise
    total_time = max(total_time, prep_time + 2)  # sanity floor

    return {
        "pickup_city": pickup_city,
        "delivery_city": delivery_city,
        "distance_km": distance_km,
        "traffic": traffic,
        "vehicle": vehicle,
        "weather": weather,
        "time_of_day": time_of_day,
        "is_weekend": is_weekend,
        "road_type": road_type,
        "prep_time_min": prep_time,
        "delivery_time_min": round(total_time, 1),
    }


def main():
    rows = [generate_row() for _ in range(N_ROWS)]
    df = pd.DataFrame(rows)

    out_dir = os.path.join(os.path.dirname(__file__), "..", "..", "dataset")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "delivery_data.csv")
    df.to_csv(out_path, index=False)
    print(f"Wrote {len(df)} rows to {os.path.abspath(out_path)}")
    print(df.head())


if __name__ == "__main__":
    main()
