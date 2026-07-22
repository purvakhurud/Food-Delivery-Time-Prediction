from datetime import datetime
from typing import Literal
from pydantic import BaseModel, Field


class PredictionRequest(BaseModel):
    pickup_city: str
    delivery_city: str
    distance_km: float = Field(gt=0, description="Distance in kilometers")
    traffic: Literal["Low", "Medium", "High", "Very High"]
    vehicle: Literal["Bike", "Scooter", "Car", "Bicycle"]
    weather: Literal["Sunny", "Cloudy", "Rain", "Storm"]
    time_of_day: Literal["Morning", "Afternoon", "Evening", "Night"]
    is_weekend: bool
    road_type: Literal["Highway", "City", "Village"]
    prep_time_min: float = Field(ge=0)


class PredictionResponse(BaseModel):
    id: int
    predicted_time_min: float
    confidence: float
    status: str
    created_at: datetime

    class Config:
        from_attributes = True


class PredictionHistoryItem(BaseModel):
    id: int
    pickup_city: str
    delivery_city: str
    distance_km: float
    traffic: str
    vehicle: str
    weather: str
    time_of_day: str
    is_weekend: bool
    road_type: str
    prep_time_min: float
    predicted_time_min: float
    confidence: float | None
    status: str | None
    created_at: datetime

    class Config:
        from_attributes = True


class AnalyticsResponse(BaseModel):
    total_predictions: int
    avg_delivery_time: float
    avg_distance: float
    most_common_traffic: str | None
    vehicle_usage: dict[str, int]
    daily_trend: list[dict]
