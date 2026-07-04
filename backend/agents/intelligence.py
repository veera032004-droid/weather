"""
Agent 3: Intelligence Agent
Computes suitability scores for 6 activities from consensus weather data.
"""
import math
from backend.schemas import WeatherSource, ActivityScores

def _temp_comfort(temp: float, unit: str) -> float:
    """Score 0–100 based on temperature comfort (Celsius ideal ~22°C)."""
    if unit != "metric":
        temp = (temp - 32) * 5/9
    ideal = 22.0
    diff = abs(temp - ideal)
    return max(0, 100 - diff * 4)

def _sky_clarity(condition: str) -> float:
    mapping = {
        "Sunny": 100, "Mainly Clear": 90, "Partly Cloudy": 70,
        "Cloudy": 50, "Drizzle": 30, "Rainy": 15, "Heavy Rain": 5,
        "Stormy": 0, "Snowy": 20, "Foggy": 25, "Showers": 20,
    }
    return mapping.get(condition, 50)

def _wind_factor(wind_speed: float, unit: str, activity: str) -> float:
    """Wind tolerance varies per activity."""
    if unit != "metric":
        wind_speed *= 1.60934  # mph to km/h approx
    limits = {
        "outdoor": 40, "picnic": 30, "jogging": 35,
        "cycling": 25, "beach": 45, "hiking": 50,
    }
    limit = limits.get(activity, 40)
    if wind_speed < 10: return 100
    if wind_speed >= limit: return 0
    return max(0, 100 - ((wind_speed - 10) / (limit - 10)) * 100)

def _precip_penalty(condition: str) -> float:
    mapping = {
        "Sunny": 0, "Mainly Clear": 0, "Partly Cloudy": 5,
        "Cloudy": 10, "Drizzle": 40, "Rainy": 70, "Heavy Rain": 90,
        "Showers": 55, "Stormy": 100, "Snowy": 60, "Foggy": 20,
    }
    return mapping.get(condition, 10)

def _uv_penalty(uv: float | None) -> float:
    if uv is None: return 0
    if uv <= 2: return 0
    if uv <= 5: return 10
    if uv <= 7: return 25
    if uv <= 10: return 40
    return 60

def score_activity(name: str, consensus: WeatherSource, unit: str) -> int:
    tc  = _temp_comfort(consensus.temperature, unit)
    sc  = _sky_clarity(consensus.condition)
    wf  = _wind_factor(consensus.wind_speed, unit, name)
    pp  = _precip_penalty(consensus.condition)
    uvp = _uv_penalty(consensus.uv_index)

    weights = {
        "outdoor": (0.35, 0.25, 0.20, 0.15, 0.05),
        "picnic":  (0.30, 0.30, 0.15, 0.15, 0.10),
        "jogging": (0.40, 0.15, 0.25, 0.10, 0.10),
        "cycling": (0.30, 0.20, 0.30, 0.10, 0.10),
        "beach":   (0.45, 0.25, 0.10, 0.10, 0.10),
        "hiking":  (0.35, 0.20, 0.25, 0.10, 0.10),
    }
    w = weights.get(name, (0.35, 0.25, 0.20, 0.15, 0.05))
    raw = w[0]*tc + w[1]*sc + w[2]*wf - w[3]*pp - w[4]*uvp
    return max(0, min(100, round(raw)))

def risk_level(scores: dict, consensus: WeatherSource) -> str:
    avg = sum(scores.values()) / len(scores)
    cond_lower = consensus.condition.lower()
    if "storm" in cond_lower or avg < 25: return "Critical"
    if avg < 45 or "rain" in cond_lower: return "High"
    if avg < 65 or "cloud" in cond_lower: return "Moderate"
    return "Low"

def run(data: dict) -> dict:
    consensus = data["consensus"]
    unit = data.get("unit", "metric")
    acts = ["outdoor","picnic","jogging","cycling","beach","hiking"]
    scores = {a: score_activity(a, consensus, unit) for a in acts}
    rl = risk_level(scores, consensus)
    conf = round(consensus.confidence_score)

    data["scores"] = ActivityScores(
        outdoor=scores["outdoor"],
        picnic=scores["picnic"],
        jogging=scores["jogging"],
        cycling=scores["cycling"],
        beach=scores["beach"],
        hiking=scores["hiking"],
        risk_level=rl,
        confidence=conf,
    )
    return data
