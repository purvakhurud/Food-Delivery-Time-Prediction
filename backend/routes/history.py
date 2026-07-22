from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from sqlalchemy import desc

from database import get_db
from models import Prediction
from schemas import PredictionHistoryItem

router = APIRouter(prefix="/api", tags=["history"])


@router.get("/history", response_model=list[PredictionHistoryItem])
def get_history(
    limit: int = Query(50, ge=1, le=500),
    db: Session = Depends(get_db),
):
    records = (
        db.query(Prediction)
        .order_by(desc(Prediction.created_at))
        .limit(limit)
        .all()
    )
    return [
        PredictionHistoryItem(
            id=r.id,
            pickup_city=r.pickup_city,
            delivery_city=r.delivery_city,
            distance_km=r.distance_km,
            traffic=r.traffic,
            vehicle=r.vehicle,
            weather=r.weather,
            time_of_day=r.time_of_day,
            is_weekend=bool(r.is_weekend),
            road_type=r.road_type,
            prep_time_min=r.prep_time_min,
            predicted_time_min=r.predicted_time_min,
            confidence=r.confidence,
            status=r.status,
            created_at=r.created_at,
        )
        for r in records
    ]
