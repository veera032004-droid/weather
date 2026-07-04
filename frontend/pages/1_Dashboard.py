"""Dashboard — matches prototype exactly."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
import streamlit as st
from datetime import datetime
from urllib.parse import quote_plus
from frontend.style import DARK_CSS, render_sidebar
from frontend.api_client import search_weather, add_city
from frontend.page_nav import switch_page


CITY_HIGHLIGHTS = {
    "new york": ["Central Park", "Times Square", "Brooklyn Bridge", "Statue of Liberty", "High Line"],
    "london": ["Tower Bridge", "Buckingham Palace", "British Museum", "London Eye", "Hyde Park"],
    "tokyo": ["Shibuya Crossing", "Senso-ji Temple", "Tokyo Tower", "Meiji Shrine", "Ueno Park"],
    "mumbai": ["Gateway of India", "Marine Drive", "Elephanta Caves", "Chhatrapati Shivaji Terminus", "Juhu Beach"],
    "dubai": ["Burj Khalifa", "The Dubai Mall", "Palm Jumeirah", "Dubai Marina", "Jumeirah Beach"],
    "paris": ["Eiffel Tower", "Louvre Museum", "Notre-Dame Cathedral", "Montmartre", "Champs-Élysées"],
    "miami": ["South Beach", "Wynwood Walls", "Bayside Marketplace", "Little Havana", "Vizcaya Museum"],
}

ACTIVITY_INFO = [
    {"key": "outdoor", "icon": "🌳", "label": "Outdoor Adventures", "description": "Best for parks, strolling and city exploration.", "color": "#6366f1"},
    {"key": "picnic", "icon": "🧺", "label": "Park Picnic", "description": "Perfect for relaxed lunches and scenic green spaces.", "color": "#8b5cf6"},
    {"key": "jogging", "icon": "🏃", "label": "Jogging", "description": "Great for fitness runs and energetic city routes.", "color": "#06b6d4"},
    {"key": "cycling", "icon": "🚴", "label": "Cycling", "description": "Ideal for bike trails and urban rides.", "color": "#10b981"},
    {"key": "beach", "icon": "🏖️", "label": "Beach Day", "description": "Sun, sand and water sports along the coast.", "color": "#f59e0b"},
    {"key": "hiking", "icon": "🥾", "label": "Hiking", "description": "Best for trails, parks and nearby nature walks.", "color": "#ef4444"},
]


def _maps_search_url(query: str) -> str:
    return "https://www.google.com/maps/search/?api=1&query=" + quote_plus(query)


def _build_place_cards(city: str, country: str) -> list[dict]:
    city_key = city.strip().lower()
    places = CITY_HIGHLIGHTS.get(city_key, [])
    if not places:
        places = [
            f"Best park in {city}",
            f"Top museum in {city}",
            f"Popular restaurant in {city}",
            f"City landmark in {city}",
            f"Scenic viewpoint in {city}",
        ]
    return [{
        "name": place,
        "url": _maps_search_url(f"{place}, {city}"),
        "icon": "📍",
    } for place in places]

st.markdown(DARK_CSS, unsafe_allow_html=True)
if "token" not in st.session_state:
    st.stop()

user = st.session_state.get("user", {})

# ── SIDEBAR ───────────────────────────────────────────────────────────────────
with st.sidebar:
    render_sidebar("Dashboard")


def _select_city(city: str):
    st.session_state["city_q"] = city
    st.session_state["trigger_search"] = True


def _dashboard_greeting(username: str) -> tuple[str, str, str]:
    hour = datetime.now().hour
    if hour < 12:
        return "Good morning", "A calm view of the day ahead.", "Welcome"
    if hour < 17:
        return "Good afternoon", "A quick look before you head out.", "Welcome"
    if hour < 21:
        return "Good evening", "A clear plan for the next step.", "Welcome"
    return "Hello", "A calm view for the next day ahead.", "Welcome"

# ── SEARCH BAR ────────────────────────────────────────────────────────────────
greeting, subtitle, pill = _dashboard_greeting(user.get("username", "there"))
display_name = user.get("username", "there").strip() or "there"
current_date = datetime.now().strftime("%A, %B %d, %Y")
st.markdown(f"""
<div class="dashboard-shell">
  <div class="dashboard-topbar">
    <div class="topbar-left">
      <div>
        <div class="topbar-greeting">{greeting}, {display_name} 👋</div>
        <div class="topbar-date">{current_date}</div>
      </div>
    </div>
    <div class="topbar-right">
      <div class="topbar-badge"><div class="live-dot"></div> Live Data</div>
      <span class="badge-ai">Llama 3.1 Core</span>
      <kbd class="kbd">⌘K</kbd>
      <div class="avatar">{display_name[0].upper()}</div>
    </div>
  </div>
  <div class="search-hero">
    <div style="display:flex;justify-content:space-between;align-items:flex-start;margin-bottom:1rem">
      <div>
        <div style="font-size:1.05rem;font-weight:700;margin-bottom:3px">Search Weather Target</div>
        <div style="font-size:.82rem;color:var(--muted)">Enter any city to trigger the AI reasoning pipeline</div>
      </div>
      <span class="badge-ai">Multi-Agent Active</span>
    </div>
  """, unsafe_allow_html=True)
with st.form("search_form", clear_on_submit=False):
    st.markdown('<div class="search-bar-wrap">', unsafe_allow_html=True)
    col1, col2, col3 = st.columns([0.68, 0.16, 0.16], gap="small")
    with col1:
        city_input = st.text_input("City", value=st.session_state.get("city_q", ""), placeholder="Search city e.g. London, Miami, Tokyo...",
            key="city_q", label_visibility="collapsed")
    with col2:
        unit_opt = st.selectbox("Unit", ["°C (metric)", "°F (imperial)"], key="unit_sel", label_visibility="collapsed")
    with col3:
        trigger = st.form_submit_button("Trigger AI Core")
    st.markdown('</div>', unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)

unit_val = "metric" if "metric" in st.session_state.get("unit_sel", "°C (metric)") else "imperial"

CHIPS = ["New York", "London", "Tokyo", "Mumbai", "Dubai", "Paris"]
cols = st.columns([1, 1, 1, 1, 1, 1, 4])
for i, city in enumerate(CHIPS):
    with cols[i]:
        if st.button(city, key=f"chip_{city}", on_click=_select_city, args=(city,), use_container_width=True):
            pass
st.markdown('<span id="chip-row-marker"></span>', unsafe_allow_html=True)

# ── AGENT PIPELINE ────────────────────────────────────────────────────────────
search_triggered = trigger or st.session_state.pop("trigger_search", False)
if search_triggered and st.session_state.get("city_q", "").strip():
    steps = """
<div class="pipeline-wrap">
  <div class="pipeline-title">
    <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" style="animation:spin 2s linear infinite;margin-right:8px"><path d="M21.5 2v6h-6M2.5 22v-6h6M2 11.5a10 10 0 0 1 18.8-4.3M22 12.5a10 10 0 0 1-18.8 4.2"/></svg>
    Multi-Agent Reasoning Pipeline
  </div>
  <div style="position:relative">
    <div class="pipeline-steps">
      <div class="pipeline-step">
        <div class="step-circle" style="border-color:var(--indigo);background:rgba(99,102,241,0.2)">⚡</div>
        <div class="step-label" style="color:var(--text)">Weather Fetcher</div>
        <div class="step-sub">OWM Telemetry Pull</div>
      </div>
      <div class="pipeline-step">
        <div class="step-circle" style="border-color:var(--indigo);background:rgba(99,102,241,0.2)">🧠</div>
        <div class="step-label" style="color:var(--text)">Intelligence Agent</div>
        <div class="step-sub">Score Computation</div>
      </div>
      <div class="pipeline-step">
        <div class="step-circle" style="border-color:var(--indigo);background:rgba(99,102,241,0.2)">📋</div>
        <div class="step-label" style="color:var(--text)">Activity Planner</div>
        <div class="step-sub">Synthesis Engine</div>
      </div>
      <div class="pipeline-step">
        <div class="step-circle" style="border-color:var(--indigo);background:rgba(99,102,241,0.2)">✨</div>
        <div class="step-label" style="color:var(--text)">Response Generator</div>
        <div class="step-sub">LLM Synthesis</div>
      </div>
    </div>
  </div>
</div>
"""
    st.markdown(steps, unsafe_allow_html=True)

    with st.spinner("Running multi-agent analysis..."):
        try:
            result = search_weather(st.session_state.get("city_q", "").strip(), unit_val)
            st.session_state["last_result"] = result
        except RuntimeError as e:
            st.error(f"❌ {e}")
            st.stop()

elif trigger:
    st.warning("Enter a city name first.")

# ── RESULTS ───────────────────────────────────────────────────────────────────
result = st.session_state.get("last_result")
COND_EMOJI = {"Sunny":"☀️","Mainly Clear":"🌤️","Partly Cloudy":"⛅","Cloudy":"☁️",
              "Rainy":"🌧️","Heavy Rain":"🌧️","Drizzle":"🌦️","Showers":"🌦️",
              "Stormy":"⛈️","Snowy":"🌨️","Heavy Snow":"❄️","Foggy":"🌫️"}

if result:
    consensus = result.get("consensus", {})
    scores    = result.get("scores", {})
    tips      = result.get("tips", {})
    comp      = result.get("comparison", {})
    unit_sym  = "C" if result.get("unit","metric") == "metric" else "F"
    emoji     = COND_EMOJI.get(consensus.get("condition",""), "🌤️")
    city_name = result.get("city", "")
    country = result.get("country", "")
    place_cards = _build_place_cards(city_name, country)

    # ── TOP SUMMARY ROW ──────────────────────────────────────────────────────
    hero, actions = st.columns([1.2, 0.8], gap="large")

    condition_text = consensus.get("condition", "")
    condition_key = condition_text.lower()
    if "sun" in condition_key:
        hero_class = "sunny"
    elif "rain" in condition_key or "drizzle" in condition_key or "showers" in condition_key:
        hero_class = "rainy"
    elif "storm" in condition_key:
        hero_class = "stormy"
    elif "cloud" in condition_key:
        hero_class = "cloudy"
    elif "snow" in condition_key:
        hero_class = "snowy"
    elif "wind" in condition_key:
        hero_class = "windy"
    else:
        hero_class = "cloudy"

    with hero:
        st.markdown(f"""
<div class="glass weather-hero-card {hero_class}" style="height:100%">
  <div class="cond-badge">{condition_text or '--'}</div>
  <div class="city-name">{city_name}, {country}</div>
  <div class="temp-display">{consensus.get('temperature','--')}°<span style="font-size:2rem;font-weight:700">C</span></div>
  <div class="temp-feels">Feels like {consensus.get('feels_like','--')}° • {consensus.get('humidity','--')}% humidity</div>
  <div class="weather-desc">{consensus.get('condition','Clear skies')} with pleasant outdoor parameters.</div>
  <div style="margin-top:1.25rem;display:flex;gap:.5rem;flex-wrap:wrap">
    <span class="auth-badge" style="cursor:pointer;margin:0">📌 Pin City</span>
    <span class="auth-badge" style="cursor:pointer;margin:0">📤 Share Report</span>
  </div>
</div>""", unsafe_allow_html=True)

    with actions:
        activities_html = ""
        sorted_activities = sorted(ACTIVITY_INFO, key=lambda info: scores.get(info['key'], 0), reverse=True)[:3]
        for info in sorted_activities:
            activities_html += f"""
<div class="activity-item" style="display:flex;gap:10px;padding:.5rem 0;border-bottom:1px solid rgba(255,255,255,0.03);font-size:.85rem;color:var(--text)">
  <span class="activity-check" style="color:var(--green);font-weight:700">✓</span>
  <span>{info['icon']} {info['label']} ({scores.get(info['key'],0)}% fit)</span>
</div>"""

        st.markdown(f"""
<div class="ai-panel" style="background:rgba(18,14,38,0.65);border:1px solid rgba(168,85,247,0.22);border-radius:18px;padding:1.5rem">
  <div class="ai-tag" style="background:linear-gradient(90deg,rgba(99,102,241,0.2),rgba(168,85,247,0.2));border:1px solid rgba(168,85,247,0.4);border-radius:99px;padding:3px 12px;font-size:.72rem;font-weight:700;color:#d8b4fe;display:inline-block;margin-bottom:.75rem">🤖 AI Executive Synthesis</div>
  <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:.6rem">
    <div style="font-weight:700;font-size:1rem;color:var(--text)">Executive Summary</div>
    <span class="tag tag-green">{result.get('mood','Good')} Mood</span>
  </div>
  <div class="ai-summary" style="font-size:.9rem;line-height:1.6;color:#cbd5e1;margin-bottom:1.25rem">{result.get('ai_summary','Generating insights...')}</div>
  <div class="ai-section-title" style="font-size:.8rem;font-weight:700;color:var(--indigo);text-transform:uppercase;letter-spacing:.8px;margin-bottom:.6rem">Recommended Activities</div>
  <div>
    {activities_html}
  </div>
  <hr class="divider" style="border:none;border-top:1px solid var(--border);margin:1.25rem 0">
  <div style="font-size:.8rem;color:var(--muted);margin-bottom:.35rem">AI Confidence</div>
  <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:.3rem">
    <span style="font-weight:800;font-size:1.2rem;color:var(--indigo)">94%</span>
    <span class="tag tag-blue" style="font-size:.75rem">✔ Reliable</span>
  </div>
  <div class="confidence-bar" style="height:10px;border-radius:5px;background:rgba(255,255,255,0.06);overflow:hidden;margin-top:.4rem"><div class="confidence-fill" style="height:100%;border-radius:5px;background:linear-gradient(90deg,var(--indigo),var(--purple));width:94%"></div></div>
</div>""", unsafe_allow_html=True)

    st.markdown('<div class="section-spacer" style="margin-top:1.5rem"></div>', unsafe_allow_html=True)

    metrics_html = f"""
<div class="metrics-grid">
  <div class="metric-card">
    <div class="metric-icon">💨</div>
    <div class="metric-label">Wind Speed</div>
    <div class="metric-value">{consensus.get('wind_speed','--')} <small class="metric-unit" style="font-size:.75rem;color:var(--muted)">km/h</small></div>
  </div>
  <div class="metric-card">
    <div class="metric-icon">☀️</div>
    <div class="metric-label">UV Index</div>
    <div class="metric-value">{consensus.get('uv_index','N/A')}</div>
  </div>
  <div class="metric-card">
    <div class="metric-icon">🌿</div>
    <div class="metric-label">Air Quality</div>
    <div class="metric-value">{result.get('aqi','Good')}</div>
  </div>
  <div class="metric-card">
    <div class="metric-icon">🌅</div>
    <div class="metric-label">Sun schedule</div>
    <div class="metric-value">{result.get('sunrise','--')} <small class="metric-unit" style="font-size:.75rem;color:var(--muted)">/ {result.get('sunset','--')}</small></div>
  </div>
</div>"""
    st.markdown(metrics_html, unsafe_allow_html=True)

    left_col, right_col = st.columns([1.2, 0.8], gap="large")

    with left_col:
        daily = result.get("daily", [])
        if daily:
            all_mins = [d.get("min_temp", 20) for d in daily]
            all_maxs = [d.get("max_temp", 30) for d in daily]
            abs_min = min(all_mins)
            abs_max = max(all_maxs)
            rng = max(abs_max - abs_min, 1)

            rows = ""
            for d in daily:
                lo = d.get("min_temp", 20)
                hi = d.get("max_temp", 30)
                bar_left = (lo - abs_min) / rng * 100
                bar_width = max((hi - lo) / rng * 100, 6)
                rows += f"""
<div class="iph-day-row iph-day-border">
  <span class="iph-day-name">{d['day']}</span>
  <div class="iph-day-icon-wrap"><span class="iph-day-icon">{d.get('emoji','🌤️')}</span></div>
  <span class="iph-day-min">{lo:.0f}°</span>
  <div class="iph-day-bar-wrap" style="height:5px;border-radius:3px;background:rgba(255,255,255,0.1);overflow:hidden;position:relative;flex:1;margin:0 .8rem;"><div class="iph-day-bar-fill" style="height:100%;border-radius:3px;background:linear-gradient(90deg,#f59e0b,#f97316);position:absolute;top:0;left:{bar_left:.0f}%;width:{bar_width:.0f}%"></div></div>
  <span class="iph-day-max">{hi:.0f}°</span>
</div>"""
            st.markdown(f"""
<div class="iph-card" style="margin-bottom:1.5rem">
  <div class="iph-section-label">📅 7-Day Forecast</div>
  {rows}
</div>""", unsafe_allow_html=True)
        else:
            st.markdown('<div class="iph-card" style="color:var(--muted);">No forecast data available.</div>', unsafe_allow_html=True)

    with right_col:
        score_rows = ""
        for item in [
            ("Outdoor Rating", scores.get("outdoor", 0)),
            ("Picnic Suitability", scores.get("picnic", 0)),
            ("Jogging Index", scores.get("jogging", 0)),
            ("Cycling Score", scores.get("cycling", 0)),
        ]:
            label, value = item
            score_rows += f"""
<div class="score-bar-wrap" style="margin-bottom:.9rem">
  <div class="score-bar-header" style="display:flex;justify-content:space-between;font-size:.82rem;margin-bottom:.35rem">
    <span style="color:var(--subtle);font-weight:500">{label}</span>
    <span style="font-weight:700;color:var(--indigo)">{value}%</span>
  </div>
  <div class="score-bar-track" style="background:rgba(255,255,255,0.05);height:7px;border-radius:4px;overflow:hidden"><div class="score-bar-fill" style="height:100%;border-radius:4px;background:var(--grad);width:{value}%"></div></div>
</div>"""

        st.markdown(f"""
<div class="iph-card" style="margin-bottom:1.5rem">
  <div class="iph-section-label">📈 AI Suitability Scores</div>
  {score_rows}
</div>""", unsafe_allow_html=True)

        alert_cards = ""
        for alert in [
            ("☀️ Comfort", "Conditions look excellent for outdoor plans and gentle movement.", "alert-green"),
            ("🧥 Layering", "Carry a light layer for evenings and late-day wind shifts.", "alert-yellow"),
        ]:
            title, msg, cls_name = alert
            alert_cards += f"""
<div class="alert-card {cls_name}">
  <div style="font-size:1rem;flex-shrink:0">⚠</div>
  <div>
    <div class="alert-title">{title}</div>
    <div class="alert-msg">{msg}</div>
  </div>
</div>"""
        st.markdown(f"""
<div class="iph-card">
  <div class="iph-section-label">⚠️ Active Advisory Alerts</div>
  {alert_cards}
</div>""", unsafe_allow_html=True)

    st.markdown('<div class="section-spacer" style="margin-top:1.5rem"></div>', unsafe_allow_html=True)
    places_col, activity_col = st.columns([1, 1], gap="large")

    with places_col:
        place_cards_html = ''.join([
            f"""
<div class="list-card">
  <div>
    <div class="list-card-title">{place['icon']} {place['name']}</div>
    <div class="list-card-desc">Quick city highlight</div>
  </div>
  <a class="list-card-link" href="{place['url']}" target="_blank">View</a>
</div>"""
            for place in place_cards[:4]
        ])
        st.markdown(f"""
<div class="panel-section">
  <div class="panel-header">
    <div>
      <div class="panel-subtitle">Popular places</div>
      <div class="panel-title">In {city_name}</div>
    </div>
    <div class="panel-label">Top sights</div>
  </div>
  <div style="display:flex;flex-direction:column;gap:.6rem">{place_cards_html}</div>
</div>""", unsafe_allow_html=True)

    with activity_col:
        activity_cards_html = ''.join([
            f"""
<div class="list-card">
  <div>
    <div class="list-card-title">{info['icon']} {info['label']}</div>
    <div class="list-card-desc">{info['description']}</div>
  </div>
  <div style="min-width:90px;text-align:right">
    <div class="progress-bar" style="margin:.2rem 0 .25rem"><div class="progress-bar-fill" style="width:{scores.get(info['key'],0)}%;background:linear-gradient(90deg,{info['color']},#60a5fa);"></div></div>
    <div style="font-size:.78rem;color:#cbd5e1">{scores.get(info['key'],0)}%</div>
  </div>
</div>"""
            for info in sorted(ACTIVITY_INFO, key=lambda info: scores.get(info['key'], 0), reverse=True)[:3]
        ])
        st.markdown(f"""
<div class="panel-section">
  <div class="panel-header">
    <div>
      <div class="panel-subtitle">Activity recommendations</div>
      <div class="panel-title">Best things to do</div>
    </div>
    <div class="panel-label">Top picks</div>
  </div>
  <div style="display:flex;flex-direction:column;gap:.6rem">{activity_cards_html}</div>
</div>""", unsafe_allow_html=True)

    ac1, ac2 = st.columns([2, 1], gap="large")
    with ac1:
        winner = comp.get("winner","Open-Meteo")
        disc   = comp.get("discrepancy_flag", False)
        owm_t  = result['owm']['temperature'] if result.get('owm') else 'N/A'
        om_t   = result.get('open_meteo',{}).get('temperature','N/A')
        diff   = comp.get('temp_diff', 0)
        dc     = "var(--red)" if disc else "var(--green)"
        st.markdown(f"""
<div class="panel-section">
  <div class="panel-header">
    <div class="panel-subtitle">API Comparison</div>
  </div>
  <div class="panel-small-grid" style="font-size:.9rem;color:#e2e8f0;display:grid;grid-template-columns:1fr 1fr;gap:.5rem">
    <div class="list-card" style="padding:1rem;">OWM: <strong>{owm_t}°</strong></div>
    <div class="list-card" style="padding:1rem;">Open-Meteo: <strong>{om_t}°</strong></div>
    <div class="list-card" style="padding:1rem;">Diff: <strong style="color:{dc}">{diff:.1f}°</strong></div>
    <div class="list-card" style="padding:1rem;">Winner: <strong>{winner}</strong></div>
  </div>
  <div class="panel-note" style="color:{dc};margin-top:.75rem">{"⚠️ Discrepancy" if disc else "✅ Consensus"}</div>
</div>""", unsafe_allow_html=True)
    with ac2:
        st.markdown('<div class="panel-section panel-pin" style="height:100%;display:flex;flex-direction:column;justify-content:center">', unsafe_allow_html=True)
        if st.button("📌 Pin this city", use_container_width=True, key="pin_btn"):
            try:
                add_city(result["city"], result["country"], consensus.get("condition",""), consensus.get("temperature",0), emoji)
                st.success(f"✅ {result['city']} pinned!")
            except RuntimeError as e:
                st.info(f"Note: {e}")
        st.markdown('</div>', unsafe_allow_html=True)

else:
    st.markdown("""
<div class="panel-section" style="text-align:center;padding:4rem 2rem;margin-top:1rem;display:flex;flex-direction:column;align-items:center">
  <div style="font-size:3.5rem;margin-bottom:1rem;animation:float-svg 4s ease-in-out infinite">🔍</div>
  <h3 style="color:var(--text);font-weight:800;margin:0 0 .5rem;font-size:1.4rem">No Active Weather Target</h3>
  <p style="color:var(--muted);max-width:480px;line-height:1.5;font-size:.88rem;margin:0 0 1.25rem">Search a city above or use quick chips to trigger the multi-agent AI pipeline and generate a full weather activity report.</p>
  <div style="font-size:.78rem;color:var(--muted)">Tip: Press <span class="kbd" style="font-size:.7rem;padding:2px 6px">⌘K</span> to open the command palette</div>
</div>""", unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)
