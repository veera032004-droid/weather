from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime


# ─── Auth ───────────────────────────────────────────────────────────────────
class UserCreate(BaseModel):
    username: str
    email: str
    password: str

class UserLogin(BaseModel):
    username: str
    password: str

class UserOut(BaseModel):
    id: int
    username: str
    email: str
    created_at: datetime
    model_config = {"from_attributes": True}

class Token(BaseModel):
    access_token: str
    token_type: str
    user: UserOut

class UserUpdate(BaseModel):
    email: Optional[str] = None
    password: Optional[str] = None


# ─── Weather ────────────────────────────────────────────────────────────────
class WeatherSource(BaseModel):
    source: str
    temperature: float
    feels_like: float
    humidity: int
    wind_speed: float
    wind_direction: Optional[int] = None
    pressure: float
    visibility: Optional[float] = None
    uv_index: Optional[float] = None
    condition: str
    condition_code: Optional[int] = None
    description: str
    icon: Optional[str] = None
    confidence_score: float

class ComparisonReport(BaseModel):
    temp_diff: float
    humidity_diff: int
    wind_diff: float
    condition_match: bool
    consensus_temp: float
    consensus_humidity: int
    consensus_wind: float
    consensus_condition: str
    winner: str
    discrepancy_flag: bool
    discrepancy_reason: Optional[str] = None

class ActivityScores(BaseModel):
    outdoor: int
    picnic: int
    jogging: int
    cycling: int
    beach: int
    hiking: int
    risk_level: str
    confidence: int

class HourlyPoint(BaseModel):
    time: str
    temp: float
    condition: str
    emoji: str
    precip_prob: Optional[int] = 0

class DailyForecast(BaseModel):
    day: str
    date: str
    emoji: str
    condition: str
    min_temp: float
    max_temp: float
    precip_prob: int
    sunrise: Optional[str] = None
    sunset: Optional[str] = None

class Tips(BaseModel):
    clothing: str
    driving: str
    health: str
    umbrella_needed: bool
    uv_warning: bool

class WeatherResponse(BaseModel):
    city: str
    country: str
    lat: float
    lon: float
    unit: str
    owm: Optional[WeatherSource] = None
    open_meteo: WeatherSource
    comparison: ComparisonReport
    consensus: WeatherSource
    scores: ActivityScores
    activities: List[str]
    tips: Tips
    ai_summary: str
    mood: str
    hourly: List[HourlyPoint]
    daily: List[DailyForecast]
    sunrise: str
    sunset: str
    aqi: str
    pollen: str
    searched_at: datetime


# ─── History ────────────────────────────────────────────────────────────────
class HistoryOut(BaseModel):
    id: int
    city: str
    country: str
    temperature: float
    condition: str
    unit: str
    winner_api: str
    ai_summary: str
    outdoor_score: int
    risk_level: str
    searched_at: datetime
    model_config = {"from_attributes": True}


# ─── Saved Cities ────────────────────────────────────────────────────────────
class CityCreate(BaseModel):
    city: str
    country: str
    condition: str
    temperature: float
    emoji: str

class CityOut(BaseModel):
    id: int
    city: str
    country: str
    condition: str
    temperature: float
    emoji: str
    pinned_at: datetime
    model_config = {"from_attributes": True}
