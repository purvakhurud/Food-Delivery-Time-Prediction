from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from database import Base, engine
import models  # noqa: F401 (ensures models are registered before create_all)
from routes import predict, history, analytics

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="AI Food Delivery Time Prediction API",
    description="Predicts delivery time from order conditions using a trained ML model.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(predict.router)
app.include_router(history.router)
app.include_router(analytics.router)


@app.get("/")
def root():
    return {"status": "ok", "service": "food-delivery-prediction-api"}
