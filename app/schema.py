from pydantic import BaseModel
from typing import Optional

# Request format
class FuelPriceTrendRequest(BaseModel):
    start_date: str  # ISO format(YYYY-MM-DD) date string
    end_date: str    # ISO format(YYYY-MM-DD) date string
    city: str | None = None

# Response format
class FuelPriceTrend(BaseModel):
    city: str
    fuel_type: str
    start_date: str
    end_date: str
    start_price: float
    end_price: float
    trend: str  # 'increasing', 'decreasing', 'stable'

class FuelPriceTrendResponse(BaseModel):
    trends: list[FuelPriceTrend]

class CitywiseFuelPriceAnalysisRequest(BaseModel):
    start_date: str
    end_date: str
    fuel_type: str|None = None

class CitywiseFuelPriceAnalysis(BaseModel):
    city: str
    fuel_type: str
    average_price: float
    rank: int
    
class CitywiseFuelPriceAnalysisResponse(BaseModel):
    analysis: list[CitywiseFuelPriceAnalysis]

class FuelGapAnalysisRequest(BaseModel):
    start_date: str
    end_date: str
    city : Optional[str] = None

class FuelGapAnalysis(BaseModel):
    city: str
    date: str
    petrol_price: float
    diesel_price: float
    price_gap: float

class FuelGapAnalysisResponse(BaseModel):
    gap: list[FuelGapAnalysis]

class DataCorrelationrequest(BaseModel):
    start_date: str
    end_date: str
    city: Optional[str] = None

class DataCorrelation(BaseModel):
    city: str
    correlation_coefficient: float

class DataCorrelationResponse(BaseModel):
    correlations: list[DataCorrelation]

class VolatilityAnalysisRequest(BaseModel):
    start_date: str
    end_date: str
    fuel_type: str | None = None
class VolatilityAnalysis(BaseModel):
    city: str
    fuel_type: str
    volatility: float
class VolatilityAnalysisResponse(BaseModel):
    analysis: list[VolatilityAnalysis]


class DataLoadCheckResponse(BaseModel):
    message: str
    rows_loaded: int = 0 
class MovingAverageRequest(BaseModel):
    city: str
    fuel_type: str
    window_size: int
    start_date: str
    end_date: str
class MovingAverage(BaseModel):
    date: str
    moving_average: float
    moving_median: float
class MovingAverageResponse(BaseModel):
    analysis: list[MovingAverage]