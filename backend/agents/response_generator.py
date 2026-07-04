"""
Agent 5: Response Generator
Calls Ollama/Llama 3.1 to produce an AI summary. Falls back to rule-based summary.
"""
import httpx
from backend.config import settings
from backend.schemas import WeatherSource, ActivityScores

UNIT_SYMBOL = {"metric": "°C", "imperial": "°F"}

async def call_ollama(prompt: str) -> str | None:
    try:
        async with httpx.AsyncClient(timeout=30) as client:
            r = await client.post(
                f"{settings.OLLAMA_URL}/api/generate",
                json={"model": settings.OLLAMA_MODEL, "prompt": prompt, "stream": False},
            )
            r.raise_for_status()
            return r.json().get("response", "").strip()
    except Exception as e:
        print(f"[OLLAMA ERROR] {e}")
        return None

def build_prompt(data: dict) -> str:
    city = data["city"]
    country = data["country"]
    c: WeatherSource = data["consensus"]
    s: ActivityScores = data["scores"]
    unit_sym = UNIT_SYMBOL.get(data.get("unit","metric"), "°C")
    acts = data.get("activities", [])
    tips = data.get("tips")

    return f"""You are an expert meteorological activity advisor. Provide a concise, professional executive summary (3–4 sentences) for the following weather report.

Location: {city}, {country}
Current Conditions: {c.temperature}{unit_sym}, {c.condition}, Humidity {c.humidity}%, Wind {c.wind_speed} km/h
Feels Like: {c.feels_like}{unit_sym}
UV Index: {c.uv_index or 'N/A'}
Risk Level: {s.risk_level}
Top Activity Scores: Outdoor {s.outdoor}%, Jogging {s.jogging}%, Cycling {s.cycling}%, Beach {s.beach}%
Recommended Activities: {', '.join(acts[:3]) if acts else 'Indoor alternatives'}
Clothing Advice: {tips.clothing if tips else ''}

Write a natural, helpful summary in plain English. Do NOT use markdown or bullet points."""

def rule_based_summary(data: dict) -> str:
    city = data["city"]
    c: WeatherSource = data["consensus"]
    s: ActivityScores = data["scores"]
    unit_sym = UNIT_SYMBOL.get(data.get("unit","metric"), "°C")
    acts = data.get("activities", [])

    cond_desc = {
        "Sunny": "with clear skies and abundant sunshine",
        "Rainy": "with rain showers — umbrella recommended",
        "Stormy": "with severe storm conditions — stay indoors",
        "Cloudy": "under a cloud cover with diffused light",
        "Snowy": "with snowfall — dress warmly",
        "Mainly Clear": "with mostly clear skies and good visibility",
        "Partly Cloudy": "with a mix of sun and clouds",
        "Drizzle": "with light drizzle — light rain gear advised",
        "Heavy Rain": "with heavy rainfall — avoid outdoor exposure",
        "Foggy": "with foggy conditions and reduced visibility",
    }.get(c.condition, "with current conditions")

    act_str = ", ".join([a.split("(")[0].strip() for a in acts[:2]]) if acts else "indoor activities"
    risk_msg = {
        "Low": "Conditions are very favourable for outdoor plans.",
        "Moderate": "Some caution advised for extended outdoor activities.",
        "High": "Outdoor activities are not recommended today.",
        "Critical": "Stay indoors — dangerous weather conditions.",
    }.get(s.risk_level, "")

    return (
        f"{city} is currently at {c.temperature}{unit_sym} {cond_desc}. "
        f"The overall outdoor suitability score is {s.outdoor}%, "
        f"making {act_str} the best options for today. "
        f"{risk_msg} "
        f"Wind at {c.wind_speed} km/h and humidity at {c.humidity}% complete the picture."
    )

async def run(data: dict) -> dict:
    prompt = build_prompt(data)
    summary = await call_ollama(prompt)
    if not summary:
        summary = rule_based_summary(data)
    data["ai_summary"] = summary
    return data
