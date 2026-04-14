from datetime import datetime

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.schemas import (
    AdviceRequest,
    AdviceResponse,
    ForecastPoint,
    ForecastRequest,
    ForecastResponse,
)
from app.services.catalog import load_catalog

app = FastAPI(title="Trident3D Rural Climate Intelligence API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health() -> dict:
    return {"status": "ok", "time_utc": datetime.utcnow().isoformat()}


@app.get("/api/v1/catalog")
def catalog() -> dict:
    return {"datasets": load_catalog()}


@app.post("/api/v1/advice", response_model=AdviceResponse)
def advice(payload: AdviceRequest) -> AdviceResponse:
    recommendation = (
        f"For {payload.district}, maintain contingency planning for {payload.hazard}. "
        "Use local extension advisories before sowing decisions."
    )
    return AdviceResponse(
        district=payload.district,
        hazard=payload.hazard,
        recommendation=recommendation,
        confidence=0.55,
    )


@app.post("/api/v1/forecast", response_model=ForecastResponse)
def forecast(payload: ForecastRequest) -> ForecastResponse:
    base = 0.4
    points: list[ForecastPoint] = []
    current_year = datetime.utcnow().year

    # Placeholder trend used for API contract testing before real models are wired.
    for index in range(payload.horizon_years):
        points.append(ForecastPoint(year=current_year + index, risk_index=round(base + index * 0.02, 3)))

    return ForecastResponse(
        district=payload.district,
        hazard=payload.hazard,
        horizon_years=payload.horizon_years,
        points=points,
        note="Synthetic forecast. Replace with validated hazard model pipeline.",
    )
