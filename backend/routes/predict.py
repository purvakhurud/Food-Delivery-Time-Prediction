from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from models import Prediction
from schemas import PredictionRequest, PredictionResponse
from ml.predict import predict_delivery_time

router = APIRouter(prefix="/api", tags=["predict"])


def _status_from_time(predicted_min: float, prep_time_min: float) -> str:
    # simple heuristic: "On Time" unless it's a notably long haul
    return "Delayed" if predicted_min > (prep_time_min + 45) else "On Time"


@router.post("/predict", response_model=PredictionResponse)
def create_prediction(payload: PredictionRequest, db: Session = Depends(get_db)):
    try:
        result = predict_delivery_time(payload.model_dump())
    except FileNotFoundError as e:
        raise HTTPException(status_code=503, detail=str(e))

    status = _status_from_time(result["predicted_time_min"], payload.prep_time_min)

    record = Prediction(
        pickup_city=payload.pickup_city,
        delivery_city=payload.delivery_city,
        distance_km=payload.distance_km,
        traffic=payload.traffic,
        vehicle=payload.vehicle,
        weather=payload.weather,
        time_of_day=payload.time_of_day,
        is_weekend=int(payload.is_weekend),
        road_type=payload.road_type,
        prep_time_min=payload.prep_time_min,
        predicted_time_min=result["predicted_time_min"],
        confidence=result["confidence"],
        status=status,
    )
    db.add(record)
    db.commit()
    db.refresh(record)

    return PredictionResponse(
        id=record.id,
        predicted_time_min=record.predicted_time_min,
        confidence=record.confidence,
        status=record.status,
        created_at=record.created_at,
    )
