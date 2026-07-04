"""
Agent 1: Weather Fetcher
Fetches from OpenWeatherMap AND Open-Meteo simultaneously.
"""
import asyncio
import httpx
from datetime import datetime
from typing import Optional
from backend.config import settings
from backend.schemas import WeatherSource, HourlyPoint, DailyForecast

# Condition code → (label, emoji)
OWM_COND = {
    range(200,300): ("Stormy","⛈️"),
    range(300,400): ("Drizzle","🌦️"),
    range(500,600): ("Rainy","🌧️"),
    range(600,700): ("Snowy","🌨️"),
    range(700,800): ("Foggy","🌫️"),
    range(800,801): ("Sunny","☀️"),
    range(801,900): ("Cloudy","☁️"),
}
WMO_COND = {
    0:"Sunny",1:"Mainly Clear",2:"Partly Cloudy",3:"Cloudy",
    45:"Foggy",48:"Foggy",51:"Drizzle",53:"Drizzle",55:"Drizzle",
    61:"Rainy",63:"Rainy",65:"Heavy Rain",71:"Snowy",73:"Snowy",75:"Heavy Snow",
    80:"Showers",81:"Showers",82:"Heavy Showers",
    95:"Stormy",96:"Stormy",99:"Stormy",
}
WMO_EMOJI = {
    "Sunny":"☀️","Mainly Clear":"🌤️","Partly Cloudy":"⛅",
    "Cloudy":"☁️","Foggy":"🌫️","Drizzle":"🌦️","Rainy":"🌧️",
    "Heavy Rain":"🌧️","Snowy":"🌨️","Heavy Snow":"❄️",
    "Showers":"🌦️","Heavy Showers":"⛈️","Stormy":"⛈️",
}

def owm_code_to_label(code: int):
    for rng, val in OWM_COND.items():
        if code in rng:
            return val
    return ("Clear","🌤️")

def wmo_label(code: int):
    label = WMO_COND.get(code, "Clear")
    emoji = WMO_EMOJI.get(label, "🌤️")
    return label, emoji


async def fetch_owm(city: str, unit: str = "metric") -> Optional[dict]:
    if not settings.OWM_API_KEY:
        return None
    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {"q": city, "appid": settings.OWM_API_KEY, "units": unit}
    try:
        async with httpx.AsyncClient(timeout=10) as client:
            r = await client.get(url, params=params)
            r.raise_for_status()
            return r.json()
    except Exception as e:
        print(f"[OWM ERROR] {e}")
        return None


async def fetch_owm_forecast(city: str, unit: str = "metric") -> Optional[dict]:
    if not settings.OWM_API_KEY:
        return None
    url = "https://api.openweathermap.org/data/2.5/forecast"
    params = {"q": city, "appid": settings.OWM_API_KEY, "units": unit, "cnt": 40}
    try:
        async with httpx.AsyncClient(timeout=10) as client:
            r = await client.get(url, params=params)
            r.raise_for_status()
            return r.json()
    except Exception as e:
        print(f"[OWM FORECAST ERROR] {e}")
        return None


async def geocode_city(city: str) -> tuple[float, float, str, str]:
    """Returns lat, lon, city_name, country via Open-Meteo geocoding."""
    url = "https://geocoding-api.open-meteo.com/v1/search"
    params = {"name": city, "count": 1, "language": "en", "format": "json"}
    async with httpx.AsyncClient(timeout=10) as client:
        r = await client.get(url, params=params)
        data = r.json()
        if data.get("results"):
            res = data["results"][0]
            return res["latitude"], res["longitude"], res["name"], res.get("country_code","")
        raise ValueError(f"City '{city}' not found")


async def fetch_open_meteo(lat: float, lon: float, unit: str = "metric") -> Optional[dict]:
    temp_unit = "celsius" if unit == "metric" else "fahrenheit"
    wind_unit = "kmh" if unit == "metric" else "mph"
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": lat, "longitude": lon,
        "current": "temperature_2m,relative_humidity_2m,apparent_temperature,weather_code,wind_speed_10m,wind_direction_10m,surface_pressure,visibility,uv_index",
        "hourly": "temperature_2m,weather_code,precipitation_probability",
        "daily": "weather_code,temperature_2m_max,temperature_2m_min,precipitation_probability_max,sunrise,sunset",
        "temperature_unit": temp_unit,
        "wind_speed_unit": wind_unit,
        "forecast_days": 7,
        "timezone": "auto",
    }
    try:
        async with httpx.AsyncClient(timeout=10) as client:
            r = await client.get(url, params=params)
            r.raise_for_status()
            return r.json()
    except Exception as e:
        print(f"[OPEN-METEO ERROR] {e}")
        return None


def parse_owm(data: dict) -> WeatherSource:
    code = data["weather"][0]["id"]
    label, emoji = owm_code_to_label(code)
    return WeatherSource(
        source="OpenWeatherMap",
        temperature=round(data["main"]["temp"], 1),
        feels_like=round(data["main"]["feels_like"], 1),
        humidity=data["main"]["humidity"],
        wind_speed=round(data["wind"]["speed"], 1),
        wind_direction=data["wind"].get("deg"),
        pressure=data["main"]["pressure"],
        visibility=round(data.get("visibility", 10000) / 1000, 1),
        uv_index=None,
        condition=label,
        condition_code=code,
        description=data["weather"][0]["description"].capitalize(),
        icon=data["weather"][0].get("icon"),
        confidence_score=0.0,
    )


def parse_open_meteo(data: dict) -> WeatherSource:
    cur = data["current"]
    code = cur["weather_code"]
    label, emoji = wmo_label(code)
    return WeatherSource(
        source="Open-Meteo",
        temperature=round(cur["temperature_2m"], 1),
        feels_like=round(cur["apparent_temperature"], 1),
        humidity=cur["relative_humidity_2m"],
        wind_speed=round(cur["wind_speed_10m"], 1),
        wind_direction=cur.get("wind_direction_10m"),
        pressure=round(cur.get("surface_pressure", 1013), 1),
        visibility=round(cur.get("visibility", 10000) / 1000, 1) if cur.get("visibility") else 10.0,
        uv_index=round(cur.get("uv_index", 0), 1),
        condition=label,
        condition_code=code,
        description=label,
        icon=None,
        confidence_score=0.0,
    )


def parse_hourly(om_data: dict, unit: str) -> list[HourlyPoint]:
    hourly = om_data.get("hourly", {})
    times  = hourly.get("time", [])[:24]
    temps  = hourly.get("temperature_2m", [])[:24]
    codes  = hourly.get("weather_code", [])[:24]
    precip = hourly.get("precipitation_probability", [])[:24]
    points = []
    now_h  = datetime.utcnow().hour
    for i, (t, tmp, c, pp) in enumerate(zip(times, temps, codes, precip)):
        try:
            lbl_h = datetime.fromisoformat(t).strftime("%I %p").lstrip("0") if i > 0 else "Now"
        except Exception:
            lbl_h = "Now" if i == 0 else str(t)[-5:]
        label, emoji = wmo_label(c)
        points.append(HourlyPoint(
            time=lbl_h if i > 0 else "Now",
            temp=round(tmp, 1),
            condition=label,
            emoji=emoji,
            precip_prob=pp or 0,
        ))
    return points


def parse_daily(om_data: dict) -> list[DailyForecast]:
    daily  = om_data.get("daily", {})
    dates  = daily.get("time", [])
    codes  = daily.get("weather_code", [])
    maxT   = daily.get("temperature_2m_max", [])
    minT   = daily.get("temperature_2m_min", [])
    precip = daily.get("precipitation_probability_max", [])
    rises  = daily.get("sunrise", [])
    sets   = daily.get("sunset", [])
    result = []
    for i, (dt, c, mx, mn, pp, sr, ss) in enumerate(zip(dates, codes, maxT, minT, precip, rises, sets)):
        label, emoji = wmo_label(c)
        try:
            day_name = "Today" if i == 0 else datetime.fromisoformat(dt).strftime("%a")
        except Exception:
            day_name = "Today" if i == 0 else dt
        try:
            sr_fmt = datetime.fromisoformat(sr).strftime("%I:%M %p")
            ss_fmt = datetime.fromisoformat(ss).strftime("%I:%M %p")
        except Exception:
            sr_fmt = sr; ss_fmt = ss
        result.append(DailyForecast(
            day=day_name, date=dt, emoji=emoji, condition=label,
            min_temp=round(mn, 1), max_temp=round(mx, 1),
            precip_prob=pp or 0, sunrise=sr_fmt, sunset=ss_fmt,
        ))
    return result


async def run(city: str, unit: str = "metric") -> dict:
    """Main entry: fetch from both APIs, return structured dict."""
    # 1. Geocode
    lat, lon, city_name, country = await geocode_city(city)

    # 2. Fetch both APIs in parallel
    owm_raw, om_raw, owm_fc = await asyncio.gather(
        fetch_owm(city_name, unit),
        fetch_open_meteo(lat, lon, unit),
        fetch_owm_forecast(city_name, unit),
    )

    if om_raw is None:
        raise RuntimeError("Open-Meteo unavailable")

    om_parsed  = parse_open_meteo(om_raw)
    owm_parsed = parse_owm(owm_raw) if owm_raw else None

    hourly = parse_hourly(om_raw, unit)
    daily  = parse_daily(om_raw)

    sunrise = daily[0].sunrise if daily else "N/A"
    sunset  = daily[0].sunset  if daily else "N/A"

    return {
        "city": city_name,
        "country": country,
        "lat": lat,
        "lon": lon,
        "unit": unit,
        "owm": owm_parsed,
        "open_meteo": om_parsed,
        "hourly": hourly,
        "daily": daily,
        "sunrise": sunrise,
        "sunset": sunset,
    }
