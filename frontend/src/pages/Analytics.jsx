import { useEffect, useState } from "react";
import { Bar, Line } from "react-chartjs-2";
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  BarElement,
  LineElement,
  PointElement,
  Title,
  Tooltip,
  Legend,
} from "chart.js";
import { fetchAnalytics } from "../api.js";

ChartJS.register(
  CategoryScale,
  LinearScale,
  BarElement,
  LineElement,
  PointElement,
  Title,
  Tooltip,
  Legend
);

export default function Analytics() {
  const [data, setData] = useState(null);
  const [error, setError] = useState(null);

  useEffect(() => {
    fetchAnalytics()
      .then(setData)
      .catch((err) => setError(err.message));
  }, []);

  if (error) {
    return (
      <div className="page">
        <div className="card" style={{ color: "#dc2626" }}>
          {error}
        </div>
      </div>
    );
  }

  if (!data) {
    return (
      <div className="page">
        <div className="card">Loading analytics…</div>
      </div>
    );
  }

  const vehicleLabels = Object.keys(data.vehicle_usage);
  const vehicleCounts = Object.values(data.vehicle_usage);

  const trendLabels = data.daily_trend.map((d) => d.date);
  const trendValues = data.daily_trend.map((d) => d.avg_delivery_time);

  return (
    <div className="page">
      <div className="card">
        <h2>Analytics Dashboard</h2>
        <div className="stats-grid">
          <div className="card">
            <div className="value">{data.total_predictions}</div>
            <div>Total Predictions</div>
          </div>
          <div className="card">
            <div className="value">{data.avg_delivery_time} min</div>
            <div>Average Delivery Time</div>
          </div>
          <div className="card">
            <div className="value">{data.avg_distance} km</div>
            <div>Average Distance</div>
          </div>
          <div className="card">
            <div className="value">{data.most_common_traffic ?? "—"}</div>
            <div>Most Common Traffic Level</div>
          </div>
        </div>
      </div>

      {vehicleLabels.length > 0 && (
        <div className="card">
          <h3>Vehicle Usage</h3>
          <Bar
            data={{
              labels: vehicleLabels,
              datasets: [
                {
                  label: "Orders",
                  data: vehicleCounts,
                  backgroundColor: "#22c55e",
                },
              ],
            }}
            options={{ responsive: true, plugins: { legend: { display: false } } }}
          />
        </div>
      )}

      {trendLabels.length > 0 && (
        <div className="card">
          <h3>Average Delivery Time Trend</h3>
          <Line
            data={{
              labels: trendLabels,
              datasets: [
                {
                  label: "Avg delivery time (min)",
                  data: trendValues,
                  borderColor: "#3b82f6",
                  backgroundColor: "rgba(59, 130, 246, 0.2)",
                  tension: 0.3,
                },
              ],
            }}
            options={{ responsive: true }}
          />
        </div>
      )}
    </div>
  );
}
