import { useEffect, useState } from "react";
import { fetchHistory } from "../api.js";

export default function History() {
  const [rows, setRows] = useState([]);
  const [error, setError] = useState(null);

  useEffect(() => {
    fetchHistory(50)
      .then(setRows)
      .catch((err) => setError(err.message));
  }, []);

  return (
    <div className="page">
      <div className="card">
        <h2>Prediction History</h2>
        {error && <p style={{ color: "#dc2626" }}>{error}</p>}
        {!error && rows.length === 0 && <p>No predictions yet.</p>}
        {rows.length > 0 && (
          <table>
            <thead>
              <tr>
                <th>Route</th>
                <th>Distance</th>
                <th>Traffic</th>
                <th>Vehicle</th>
                <th>Weather</th>
                <th>Predicted</th>
                <th>Status</th>
                <th>When</th>
              </tr>
            </thead>
            <tbody>
              {rows.map((r) => (
                <tr key={r.id}>
                  <td>
                    {r.pickup_city} → {r.delivery_city}
                  </td>
                  <td>{r.distance_km} km</td>
                  <td>{r.traffic}</td>
                  <td>{r.vehicle}</td>
                  <td>{r.weather}</td>
                  <td>{r.predicted_time_min} min</td>
                  <td>{r.status}</td>
                  <td>{new Date(r.created_at).toLocaleString()}</td>
                </tr>
              ))}
            </tbody>
          </table>
        )}
      </div>
    </div>
  );
}
