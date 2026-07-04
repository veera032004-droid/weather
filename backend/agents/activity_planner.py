"""
Agent 4: Activity Planner
Maps scores to recommended activities and generates tip strings.
"""
from backend.schemas import ActivityScores, WeatherSource, Tips

ACTIVITIES = {
    "outdoor":  ("🌳 Outdoor Activities",   80),
    "picnic":   ("🧺 Picnic & Park",        75),
    "jogging":  ("🏃 Jogging / Running",    70),
    "cycling":  ("🚴 Cycling",              70),
    "beach":    ("🏖️ Beach & Water Sports", 75),
    "hiking":   ("🥾 Hiking & Trekking",    65),
}

INDOOR_ALTS = [
    "🎬 Cinema or theatre visit",
    "🏋️ Indoor gym session",
    "☕ Café work session",
    "🖼️ Museum or gallery",
    "🎮 Indoor gaming",
]

CLOTHING = {
    "Sunny":        "Light breathable clothing, sunglasses, sunscreen SPF 50+, hat recommended.",
    "Mainly Clear": "Light layers, UV protection advised. T-shirt and light pants ideal.",
    "Partly Cloudy":"Comfortable casuals with a light jacket handy.",
    "Cloudy":       "Light jacket or hoodie. Comfortable layers recommended.",
    "Drizzle":      "Waterproof jacket or raincoat. Carry an umbrella. Water-resistant shoes.",
    "Rainy":        "Full raincoat or umbrella essential. Waterproof boots advised.",
    "Heavy Rain":   "Heavy waterproof gear required. Avoid fabric that absorbs water.",
    "Showers":      "Carry umbrella and wear a light waterproof jacket.",
    "Stormy":       "Stay indoors if possible. If outdoors: full waterproofs, avoid trees.",
    "Snowy":        "Heavy winter coat, gloves, beanie, thermal layers, waterproof boots.",
    "Heavy Snow":   "Full winter gear — insulated jacket, snow boots, gloves, face cover.",
    "Foggy":        "Reflective clothing if near roads. Warm layers for damp chill.",
}

DRIVING = {
    "Sunny":        "Clear road conditions. Normal driving. Stay hydrated on long trips.",
    "Mainly Clear": "Good visibility. Standard driving conditions apply.",
    "Partly Cloudy":"Normal conditions. Watch for sun glare in early morning/evening.",
    "Cloudy":       "Normal conditions. Headlights may help in overcast tunnels.",
    "Drizzle":      "Wet roads — increase following distance. Use wipers and low beams.",
    "Rainy":        "Reduced visibility. Slow down, avoid puddles, watch for aquaplaning.",
    "Heavy Rain":   "Poor visibility. Hazard lights in heavy rain. Avoid flooded roads.",
    "Showers":      "Intermittent rain — be prepared for sudden slippery patches.",
    "Stormy":       "Dangerous conditions. Avoid driving if possible. Watch for fallen debris.",
    "Snowy":        "Slippery roads. Drive slowly, use snow tyres if available. Avoid black ice.",
    "Heavy Snow":   "Extremely hazardous. Avoid non-essential travel. Use chains if necessary.",
    "Foggy":        "Low visibility — use fog lights, reduce speed. Keep distance.",
}

HEALTH = {
    "Sunny":        "High UV risk. Apply sunscreen every 2 hours. Stay hydrated. Wear a hat.",
    "Mainly Clear": "Moderate UV. Sunscreen recommended. Great day for vitamin D.",
    "Partly Cloudy":"UV still present through clouds. Moisturise and stay hydrated.",
    "Cloudy":       "Low UV risk. Good air quality expected. Ideal for those with sun sensitivity.",
    "Drizzle":      "Humidity may trigger allergies or joint pain. Keep medications on hand.",
    "Rainy":        "Watch for mould and humidity spikes. Asthma and allergy sufferers — be alert.",
    "Heavy Rain":   "Stay dry — risk of cold and flu increases. Avoid standing water.",
    "Showers":      "Quick temperature drops between showers. Layer clothing to avoid chills.",
    "Stormy":       "Stay indoors. Risk of lightning, flash flooding. Avoid open fields.",
    "Snowy":        "Risk of frostbite on extremities. Keep warm, dry, and limit exposure time.",
    "Heavy Snow":   "Hypothermia risk. Keep body temperature up. Carry emergency supplies.",
    "Foggy":        "Respiratory irritants may be elevated. Those with asthma should carry inhalers.",
}

def run(data: dict) -> dict:
    scores: ActivityScores = data["scores"]
    consensus: WeatherSource = data["consensus"]

    score_map = {
        "outdoor": scores.outdoor,
        "picnic":  scores.picnic,
        "jogging": scores.jogging,
        "cycling": scores.cycling,
        "beach":   scores.beach,
        "hiking":  scores.hiking,
    }

    recommended = []
    for key, (label, threshold) in ACTIVITIES.items():
        if score_map[key] >= threshold:
            recommended.append(f"{label} ({score_map[key]}% suitability)")

    if not recommended:
        recommended = INDOOR_ALTS[:3]

    cond = consensus.condition
    uv = consensus.uv_index or 0

    data["activities"] = recommended
    data["tips"] = Tips(
        clothing=CLOTHING.get(cond, CLOTHING["Cloudy"]),
        driving=DRIVING.get(cond, DRIVING["Cloudy"]),
        health=HEALTH.get(cond, HEALTH["Cloudy"]),
        umbrella_needed=cond in {"Rainy","Heavy Rain","Drizzle","Showers","Stormy"},
        uv_warning=uv >= 6,
    )
    data["mood"] = _mood(scores.outdoor, cond)
    data["aqi"]    = "Good"
    data["pollen"] = _pollen(cond)
    return data

def _mood(outdoor_score: int, cond: str) -> str:
    if outdoor_score >= 80: return "Excellent"
    if outdoor_score >= 60: return "Good"
    if outdoor_score >= 40: return "Fair"
    return "Poor"

def _pollen(cond: str) -> str:
    if cond in {"Sunny","Mainly Clear","Partly Cloudy"}: return "Moderate"
    if cond in {"Rainy","Heavy Rain","Stormy"}: return "Low"
    return "Low-Moderate"
