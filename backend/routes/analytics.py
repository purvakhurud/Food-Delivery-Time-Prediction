from collections import Counter
from datetime import datetime

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func

from database import get_db
from models import Prediction
from schemas import AnalyticsResponse

router = APIRouter(prefix="/api", tags=["analytics"])


@router.get("/analytics", response_model=AnalyticsResponse)
def get_analytics(db: Session = Depends(get_db)):
    records = db.query(Prediction).all()

    if not records:
        return AnalyticsResponse(
            total_predictions=0,
            avg_delivery_time=0,
            avg_distance=0,
            most_common_traffic=None,
            vehicle_usage={},
            daily_trend=[],
        )

    total = len(records)
    avg_time = sum(r.predicted_time_min for r in records) / total
    avg_distance = sum(r.distance_km for r in records) / total

    traffic_counts = Counter(r.traffic for r in records)
    most_common_traffic = traffic_counts.most_common(1)[0][0]

    vehicle_usage = dict(Counter(r.vehicle for r in records))

    # group avg predicted time by day for a simple trend line
    trend_map: dict[str, list[float]] = {}
    for r in records:
        day_key = r.created_at.strftime("%Y-%m-%d") if r.created_at else "unknown"
        trend_map.setdefault(day_key, []).append(r.predicted_time_min)

    daily_trend = [
        {"date": day, "avg_delivery_time": round(sum(vals) / len(vals), 1)}
        for day, vals in sorted(trend_map.items())
    ]

    return AnalyticsResponse(
        total_predictions=total,
        avg_delivery_time=round(avg_time, 1),
        avg_distance=round(avg_distance, 2),
        most_common_traffic=most_common_traffic,
        vehicle_usage=vehicle_usage,
        daily_trend=daily_trend,
    )
