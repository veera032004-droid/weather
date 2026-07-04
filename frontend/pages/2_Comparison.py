"""Page 2 - API Comparison"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
import streamlit as st
from frontend.style import DARK_CSS, sidebar_logo
from frontend import api_client as api
from frontend.page_nav import switch_page

st.markdown(DARK_CSS, unsafe_allow_html=True)
if "token" not in st.session_state:
    switch_page("app.py")

with st.sidebar:
    st.markdown(sidebar_logo(), unsafe_allow_html=True)
    st.markdown("---")
    if st.button("🏠 Dashboard",    use_container_width=True): switch_page("pages/1_Dashboard.py")
    if st.button("📊 Comparison",   use_container_width=True): switch_page("pages/2_Comparison.py")
    if st.button("📜 History",      use_container_width=True): switch_page("pages/3_History.py")
    if st.button("📌 Saved Cities", use_container_width=True): switch_page("pages/4_Saved_Cities.py")
    if st.button("👤 Profile",      use_container_width=True): switch_page("pages/6_Profile.py")
    if st.button("⚙️ Settings",     use_container_width=True): switch_page("pages/5_Settings.py")
    st.markdown("---")
    if st.button("🚪 Logout", use_container_width=True): st.session_state.clear(); st.rerun()

st.markdown("## 📊 API Comparison")
st.markdown('<p style="color:#94a3b8;margin-top:-.5rem">OWM vs Open-Meteo side-by-side confidence analysis</p>', unsafe_allow_html=True)

result = st.session_state.get("last_result")
if not result:
    st.info("Search a city on the Dashboard first, then come back here to see the comparison.")
    if st.button("Go to Dashboard"): switch_page("pages/1_Dashboard.py")
    st.stop()
owm  = result.get("owm")
om   = result.get("open_meteo", {})
comp = result.get("comparison", {})
city = result.get("city", "")
unit_sym = "C" if result.get("unit") == "metric" else "F"

# Header
disc = comp.get("discrepancy_flag", False)
disc_label = "⚠️ Discrepancy Detected" if disc else "✅ APIs in Consensus"
disc_color = "#ef4444" if disc else "#10b981"
st.markdown(f'<div style="background:rgba(255,255,255,0.04);border:1px solid {disc_color}40;border-radius:12px;padding:.7rem 1.2rem;margin-bottom:1.5rem;font-size:.9rem;color:{disc_color};font-weight:700">{disc_label} — Winner: {comp.get("winner","Open-Meteo")}</div>', unsafe_allow_html=True)

def api_card(title, color, data, conf):
    if not data: return f'<div style="background:rgba(255,255,255,0.03);border:1px solid rgba(255,255,255,0.08);border-radius:18px;padding:1.5rem;text-align:center;color:#64748b">No data from {title}</div>'
    return f"""
<div style="background:rgba(255,255,255,0.04);border:1px solid {color}40;border-radius:18px;padding:1.4rem">
  <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:1rem">
    <div style="font-weight:700;color:{color};font-size:1rem">{title}</div>
    <div style="background:{color}20;color:{color};padding:3px 12px;border-radius:20px;font-size:.78rem;font-weight:700">{conf:.0f}% confidence</div>
  </div>
  <div style="font-size:2.5rem;font-weight:800;color:#fff;margin-bottom:.8rem">{data.get('temperature','--')}°{unit_sym}</div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:.5rem;font-size:.82rem">
    <div style="color:#94a3b8">Feels like</div><div style="color:#e2e8f0;font-weight:600">{data.get('feels_like','--')}°</div>
    <div style="color:#94a3b8">Humidity</div><div style="color:#e2e8f0;font-weight:600">{data.get('humidity','--')}%</div>
    <div style="color:#94a3b8">Wind</div><div style="color:#e2e8f0;font-weight:600">{data.get('wind_speed','--')} km/h</div>
    <div style="color:#94a3b8">Pressure</div><div style="color:#e2e8f0;font-weight:600">{data.get('pressure','--')} hPa</div>
    <div style="color:#94a3b8">Condition</div><div style="color:#e2e8f0;font-weight:600">{data.get('condition','--')}</div>
    <div style="color:#94a3b8">UV Index</div><div style="color:#e2e8f0;font-weight:600">{data.get('uv_index','N/A')}</div>
  </div>
</div>"""

c1, c2 = st.columns(2, gap="large")
with c1: st.markdown(api_card("OpenWeatherMap", "#f59e0b", owm, owm.get("confidence_score",0) if owm else 0), unsafe_allow_html=True)
with c2: st.markdown(api_card("Open-Meteo", "#6366f1", om, om.get("confidence_score",0)), unsafe_allow_html=True)

st.markdown("---")
st.markdown("### Consensus Values")
con = result.get("consensus", {})
c1, c2, c3, c4 = st.columns(4)
c1.metric("Consensus Temp",     f"{comp.get('consensus_temp','--')}°{unit_sym}")
c2.metric("Temperature Diff",   f"{comp.get('temp_diff',0):.1f}°", delta=None)
c3.metric("Consensus Humidity", f"{comp.get('consensus_humidity','--')}%")
c4.metric("Condition Match",    "Yes" if comp.get("condition_match") else "No")
