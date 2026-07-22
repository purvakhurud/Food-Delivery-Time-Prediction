import { useState } from "react";

const TRAFFIC_LEVELS = ["Low", "Medium", "High", "Very High"];
const VEHICLES = ["Bike", "Scooter", "Car", "Bicycle"];
const WEATHERS = ["Sunny", "Cloudy", "Rain", "Storm"];
const TIMES_OF_DAY = ["Morning", "Afternoon", "Evening", "Night"];
const ROAD_TYPES = ["Highway", "City", "Village"];
const PREP_TIMES = [5, 10, 15, 20, 30];

const initialState = {
  pickup_city: "",
  delivery_city: "",
  distance_km: 5,
  traffic: "Medium",
  vehicle: "Bike",
  weather: "Sunny",
  time_of_day: "Evening",
  is_weekend: false,
  road_type: "City",
  prep_time_min: 15,
};

export default function PredictionForm({ onSubmit, loading }) {
  const [form, setForm] = useState(initialState);

  function update(field, value) {
    setForm((prev) => ({ ...prev, [field]: value }));
  }

  function handleSubmit(e) {
    e.preventDefault();
    onSubmit(form);
  }

  return (
    <form onSubmit={handleSubmit} className="form-grid">
      <div>
        <label>Pickup City</label>
        <input
          value={form.pickup_city}
          onChange={(e) => update("pickup_city", e.target.value)}
          placeholder="e.g. Pune"
          required
        />
      </div>

      <div>
        <label>Delivery City</label>
        <input
          value={form.delivery_city}
          onChange={(e) => update("delivery_city", e.target.value)}
          placeholder="e.g. Mumbai"
          required
        />
      </div>

      <div>
        <label>Distance (km)</label>
        <input
          type="number"
          min="0.5"
          step="0.5"
          value={form.distance_km}
          onChange={(e) => update("distance_km", parseFloat(e.target.value))}
          required
        />
      </div>

      <div>
        <label>Traffic Level</label>
        <select value={form.traffic} onChange={(e) => update("traffic", e.target.value)}>
          {TRAFFIC_LEVELS.map((t) => (
            <option key={t}>{t}</option>
          ))}
        </select>
      </div>

      <div>
        <label>Vehicle Type</label>
        <select value={form.vehicle} onChange={(e) => update("vehicle", e.target.value)}>
          {VEHICLES.map((v) => (
            <option key={v}>{v}</option>
          ))}
        </select>
      </div>

      <div>
        <label>Weather</label>
        <select value={form.weather} onChange={(e) => update("weather", e.target.value)}>
          {WEATHERS.map((w) => (
            <option key={w}>{w}</option>
          ))}
        </select>
      </div>

      <div>
        <label>Time of Day</label>
        <select
          value={form.time_of_day}
          onChange={(e) => update("time_of_day", e.target.value)}
        >
          {TIMES_OF_DAY.map((t) => (
            <option key={t}>{t}</option>
          ))}
        </select>
      </div>

      <div>
        <label>Road Type</label>
        <select value={form.road_type} onChange={(e) => update("road_type", e.target.value)}>
          {ROAD_TYPES.map((r) => (
            <option key={r}>{r}</option>
          ))}
        </select>
      </div>

      <div>
        <label>Restaurant Prep Time (min)</label>
        <select
          value={form.prep_time_min}
          onChange={(e) => update("prep_time_min", parseInt(e.target.value, 10))}
        >
          {PREP_TIMES.map((p) => (
            <option key={p} value={p}>
              {p} mins
            </option>
          ))}
        </select>
      </div>

      <div>
        <label>Day Type</label>
        <select
          value={form.is_weekend ? "weekend" : "weekday"}
          onChange={(e) => update("is_weekend", e.target.value === "weekend")}
        >
          <option value="weekday">Weekday</option>
          <option value="weekend">Weekend</option>
        </select>
      </div>

      <div style={{ gridColumn: "1 / -1" }}>
        <button className="primary" type="submit" disabled={loading}>
          {loading ? "Predicting..." : "Predict Delivery Time"}
        </button>
      </div>
    </form>
  );
}
