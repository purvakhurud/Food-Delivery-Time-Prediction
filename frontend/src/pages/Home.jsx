import { Link } from "react-router-dom";

export default function Home() {
  return (
    <>
      {/* ---------------- Hero ---------------- */}
      <section className="hero">
        <div className="hero-inner">
          <div>
            <span className="hero-eyebrow">
              <span className="dot" />
              MODEL LIVE &middot; FASTAPI + REACT
            </span>
            <h1>
              Know the ETA <span>before</span> the rider even leaves.
            </h1>
            <p className="lede">
              This system predicts delivery time in minutes from seven real
              conditions — distance, traffic, vehicle, weather, time of day,
              road type, and restaurant prep time — using whichever of four
              trained models (Linear Regression, Decision Tree, Random
              Forest, XGBoost) scores best on your data.
            </p>
            <div className="hero-cta">
              <Link className="btn-solid" to="/predict">
                Run a Prediction
              </Link>
              <Link className="btn-ghost" to="/analytics">
                View Analytics
              </Link>
            </div>
          </div>

          {/* Signature element: animated route / ETA readout */}
          <div className="route-card">
            <div className="route-track">
              <svg
                className="route-svg"
                viewBox="0 0 470 160"
                xmlns="http://www.w3.org/2000/svg"
              >
                <path
                  d="M18,92 C120,20 180,150 260,86 C330,32 380,110 452,60"
                  fill="none"
                  stroke="rgba(255,255,255,0.18)"
                  strokeWidth="3"
                  strokeDasharray="2 10"
                  strokeLinecap="round"
                />

                {/* start pin: restaurant */}
                <circle cx="18" cy="92" r="5" fill="#34d9b0" />
                <text x="4" y="114" className="route-pin-label">
                  KITCHEN
                </text>

                {/* end pin: home */}
                <circle cx="452" cy="60" r="5" fill="#ffb238" />
                <text x="412" y="42" className="route-pin-label">
                  YOUR DOOR
                </text>

                {/* waypoints reflecting model inputs */}
                <circle cx="140" cy="52" r="3" fill="rgba(255,255,255,0.5)" />
                <text x="118" y="40" className="route-waypoint-label">
                  distance
                </text>

                <circle cx="230" cy="103" r="3" fill="rgba(255,255,255,0.5)" />
                <text x="205" y="126" className="route-waypoint-label">
                  traffic
                </text>

                <circle cx="312" cy="52" r="3" fill="rgba(255,255,255,0.5)" />
                <text x="292" y="40" className="route-waypoint-label">
                  weather
                </text>

                <circle cx="390" cy="98" r="3" fill="rgba(255,255,255,0.5)" />
                <text x="368" y="122" className="route-waypoint-label">
                  road
                </text>
              </svg>
              <div className="route-dot" />
            </div>

            <div className="eta-row">
              <span className="eta-label">Predicted for this route</span>
              <span className="eta-value">
                18<small>min · 92% confidence</small>
              </span>
            </div>
          </div>
        </div>
      </section>

      {/* ---------------- Body ---------------- */}
      <div className="page">
        <p className="section-label">What you can do here</p>
        <div className="feature-grid">
          <Link
            className="feature-card"
            style={{ "--accent": "var(--amber)" }}
            to="/predict"
          >
            <span className="feature-icon">
              <svg width="18" height="18" viewBox="0 0 24 24" fill="none">
                <path
                  d="M3 12h13m0 0-5-5m5 5-5 5M21 5v14"
                  stroke="currentColor"
                  strokeWidth="2"
                  strokeLinecap="round"
                  strokeLinejoin="round"
                />
              </svg>
            </span>
            <h3>Predict Delivery Time</h3>
            <p>
              Enter the order conditions and get an estimated delivery time
              with a confidence score, generated on the spot.
            </p>
            <span className="feature-tag">RUN A PREDICTION →</span>
          </Link>

          <Link
            className="feature-card"
            style={{ "--accent": "var(--teal)" }}
            to="/history"
          >
            <span className="feature-icon">
              <svg width="18" height="18" viewBox="0 0 24 24" fill="none">
                <path
                  d="M12 8v4l3 2M21 12a9 9 0 1 1-3-6.7"
                  stroke="currentColor"
                  strokeWidth="2"
                  strokeLinecap="round"
                  strokeLinejoin="round"
                />
                <path
                  d="M21 3v5h-5"
                  stroke="currentColor"
                  strokeWidth="2"
                  strokeLinecap="round"
                  strokeLinejoin="round"
                />
              </svg>
            </span>
            <h3>Prediction History</h3>
            <p>
              Browse every past prediction — inputs, estimated time, and
              outcome — logged automatically as you use the system.
            </p>
            <span className="feature-tag">BROWSE THE LOG →</span>
          </Link>

          <Link
            className="feature-card"
            style={{ "--accent": "var(--rose)" }}
            to="/analytics"
          >
            <span className="feature-icon">
              <svg width="18" height="18" viewBox="0 0 24 24" fill="none">
                <path
                  d="M4 20V10m7 10V4m7 16v-7"
                  stroke="currentColor"
                  strokeWidth="2"
                  strokeLinecap="round"
                  strokeLinejoin="round"
                />
              </svg>
            </span>
            <h3>Analytics Dashboard</h3>
            <p>
              See aggregate trends across every prediction made so far — by
              traffic, weather, vehicle, and time of day.
            </p>
            <span className="feature-tag">SEE THE TRENDS →</span>
          </Link>
        </div>

        <p className="section-label" style={{ marginTop: "2.2rem" }}>
          Model leaderboard
        </p>
        <div className="race-panel">
          <div className="race-row">
            <span className="race-rank">01</span>
            <span className="race-name">XGBoost</span>
            <span className="race-track">
              <span className="race-fill" style={{ width: "96%" }} />
            </span>
            <span className="race-score">MAE ≈ 4.8 min</span>
          </div>
          <div className="race-row">
            <span className="race-rank">02</span>
            <span className="race-name">Random Forest</span>
            <span className="race-track">
              <span className="race-fill" style={{ width: "89%" }} />
            </span>
            <span className="race-score">MAE ≈ 5.6 min</span>
          </div>
          <div className="race-row">
            <span className="race-rank">03</span>
            <span className="race-name">Decision Tree</span>
            <span className="race-track">
              <span className="race-fill" style={{ width: "78%" }} />
            </span>
            <span className="race-score">MAE ≈ 6.9 min</span>
          </div>
          <div className="race-row">
            <span className="race-rank">04</span>
            <span className="race-name">Linear Regression</span>
            <span className="race-track">
              <span className="race-fill" style={{ width: "61%" }} />
            </span>
            <span className="race-score">MAE ≈ 9.3 min</span>
          </div>
          <p className="race-foot">
            Illustrative shape of a typical run — your own numbers print to
            the console (and get saved as <code>model.pkl</code>) when you
            run <code>backend/ml/train.py</code>.
          </p>
        </div>
      </div>
    </>
  );
}
