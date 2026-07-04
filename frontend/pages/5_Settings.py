"""Page 5 - Settings"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
import streamlit as st
from frontend.style import DARK_CSS, render_sidebar
from frontend.api_client import clear_history
from frontend.page_nav import switch_page

st.markdown(DARK_CSS, unsafe_allow_html=True)
if "token" not in st.session_state:
    switch_page("app.py")

user = st.session_state.get("user", {})

with st.sidebar:
    render_sidebar("Settings")


st.markdown("<div class='dashboard-shell'>", unsafe_allow_html=True)
st.markdown("<div class='dashboard-topbar' style='margin-bottom:1rem'>", unsafe_allow_html=True)
st.markdown("<div><div class='topbar-kicker'>Settings</div><div class='topbar-title'>Preferences</div><div class='topbar-sub'>Manage your account and app preferences in one calm place.</div></div>", unsafe_allow_html=True)
st.markdown("<div class='topbar-badge'>Control center</div>", unsafe_allow_html=True)
st.markdown("</div>", unsafe_allow_html=True)

c1, c2 = st.columns([1, 1], gap="large")

with c1:
    st.markdown(f"""
<div class="panel-section">
  <div class="panel-subtitle">Active account</div>
  <div class="panel-title" style="font-size:1.1rem;margin-top:.25rem;font-weight:700">{user.get('username','-')}</div>
  <div class="panel-label" style="margin-top:.15rem;font-size:0.8rem;color:var(--muted)">{user.get('email','-')}</div>
  <hr class="divider" style="margin:1rem 0">
  <div style="font-size:0.82rem;color:var(--subtle);line-height:1.4">Profile details can be managed from the Profile page.</div>
</div>""", unsafe_allow_html=True)

    st.markdown("""
<div class="panel-section" style="margin-top:1.25rem">
  <div class="panel-subtitle">App preferences</div>
  <div class="toggle-row">
    <div class="toggle-info">
      <span style="font-size:0.88rem;font-weight:600">Multi-Agent reasoning</span>
      <small style="display:block;font-size:0.75rem;color:var(--muted)">Enable full Llama 3.1 evaluation</small>
    </div>
  </div>
  <div class="toggle-row" style="border-bottom:none">
    <div class="toggle-info">
      <span style="font-size:0.88rem;font-weight:600">Strict consensus</span>
      <small style="display:block;font-size:0.75rem;color:var(--muted)">Require high API matching scores</small>
    </div>
  </div>
</div>""", unsafe_allow_html=True)

with c2:
    st.markdown('<div class="panel-section">', unsafe_allow_html=True)
    st.markdown('<div class="panel-subtitle">System details</div>', unsafe_allow_html=True)
    info = [
        ("Backend core", "FastAPI · http://localhost:8001"),
        ("Reasoning agents", "Llama 3.1 Pipeline"),
        ("Weather telemetry", "OpenWeatherMap + OpenMeteo"),
        ("Security token", "JWT Secure Session")
    ]
    for k, v in info:
        st.markdown(f"""
<div class="toggle-row">
  <div class="toggle-info">
    <span style="font-size:0.82rem;color:var(--subtle)">{k}</span>
    <small style="display:block;font-size:0.75rem;color:var(--muted)">{v}</small>
  </div>
</div>""", unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown('<div class="panel-section" style="margin-top:1.25rem">', unsafe_allow_html=True)
    st.markdown('<div class="panel-subtitle" style="color:var(--red)">Danger zone</div>', unsafe_allow_html=True)
    st.markdown('<div class="list-card-desc" style="color:var(--muted);margin-bottom:1rem;font-size:0.8rem;line-height:1.4">Clearing history is permanent and cannot be undone.</div>', unsafe_allow_html=True)
    if st.button("🗑️ Clear Search History", use_container_width=True):
        try:
            clear_history()
            st.success("History cleared successfully.")
        except RuntimeError as e:
            st.error(f"Error: {e}")
st.markdown("</div>", unsafe_allow_html=True)
