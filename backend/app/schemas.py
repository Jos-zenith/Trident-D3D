from pydantic import BaseModel, Field


class AdviceRequest(BaseModel):
    district: str = Field(..., description="District name")
    hazard: str = Field(..., description="Primary hazard, e.g. heatwave")
    crop: str | None = Field(default=None, description="Optional crop name")


class AdviceResponse(BaseModel):
    district: str
    hazard: str
    recommendation: str
    confidence: float


class ForecastRequest(BaseModel):
    district: str
    hazard: str
    horizon_years: int = Field(default=10, ge=1, le=15)


class ForecastPoint(BaseModel):
    year: int
    risk_index: float


class ForecastResponse(BaseModel):
    district: str
    hazard: str
    horizon_years: int
    points: list[ForecastPoint]
    note: str
