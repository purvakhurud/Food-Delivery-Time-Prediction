import { NavLink } from "react-router-dom";

export default function Navbar() {
  return (
    <nav className="navbar">
      <NavLink to="/" end className={({ isActive }) => (isActive ? "active" : "")}>
        Home
      </NavLink>
      <NavLink to="/predict" className={({ isActive }) => (isActive ? "active" : "")}>
        Predict Delivery Time
      </NavLink>
      <NavLink to="/history" className={({ isActive }) => (isActive ? "active" : "")}>
        Prediction History
      </NavLink>
      <NavLink to="/analytics" className={({ isActive }) => (isActive ? "active" : "")}>
        Analytics Dashboard
      </NavLink>
    </nav>
  );
}
