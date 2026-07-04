"""
Agent 2: API Comparator
Compares OWM and Open-Meteo readings, scores confidence, computes consensus.
"""
from typing import Optional, Tuple
from backend.schemas import WeatherSource, ComparisonReport

# Condition family grouping for semantic comparison
CONDITION_FAMILIES = {
    "clear":   {"Sunny","Mainly Clear","Clear"},
    "cloudy":  {"Partly Cloudy","Cloudy","Overcast"},
    "rain":    {"Rainy","Drizzle","Heavy Rain","Showers","Heavy Showers","Drizzle"},
    "storm":   {"Stormy"},
    "snow":    {"Snowy","Heavy Snow"},
    "fog":     {"Foggy"},
}

def get_family(condition: str) -> str:
    for fam, members in CONDITION_FAMILIES.items():
        if condition in members:
            return fam
    return "other"


def score_source(source: WeatherSource, other: WeatherSource) -> float:
    """
    Score a source 0–100 based on:
    - Data completeness (40 pts)
    - Temperature plausibility (30 pts)
    - Internal consistency (30 pts)
    """
    score = 0.0

    # Completeness
    if source.uv_index is not None: score += 15
    if source.visibility is not None: score += 10
    if source.wind_direction is not None: score += 10
    if source.description: score += 5

    # Plausibility: temp in realistic range
    if -50 <= source.temperature <= 60: score += 15
    if source.humidity and 0 <= source.humidity <= 100: score += 15

    # Agreement with other source
    temp_diff = abs(source.temperature - other.temperature)
    if temp_diff < 1: score += 30
    elif temp_diff < 2: score += 20
    elif temp_diff < 4: score += 10
    else: score += 0

    return min(round(score, 1), 100.0)


def compare(owm: Optional[WeatherSource], om: WeatherSource) -> Tuple[ComparisonReport, WeatherSource]:
    """
    Returns (ComparisonReport, consensus_WeatherSource).
    If OWM is None, consensus = Open-Meteo with 100% weight.
    """
    if owm is None:
        # Only Open-Meteo available
        om.confidence_score = 85.0
        consensus = om
        report = ComparisonReport(
            temp_diff=0, humidity_diff=0, wind_diff=0,
            condition_match=True,
            consensus_temp=om.temperature,
            consensus_humidity=om.humidity,
            consensus_wind=om.wind_speed,
            consensus_condition=om.condition,
            winner="Open-Meteo (only source)",
            discrepancy_flag=False,
        )
        return report, consensus

    # Score both
    owm.confidence_score = score_source(owm, om)
    om.confidence_score  = score_source(om, owm)

    temp_diff     = round(abs(owm.temperature - om.temperature), 1)
    humidity_diff = abs(owm.humidity - om.humidity)
    wind_diff     = round(abs(owm.wind_speed - om.wind_speed), 1)
    cond_match    = get_family(owm.condition) == get_family(om.condition)
    discrepancy   = temp_diff > 3 or not cond_match

    # Consensus: weighted by confidence score
    total = owm.confidence_score + om.confidence_score
    w_owm = owm.confidence_score / total if total > 0 else 0.5
    w_om  = 1 - w_owm

    c_temp  = round(owm.temperature * w_owm + om.temperature * w_om, 1)
    c_hum   = round(owm.humidity * w_owm + om.humidity * w_om)
    c_wind  = round(owm.wind_speed * w_owm + om.wind_speed * w_om, 1)

    # Condition: pick from higher-confidence source
    if owm.confidence_score >= om.confidence_score:
        c_cond = owm.condition
        winner = "OpenWeatherMap"
    else:
        c_cond = om.condition
        winner = "Open-Meteo"

    # Build consensus WeatherSource
    hi = owm if owm.confidence_score >= om.confidence_score else om
    consensus = WeatherSource(
        source="Consensus",
        temperature=c_temp,
        feels_like=round(owm.feels_like * w_owm + om.feels_like * w_om, 1),
        humidity=int(c_hum),
        wind_speed=c_wind,
        wind_direction=hi.wind_direction,
        pressure=round(owm.pressure * w_owm + om.pressure * w_om, 1),
        visibility=hi.visibility,
        uv_index=om.uv_index,  # Only Open-Meteo provides UV
        condition=c_cond,
        condition_code=hi.condition_code,
        description=hi.description,
        icon=owm.icon,
        confidence_score=round((owm.confidence_score + om.confidence_score) / 2, 1),
    )

    disc_reason = None
    if discrepancy:
        reasons = []
        if temp_diff > 3: reasons.append(f"Temperature differs by {temp_diff}°")
        if not cond_match: reasons.append(f"Conditions differ: {owm.condition} vs {om.condition}")
        disc_reason = "; ".join(reasons)

    report = ComparisonReport(
        temp_diff=temp_diff,
        humidity_diff=humidity_diff,
        wind_diff=wind_diff,
        condition_match=cond_match,
        consensus_temp=c_temp,
        consensus_humidity=int(c_hum),
        consensus_wind=c_wind,
        consensus_condition=c_cond,
        winner=winner,
        discrepancy_flag=discrepancy,
        discrepancy_reason=disc_reason,
    )
    return report, consensus


def run(fetch_result: dict) -> dict:
    owm = fetch_result.get("owm")
    om  = fetch_result["open_meteo"]
    report, consensus = compare(owm, om)
    fetch_result["comparison"] = report
    fetch_result["consensus"]  = consensus
    return fetch_result
