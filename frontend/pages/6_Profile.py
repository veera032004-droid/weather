"""Page 6 - Profile"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
import streamlit as st
from frontend.style import DARK_CSS, render_sidebar
from frontend.api_client import update_profile
from frontend.page_nav import switch_page

st.markdown(DARK_CSS, unsafe_allow_html=True)
if "token" not in st.session_state:
    switch_page("app.py")

user = st.session_state.get("user", {})

with st.sidebar:
    render_sidebar("Profile")

st.markdown("<div class='dashboard-shell'>", unsafe_allow_html=True)
st.markdown("<div class='dashboard-topbar' style='margin-bottom:1rem'>", unsafe_allow_html=True)
st.markdown("<div><div class='topbar-kicker'>Account</div><div class='topbar-title'>Profile</div><div class='topbar-sub'>Manage the details that shape your Weather Advisor experience.</div></div>", unsafe_allow_html=True)
st.markdown("<div class='topbar-badge'>Personal</div>", unsafe_allow_html=True)
st.markdown("</div>", unsafe_allow_html=True)

col1, col2 = st.columns([0.38, 0.62], gap="large")
with col1:
    st.markdown(f"""
<div class="panel-section" style="text-align:center; height: 100%">
  <div class="avatar-large">{user.get('username','U')[0].upper()}</div>
  <div style="font-weight:800;font-size:1.25rem;color:var(--text);margin-bottom:.25rem">{user.get('username','')}</div>
  <span class="badge-ai" style="margin-bottom:1.5rem">Premium Member</span>
  
  <div class="stat-row">
    <span style="color:var(--muted)">Account Tier</span>
    <span class="stat-val">Premium</span>
  </div>
  <div class="stat-row">
    <span style="color:var(--muted)">Username</span>
    <span class="stat-val">{user.get('username','')}</span>
  </div>
  <div class="stat-row">
    <span style="color:var(--muted)">Email</span>
    <span class="stat-val" style="font-size:0.75rem">{user.get('email','N/A')}</span>
  </div>
</div>""", unsafe_allow_html=True)

with col2:
    st.markdown('<div class="panel-section" style="height: 100%">', unsafe_allow_html=True)
    st.markdown('<div class="panel-subtitle">Profile settings</div>', unsafe_allow_html=True)
    with st.form("profile_form", clear_on_submit=True):
        new_email = st.text_input("New Email", placeholder="Leave blank to keep current")
        new_pass  = st.text_input("New Password", type="password", placeholder="Leave blank to keep current")
        if st.form_submit_button("💾 Save Changes", use_container_width=True):
            if new_email or new_pass:
                try:
                    update_profile(new_email or None, new_pass or None)
                    st.success("✅ Profile updated!")
                except RuntimeError as e:
                    st.error(f"Error: {e}")
            else:
                st.info("Nothing to update.")
    st.markdown('</div>', unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)
