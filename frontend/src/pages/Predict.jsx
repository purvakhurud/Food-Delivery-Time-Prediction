import { useState } from "react";
import PredictionForm from "../components/PredictionForm.jsx";
import { submitPrediction } from "../api.js";

export default function Predict() {
  const [result, setResult] = useState(null);
  const [error, setError] = useState(null);
  const [loading, setLoading] = useState(false);

  async function handleSubmit(form) {
    setLoading(true);
    setError(null);
    setResult(null);
    try {
      const data = await submitPrediction(form);
      setResult(data);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="page">
      <div className="card">
        <h2>Predict Delivery Time</h2>
        <PredictionForm onSubmit={handleSubmit} loading={loading} />
      </div>

      {error && (
        <div className="card" style={{ color: "#dc2626" }}>
          {error} — make sure the backend is running and model.pkl has been
          trained (see README).
        </div>
      )}

      {result && (
        <div className="card">
          <h3>Prediction</h3>
          <div className="result-box">
            <div className="result-stat">
              <div className="value">{result.predicted_time_min} min</div>
              <div>Estimated Time</div>
            </div>
            <div className="result-stat">
              <div className="value">{result.confidence}%</div>
              <div>Confidence</div>
            </div>
            <div className="result-stat">
              <div className="value">{result.status}</div>
              <div>Status</div>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
