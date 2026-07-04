"""Page 3 - Search History"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
import streamlit as st
from frontend.style import DARK_CSS, render_sidebar
from frontend.api_client import get_history
from frontend.page_nav import switch_page

st.markdown(DARK_CSS, unsafe_allow_html=True)
if "token" not in st.session_state:
    switch_page("app.py")

user = st.session_state.get("user", {})

with st.sidebar:
    render_sidebar("Search History")


st.markdown("<div class='dashboard-shell'>", unsafe_allow_html=True)
st.markdown("<div class='dashboard-topbar' style='margin-bottom:1rem'>", unsafe_allow_html=True)
st.markdown("<div><div class='topbar-kicker'>History</div><div class='topbar-title'>Search history</div><div class='topbar-sub'>Your recent weather searches, kept tidy and easy to scan.</div></div>", unsafe_allow_html=True)
st.markdown("<div class='topbar-badge'>Saved locally</div>", unsafe_allow_html=True)
st.markdown("</div>", unsafe_allow_html=True)

try:
    history = get_history()
except RuntimeError as e:
    st.error(f"Error: {e}"); st.stop()

if not history:
    st.markdown("""
<div class="panel-section" style="text-align:center;padding:3rem 2rem;margin-top:.5rem">
  <div style="font-size:3rem;margin-bottom:.8rem">📜</div>
  <h3 style="color:#e2e8f0;margin:0 0 .4rem">No history yet</h3>
  <p style="color:#64748b;margin:0">Search cities on the Dashboard to build your history.</p>
</div>""", unsafe_allow_html=True)
else:
    COND_EMOJI = {"Sunny":"☀️","Mainly Clear":"🌤️","Partly Cloudy":"⛅","Cloudy":"☁️","Rainy":"🌧️","Drizzle":"🌦️","Stormy":"⛈️","Snowy":"🌨️","Foggy":"🌫️"}
    for h in history:
        ts   = h.get("searched_at","")[:16].replace("T"," ")
        icon = COND_EMOJI.get(h.get("condition",""), "🌤️")
        city = f"{h.get('city','')}, {h.get('country','')}"
        temp = f"{h.get('temperature','--')}°"
        cond = h.get("condition","")
        summary = h.get("ai_summary","")
        
        col1, col2, col3, col4 = st.columns([1.5, 1, 4, 1.2], gap="small")
        with col1:
            st.markdown(f'<div class="history-city">{city}</div><div class="history-time">{ts}</div>', unsafe_allow_html=True)
        with col2:
            st.markdown(f'<div class="history-temp">{temp} <span style="font-size:1.25rem">{icon}</span></div><div class="history-cond">{cond}</div>', unsafe_allow_html=True)
        with col3:
            st.markdown(f'<div class="history-summary">{summary}</div>', unsafe_allow_html=True)
        with col4:
            if st.button("🔄 Re-run", key=f"rerun_{h.get('id')}", use_container_width=True):
                st.session_state["city_q"] = h.get('city','')
                st.session_state["trigger_search"] = True
                switch_page("Dashboard")
            if st.button("🗑️ Delete", key=f"del_{h.get('id')}", use_container_width=True):
                try:
                    from frontend.api_client import delete_history
                    delete_history(h.get('id'))
                    st.success("Deleted!")
                    st.rerun()
                except Exception as e:
                    st.error(f"Error: {e}")
st.markdown("</div>", unsafe_allow_html=True)
