from sqlalchemy import Column, Integer, String, Float, DateTime
from sqlalchemy.sql import func
from database import Base


class Prediction(Base):
    __tablename__ = "predictions"

    id = Column(Integer, primary_key=True, index=True)

    pickup_city = Column(String, nullable=False)
    delivery_city = Column(String, nullable=False)

    distance_km = Column(Float, nullable=False)
    traffic = Column(String, nullable=False)       # Low / Medium / High / Very High
    vehicle = Column(String, nullable=False)        # Bike / Scooter / Car / Bicycle
    weather = Column(String, nullable=False)        # Sunny / Cloudy / Rain / Storm
    time_of_day = Column(String, nullable=False)    # Morning / Afternoon / Evening / Night
    is_weekend = Column(Integer, nullable=False)    # 0 or 1
    road_type = Column(String, nullable=False)      # Highway / City / Village
    prep_time_min = Column(Float, nullable=False)

    predicted_time_min = Column(Float, nullable=False)
    confidence = Column(Float, nullable=True)
    status = Column(String, nullable=True)          # e.g. "On Time" / "Delayed"

    created_at = Column(DateTime(timezone=True), server_default=func.now())
