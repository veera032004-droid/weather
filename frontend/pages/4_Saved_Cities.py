"""Page 4 - Saved Cities"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
import streamlit as st
from frontend.style import DARK_CSS, render_sidebar
from frontend.api_client import get_saved_cities, remove_city
from frontend.page_nav import switch_page

st.markdown(DARK_CSS, unsafe_allow_html=True)
if "token" not in st.session_state:
    switch_page("app.py")

user = st.session_state.get("user", {})

with st.sidebar:
    render_sidebar("Saved Cities")

st.markdown("<div class='dashboard-shell'>", unsafe_allow_html=True)
st.markdown("<div class='dashboard-topbar' style='margin-bottom:1rem'>", unsafe_allow_html=True)
st.markdown("<div><div class='topbar-kicker'>Saved</div><div class='topbar-title'>Saved cities</div><div class='topbar-sub'>Your pinned cities, ready when you need them.</div></div>", unsafe_allow_html=True)
st.markdown("<div class='topbar-badge'>Quick access</div>", unsafe_allow_html=True)
st.markdown("</div>", unsafe_allow_html=True)

try:
    cities = get_saved_cities()
except RuntimeError as e:
    st.error(f"Error loading saved cities: {e}"); st.stop()

if not cities:
    st.markdown("""
<div class="panel-section" style="text-align:center;padding:3rem 2rem;margin-top:.5rem">
  <div style="font-size:3rem;margin-bottom:.8rem">📌</div>
  <h3 style="color:#e2e8f0;margin:0 0 .4rem">No saved cities yet</h3>
  <p style="color:#64748b;margin:0">Search a city on the Dashboard and click "Pin this city".</p>
</div>""", unsafe_allow_html=True)
else:
    cols = st.columns(3, gap="medium")
    for i, c in enumerate(cities):
        with cols[i % 3]:
            st.markdown(f"""
<div class="city-label">📌 PINNED CITY · {c.get('country','')}</div>
<div class="city-name-lg">{c.get('city','')}</div>
<div class="city-meta">{c.get('condition','')} conditions</div>
<div class="city-temp">{c.get('temperature','--')}°</div>
""", unsafe_allow_html=True)
            btn_col1, btn_col2 = st.columns(2, gap="small")
            with btn_col1:
                if st.button("👁️ View", key=f"view_{c['id']}", use_container_width=True):
                    st.session_state["city_q"] = c.get('city','')
                    st.session_state["trigger_search"] = True
                    switch_page("Dashboard")
            with btn_col2:
                if st.button("🗑️ Remove", key=f"rm_{c['id']}", use_container_width=True):
                    try:
                        remove_city(c["id"])
                        st.rerun()
                    except Exception as ex:
                        st.error(str(ex))
st.markdown("</div>", unsafe_allow_html=True)
