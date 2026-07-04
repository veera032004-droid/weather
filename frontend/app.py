"""Entry point — Login/Register gate matching prototype design."""
import os
import runpy
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import streamlit as st
from frontend.style import DARK_CSS
from frontend import api_client as api

st.set_page_config(
    page_title="Weather Activity Advisor",
    page_icon="🌤️",
    layout="wide",
    initial_sidebar_state="expanded",
)
st.markdown(DARK_CSS, unsafe_allow_html=True)

# ── AUTH GATE ─────────────────────────────────────────────────────────────────
if "token" not in st.session_state:
    st.markdown("""
<style>
section[data-testid="stSidebar"] { display: none !important; }
.block-container { max-width: 1000px; padding: 4rem 1.5rem !important; }
</style>""", unsafe_allow_html=True)

    lcol, rcol = st.columns([1, 1], gap="large")

    with lcol:
        st.markdown("""
<div class="auth-left">
  <div style="position:relative;z-index:1;display:flex;flex-direction:column;align-items:center">
    <div style="margin-bottom:1.75rem;animation:float-svg 4s ease-in-out infinite">
      <svg width="140" height="140" viewBox="0 0 100 100" fill="none">
        <circle cx="50" cy="38" r="22" fill="url(#sg1)"/>
        <path d="M20 72 C20 55,36 50,44 55 C50 46,68 46,73 58 C82 58,85 72,76 74 L20 74 Z" fill="url(#sg2)" opacity=".95"/>
        <defs>
          <linearGradient id="sg1" x1="28" y1="16" x2="72" y2="60" gradientUnits="userSpaceOnUse">
            <stop stop-color="#fbbf24"/><stop offset="1" stop-color="#f97316"/>
          </linearGradient>
          <linearGradient id="sg2" x1="20" y1="50" x2="85" y2="74" gradientUnits="userSpaceOnUse">
            <stop stop-color="#818cf8"/><stop offset="1" stop-color="#38bdf8"/>
          </linearGradient>
        </defs>
      </svg>
    </div>
    <div class="brand-title">Weather Activity Advisor</div>
    <p class="brand-sub">Next-gen AI planning core aligning meteorological indices with daily activity schedules.</p>
    <div style="margin-top:1.25rem;display:flex;flex-wrap:wrap;gap:6px;justify-content:center">
      <span class="auth-badge">🔐 JWT Secured</span>
      <span class="auth-badge">🤖 Llama 3.1</span>
      <span class="auth-badge">⚡ Multi-Agent</span>
    </div>
  </div>
</div>""", unsafe_allow_html=True)

    with rcol:
        st.markdown('<div class="auth-right">', unsafe_allow_html=True)
        mode = st.session_state.get("auth_mode", "login")

        if mode == "login":
            st.markdown("""
<div class="auth-card-copy">
<h2 style="color:#fff;font-weight:800;font-size:1.75rem;margin:0 0 .3rem">Welcome Back</h2>
<p style="color:var(--muted);margin:0 0 1.5rem;font-size:.88rem">Sign in to access your AI dashboard.</p>
</div>
""", unsafe_allow_html=True)
            with st.form("login_form", clear_on_submit=False):
                username = st.text_input("USERNAME", key="l_user", placeholder="Enter your username")
                password = st.text_input("PASSWORD", type="password", key="l_pass", placeholder="Password")

                c1, c2 = st.columns([1,1])
                with c1:
                    st.checkbox("Remember me", key="remember")
                with c2:
                    st.markdown('<div class="auth-muted-link">Forgot password?</div>', unsafe_allow_html=True)

                submitted = st.form_submit_button("Sign In to Dashboard", use_container_width=True)
                if submitted:
                    if username and password:
                        with st.spinner("Authenticating..."):
                            try:
                                result = api.login(username, password)
                                st.session_state["token"] = result["access_token"]
                                st.session_state["user"]  = result["user"]
                                st.rerun()
                            except RuntimeError as e:
                                st.error(f"❌ {e}")
                    else:
                        st.warning("Please enter username and password.")

            st.markdown('<div class="auth-switch-copy">Don\'t have an account? <a onclick="window.parent.postMessage({type: \'streamlit:setComponentValue\', value: \'go_reg\'}, \'*\')">Register here</a></div>', unsafe_allow_html=True)
            # Add simple fallback button just in case JS triggers don't run
            if st.button("Register here →", use_container_width=True, key="go_reg"):
                st.session_state["auth_mode"] = "register"; st.rerun()

        else:
            st.markdown("""
<div class="auth-card-copy">
<h2 style="color:#fff;font-weight:800;font-size:1.75rem;margin:0 0 .3rem">Create Account</h2>
<p style="color:var(--muted);margin:0 0 1.5rem;font-size:.88rem">Fill in your details to get started.</p>
</div>
""", unsafe_allow_html=True)
            with st.form("register_form", clear_on_submit=False):
                new_user  = st.text_input("USERNAME", key="r_user",  placeholder="Choose a username")
                new_email = st.text_input("EMAIL",    key="r_email", placeholder="your@email.com")
                new_pass  = st.text_input("PASSWORD", type="password", key="r_pass", placeholder="Min 8 characters")
                new_pass2 = st.text_input("CONFIRM PASSWORD", type="password", key="r_pass2", placeholder="Repeat password")
                submitted = st.form_submit_button("Create Account", use_container_width=True)
                if submitted:
                    if not (new_user and new_email and new_pass):
                        st.warning("Fill in all fields.")
                    elif new_pass != new_pass2:
                        st.error("Passwords don't match.")
                    else:
                        with st.spinner("Creating account..."):
                            try:
                                api.register(new_user, new_email, new_pass)
                                st.success("✅ Account created! Sign in now.")
                                st.session_state["auth_mode"] = "login"; st.rerun()
                            except RuntimeError as e:
                                st.error(f"❌ {e}")
            if st.button("← Back to Sign In", use_container_width=True, key="go_login"):
                st.session_state["auth_mode"] = "login"; st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)

    st.stop()

# ── AUTHENTICATED APP ROUTER ────────────────────────────────────────────────
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
active_page = st.session_state.get("active_page", "Dashboard")

page_map = {
    "Dashboard": os.path.join(root, "frontend", "pages", "1_Dashboard.py"),
    "Search History": os.path.join(root, "frontend", "pages", "3_History.py"),
    "Saved Cities": os.path.join(root, "frontend", "pages", "4_Saved_Cities.py"),
    "Profile": os.path.join(root, "frontend", "pages", "6_Profile.py"),
    "Settings": os.path.join(root, "frontend", "pages", "5_Settings.py"),
}

page_path = page_map.get(active_page, page_map["Dashboard"])
runpy.run_path(page_path, run_name="__main__")
