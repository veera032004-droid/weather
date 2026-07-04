"""Shared UI styling for the Weather Advisor app."""

DARK_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700;800;900&display=swap');

*,*::before,*::after { box-sizing: border-box; }
*:focus { outline: none !important; }

html, body, [class*="css"], .stApp {
    font-family: 'Outfit', sans-serif !important;
    background: #06070d !important;
    color: #e2e8f0 !important;
}
.stApp {
    background: #06070d !important;
}

:root {
  --bg: #06070d;
  --bg2: #0a0b14;
  --bg3: #0f1020;
  --card: rgba(18, 22, 42, 0.65);
  --card2: rgba(12, 14, 28, 0.8);
  --border: rgba(255, 255, 255, 0.07);
  --border2: rgba(255, 255, 255, 0.12);
  --indigo: #6366f1;
  --purple: #a855f7;
  --cyan: #06b6d4;
  --green: #10b981;
  --amber: #f59e0b;
  --red: #ef4444;
  --pink: #ec4899;
  --text: #e2e8f0;
  --muted: #64748b;
  --subtle: #94a3b8;
  --grad: linear-gradient(135deg, #6366f1 0%, #a855f7 100%);
}

/* Hide Streamlit elements */
#MainMenu, footer, header, [data-testid="stToolbar"],
[data-testid="stDecoration"], [data-testid="stSidebarNav"],
[data-testid="stSidebarNavItems"], [data-testid="stSidebarNavSeparator"],
.viewerBadge_container__r5tak { display: none !important; }

/* Sidebar styling */
[data-testid="stSidebar"] {
    background: rgba(8, 10, 20, 0.95) !important;
    border-right: 1px solid rgba(255, 255, 255, 0.07) !important;
    min-width: 260px !important;
}
[data-testid="stSidebar"] > div { padding: 0 !important; }

.sidebar-logo {
    display: flex;
    align-items: center;
    gap: 10px;
    padding: 1.5rem 1.25rem 1.25rem;
    border-bottom: 1px solid var(--border);
    margin-bottom: 1rem;
}
.logo-icon {
    width: 38px;
    height: 38px;
    border-radius: 10px;
    background: var(--grad);
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1.2rem;
    flex-shrink: 0;
}
.logo-text {
    font-weight: 800;
    font-size: 0.88rem;
    line-height: 1.2;
}
.logo-text span {
    display: block;
    background: linear-gradient(90deg, #818cf8, #38bdf8);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
.logo-text small {
    color: var(--muted);
    font-size: 0.68rem;
    font-weight: 500;
    -webkit-text-fill-color: var(--muted);
}

.nav-section {
    font-size: 0.68rem;
    font-weight: 700;
    color: var(--muted);
    text-transform: uppercase;
    letter-spacing: 1.5px;
    padding: 0.5rem 1.25rem 0.25rem;
    margin-top: 0.5rem;
}

.sidebar-quote {
    background: rgba(99, 102, 241, 0.06);
    border: 1px solid rgba(99, 102, 241, 0.12);
    border-radius: 12px;
    padding: 1rem;
    margin: 0.5rem 0.75rem;
}
.sidebar-quote p {
    font-size: 0.75rem;
    color: var(--subtle);
    line-height: 1.45;
    font-style: italic;
    margin: 0;
}
.sidebar-quote cite {
    display: block;
    margin-top: 0.4rem;
    font-size: 0.7rem;
    color: var(--muted);
    text-align: right;
}

.sidebar-bottom {
    margin-top: auto;
    padding-top: 1rem;
    border-top: 1px solid var(--border);
    padding-left: 0.75rem;
    padding-right: 0.75rem;
}

/* Forms and Inputs */
.stTextInput > div > div > input, .stSelectbox > div > div {
    background: rgba(255, 255, 255, 0.04) !important;
    border: 1px solid var(--border2) !important;
    border-radius: 10px !important;
    color: var(--text) !important;
    font-family: 'Outfit', sans-serif !important;
    padding: 0.6rem 0.85rem !important;
}
.stTextInput > div > div > input:focus {
    border-color: var(--indigo) !important;
    box-shadow: 0 0 0 3px rgba(99, 102, 241, 0.15) !important;
}
.stForm {
    border: none !important;
    padding: 0 !important;
}

/* Unified Buttons */
.stButton > button {
    background: rgba(255, 255, 255, 0.04) !important;
    border: 1px solid var(--border2) !important;
    color: var(--subtle) !important;
    border-radius: 10px !important;
    font-family: 'Outfit', sans-serif !important;
    font-size: 0.95rem !important;
    font-weight: 600 !important;
    padding: 0.6rem 1.25rem !important;
    transition: all 0.25s ease !important;
    width: 100% !important;
    text-align: center !important;
}
.stButton > button:hover {
    background: rgba(99, 102, 241, 0.1) !important;
    border-color: rgba(99, 102, 241, 0.3) !important;
    color: #ffffff !important;
}
.stButton > button:active, .stButton > button:focus {
    box-shadow: none !important;
    outline: none !important;
}

/* Sidebar Nav Buttons */
[data-testid="stSidebar"] .stButton > button {
    text-align: left !important;
    border: none !important;
    background: transparent !important;
    padding: 0.65rem 0.85rem !important;
    margin-bottom: 2px !important;
    border-radius: 10px !important;
    color: var(--subtle) !important;
    font-size: 0.88rem !important;
}
[data-testid="stSidebar"] .stButton > button:hover {
    background: rgba(99, 102, 241, 0.1) !important;
    color: var(--text) !important;
}

/* Active Nav Button */
.nav-active .stButton > button {
    background: rgba(99, 102, 241, 0.15) !important;
    color: #ffffff !important;
    border-left: 3px solid var(--indigo) !important;
    border-radius: 0 10px 10px 0 !important;
    font-weight: 600 !important;
}

/* Primary Form buttons */
.stForm .stButton > button {
    background: var(--grad) !important;
    border: none !important;
    color: #ffffff !important;
    font-weight: 700 !important;
    text-align: center !important;
    box-shadow: 0 4px 18px rgba(99, 102, 241, 0.35) !important;
}
.stForm .stButton > button:hover {
    box-shadow: 0 6px 24px rgba(99, 102, 241, 0.55) !important;
}

/* Shell & Spacing */
.dashboard-shell {
    display: flex;
    flex-direction: column;
    gap: 1.5rem;
    max-width: 1100px;
    margin: 0 auto;
    padding-bottom: 2rem;
}

/* Topbar */
.dashboard-topbar {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 0.9rem 2rem;
    background: rgba(8, 10, 20, 0.8);
    backdrop-filter: blur(12px);
    border-bottom: 1px solid var(--border);
    margin-bottom: 1.5rem;
}
.topbar-kicker {
    font-size: 0.65rem;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: var(--indigo);
    margin-bottom: 0.2rem;
}
.topbar-title {
    font-size: 1.25rem;
    font-weight: 700;
    color: var(--text);
}
.topbar-sub {
    margin-top: 0.15rem;
    color: var(--muted);
    font-size: 0.8rem;
}
.topbar-badge {
    background: rgba(255, 255, 255, 0.04);
    border: 1px solid var(--border);
    color: var(--subtle);
    border-radius: 99px;
    padding: 0.35rem 0.75rem;
    font-size: 0.75rem;
    font-weight: 600;
}

/* Hero Section */
.search-hero {
    display: flex;
    flex-direction: column;
    gap: 1rem;
    padding: 2rem;
    border-radius: 20px;
    background: linear-gradient(135deg, rgba(99,102,241,0.08) 0%, rgba(168,85,247,0.06) 100%);
    border: 1px solid rgba(99, 102, 241, 0.2);
}
.section-title {
    font-size: 1.6rem;
    font-weight: 800;
    color: var(--text);
}
.section-sub {
    color: var(--muted);
    font-size: 0.88rem;
    margin-top: 3px;
}
.search-bar-wrap {
    display: grid;
    grid-template-columns: 1fr;
    gap: 1rem;
    margin-top: 0.5rem;
}

/* Chip Row */
.chip-row {
    display: flex;
    flex-wrap: wrap;
    gap: 0.5rem;
    margin-top: 0.25rem;
}
.chip-row .stButton > button {
    background: rgba(255, 255, 255, 0.02) !important;
    border: 1px solid var(--border) !important;
    color: var(--subtle) !important;
    border-radius: 99px !important;
    padding: 0.35rem 0.75rem !important;
    font-size: 0.75rem !important;
    font-weight: 500 !important;
    width: auto !important;
    text-align: center !important;
}
.chip-row .stButton > button:hover {
    background: rgba(99, 102, 241, 0.06) !important;
    border-color: rgba(99, 102, 241, 0.25) !important;
    color: #ffffff !important;
}

/* Unified Cards */
.glass, .panel-section, .soft-card {
    background: var(--card) !important;
    backdrop-filter: blur(16px) !important;
    border: 1px solid var(--border) !important;
    border-radius: 18px !important;
    padding: 1.5rem !important;
    box-shadow: none !important;
}
.glass:hover, .panel-section:hover {
    border-color: rgba(99,102,241,0.2) !important;
    box-shadow: 0 15px 40px -10px rgba(0,0,0,0.4) !important;
}

/* Weather Hero Cards (Mockup styling) */
.weather-hero-card {
    position: relative;
    padding: 2rem;
    overflow: hidden;
}
.weather-hero-card.sunny { background: linear-gradient(135deg, rgba(245,158,11,0.18) 0%, rgba(217,119,6,0.06) 100%) !important; border-color: rgba(245,158,11,0.3) !important; }
.weather-hero-card.rainy { background: linear-gradient(135deg, rgba(14,165,233,0.18) 0%, rgba(2,132,199,0.06) 100%) !important; border-color: rgba(14,165,233,0.3) !important; }
.weather-hero-card.stormy { background: linear-gradient(135deg, rgba(139,92,246,0.18) 0%, rgba(109,40,217,0.06) 100%) !important; border-color: rgba(139,92,246,0.3) !important; }
.weather-hero-card.cloudy { background: linear-gradient(135deg, rgba(100,116,139,0.18) 0%, rgba(71,85,105,0.06) 100%) !important; border-color: rgba(100,116,139,0.3) !important; }
.weather-hero-card.snowy { background: linear-gradient(135deg, rgba(248,250,252,0.12) 0%, rgba(203,213,225,0.04) 100%) !important; border-color: rgba(248,250,252,0.2) !important; }
.weather-hero-card.windy { background: linear-gradient(135deg, rgba(20,184,166,0.18) 0%, rgba(13,148,136,0.06) 100%) !important; border-color: rgba(20,184,166,0.3) !important; }

.cond-badge {
    display: inline-block;
    padding: 3px 12px;
    border-radius: 99px;
    background: rgba(255, 255, 255, 0.1);
    color: #f3f4f6;
    font-size: 0.72rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.8px;
    margin-bottom: 0.75rem;
}
.city-name {
    font-size: 1.7rem;
    font-weight: 800;
    color: var(--text);
}
.temp-display {
    font-size: 4rem;
    font-weight: 900;
    color: var(--text);
    line-height: 1;
    margin: 0.5rem 0;
}
.temp-feels {
    color: rgba(255, 255, 255, 0.6);
    font-size: 0.9rem;
}
.weather-desc {
    color: rgba(255, 255, 255, 0.8);
    margin-top: 0.5rem;
    font-size: 0.95rem;
    line-height: 1.5;
    font-weight: 500;
}

/* Metrics Grid */
.metrics-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 1rem;
    margin-bottom: 1.5rem;
}
.metric-card {
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 1.1rem;
}
.metric-card:hover {
    border-color: rgba(99, 102, 241, 0.2);
    transform: translateY(-2px);
}
.metric-label {
    color: var(--muted);
    font-size: 0.72rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.8px;
    margin-bottom: 0.4rem;
}
.metric-value {
    color: var(--text);
    font-size: 1.3rem;
    font-weight: 800;
}
.metric-icon {
    font-size: 1.25rem;
    margin-bottom: 0.3rem;
}

.panel-header {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    gap: 0.5rem;
    margin-bottom: 1rem;
}
.panel-title {
    font-size: 0.95rem !important;
    font-weight: 700 !important;
    color: var(--text) !important;
    margin: 0 !important;
}
.panel-subtitle {
    font-size: 0.65rem !important;
    color: var(--indigo) !important;
    text-transform: uppercase !important;
    letter-spacing: 0.05em !important;
    font-weight: 600 !important;
    margin-bottom: 0.2rem !important;
}
.panel-label {
    font-size: 0.75rem !important;
    color: var(--muted) !important;
    font-weight: 500 !important;
}

/* List Items */
.list-card {
    background: rgba(255, 255, 255, 0.01) !important;
    border: 1px solid var(--border) !important;
    border-radius: 8px !important;
    padding: 0.75rem 1rem !important;
    display: flex !important;
    justify-content: space-between !important;
    align-items: center !important;
    gap: 0.75rem !important;
    transition: all 0.15s ease !important;
}
.list-card:hover {
    background: rgba(255, 255, 255, 0.02) !important;
    border-color: rgba(99, 102, 241, 0.2) !important;
}

/* Progress bar */
.progress-bar {
    height: 6px !important;
    width: 80px !important;
    border-radius: 99px !important;
    background: rgba(255, 255, 255, 0.05) !important;
    overflow: hidden !important;
}
.progress-bar-fill {
    height: 100% !important;
    border-radius: 99px !important;
}

/* Alerts */
.alert-card {
    border-radius: 12px;
    padding: 1rem;
    margin-bottom: 0.75rem;
    display: flex;
    align-items: flex-start;
    gap: 10px;
    border-left: 4px solid;
}
.alert-green { background: rgba(16, 185, 129, 0.08); border-color: var(--green); color: #a7f3d0; }
.alert-yellow { background: rgba(245, 158, 11, 0.08); border-color: var(--amber); color: #fde68a; }
.alert-title { font-weight: 700; font-size: 0.85rem; }
.alert-msg { font-size: 0.78rem; opacity: 0.85; line-height: 1.4; margin-top: 0.1rem; }

/* Outlook / Forecast */
.forecast-list {
    display: flex;
    flex-direction: column;
    gap: 0.25rem;
}
.forecast-row {
    display: grid;
    grid-template-columns: 80px 30px 45px 1fr 40px 40px;
    align-items: center;
    gap: 0.5rem;
    padding: 0.5rem 0;
    border-bottom: 1px solid var(--border);
    font-size: 0.8rem;
    color: #cbd5e1;
}
.forecast-row:last-child { border-bottom: none; }
.forecast-row .day { font-weight: 600; color: var(--text); }
.forecast-bar {
    position: relative;
    height: 4px;
    border-radius: 99px;
    background: rgba(255, 255, 255, 0.05);
    overflow: hidden;
}
.forecast-bar > span {
    position: absolute;
    height: 100%;
    border-radius: 99px;
    background: var(--accent);
}

/* Agent Pipeline minimal display */
.pipeline-wrap {
    background: rgba(14, 16, 32, 0.7);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 1.5rem;
    margin-bottom: 2rem;
}
.pipeline-title {
    font-size: 0.8rem;
    font-weight: 700;
    color: var(--indigo);
    text-transform: uppercase;
    letter-spacing: 1px;
    margin-bottom: 1.25rem;
    display: flex;
    align-items: center;
    gap: 8px;
}
.pipeline-steps {
    display: flex;
    align-items: flex-start;
    gap: 0;
    position: relative;
}
.pipeline-step {
    flex: 1;
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 0.6rem;
    position: relative;
    z-index: 2;
}
.step-circle {
    width: 56px;
    height: 56px;
    border-radius: 50%;
    border: 2px solid rgba(255, 255, 255, 0.08);
    background: rgba(255, 255, 255, 0.03);
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1.3rem;
}
.step-label {
    font-size: 0.75rem;
    font-weight: 600;
    text-align: center;
    color: var(--subtle);
}
.step-sub {
    font-size: 0.65rem;
    color: var(--muted);
    text-align: center;
}

/* Tabs */
.stTabs [data-baseweb="tab-list"] {
    background: transparent !important;
    border-bottom: 1px solid var(--border) !important;
}
.stTabs [data-baseweb="tab"] {
    background: transparent !important;
    color: var(--muted) !important;
    font-family: 'Outfit', sans-serif !important;
    font-weight: 500 !important;
    font-size: 0.85rem !important;
}
.stTabs [aria-selected="true"] {
    color: var(--indigo) !important;
    border-bottom: 2px solid var(--indigo) !important;
}

/* Auth / Login Page styling */
div[data-testid="stHorizontalBlock"]:has(.auth-left) {
    background: var(--card2) !important;
    border: 1px solid var(--border2) !important;
    border-radius: 24px !important;
    overflow: hidden !important;
    box-shadow: 0 30px 80px rgba(0,0,0,0.7) !important;
    gap: 0 !important;
}
div[data-testid="stHorizontalBlock"]:has(.auth-left) > div[data-testid="column"]:first-child {
    background: linear-gradient(145deg, #1a1060 0%, #0c0820 50%, #020408 100%) !important;
    padding: 3.5rem !important;
    position: relative !important;
    overflow: hidden !important;
    border-right: 1px solid var(--border) !important;
}
div[data-testid="stHorizontalBlock"]:has(.auth-left) > div[data-testid="column"]:last-child {
    background: rgba(14,16,32,0.95) !important;
    backdrop-filter: blur(20px) !important;
    padding: 3.5rem 3rem !important;
}

/* Topbar items */
.topbar {
    display: flex !important;
    align-items: center !important;
    justify-content: space-between !important;
    padding: .9rem 2rem !important;
    background: rgba(8,10,20,0.8) !important;
    backdrop-filter: blur(12px) !important;
    border-bottom: 1px solid var(--border) !important;
}
.topbar-left {
    display: flex !important;
    align-items: center !important;
    gap: 12px !important;
}
.topbar-greeting {
    font-size: 1rem !important;
    font-weight: 600 !important;
}
.topbar-date {
    font-size: .8rem !important;
    color: var(--muted) !important;
}
.topbar-right {
    display: flex !important;
    align-items: center !important;
    gap: 16px !important;
}
.topbar-badge {
    display: flex !important;
    align-items: center !important;
    gap: 6px !important;
    font-size: .8rem !important;
    color: var(--subtle) !important;
}
.live-dot {
    width: 8px !important;
    height: 8px !important;
    border-radius: 50% !important;
    background: var(--green) !important;
    box-shadow: 0 0 10px var(--green) !important;
}
.avatar {
    width: 34px !important;
    height: 34px !important;
    border-radius: 50% !important;
    background: var(--grad) !important;
    display: flex !important;
    align-items: center !important;
    justify-content: center !important;
    font-weight: 700 !important;
    font-size: .95rem !important;
    border: 2px solid rgba(255,255,255,0.15) !important;
}
.kbd {
    background: rgba(255,255,255,0.07) !important;
    border: 1px solid var(--border2) !important;
    border-radius: 5px !important;
    padding: 2px 7px !important;
    font-size: .7rem !important;
    color: var(--muted) !important;
    font-family: monospace !important;
}

/* iPhone Weather Cards & 7-Day Forecast Rows */
.iph-card {
    background: rgba(255,255,255,0.06) !important;
    backdrop-filter: blur(20px) !important;
    border: 1px solid rgba(255,255,255,0.1) !important;
    border-radius: 18px !important;
    padding: 1rem 1.15rem !important;
    overflow: hidden !important;
}
.iph-section-label {
    font-size: .68rem !important;
    font-weight: 700 !important;
    color: rgba(255,255,255,0.45) !important;
    text-transform: uppercase !important;
    letter-spacing: 1.3px !important;
    margin-bottom: .85rem !important;
    display: flex !important;
    align-items: center !important;
    gap: 6px !important;
    border-bottom: 1px solid rgba(255,255,255,0.07) !important;
    padding-bottom: .65rem !important;
}
.iph-day-row {
    display: grid !important;
    grid-template-columns: 80px 30px 45px 1fr 40px !important;
    align-items: center !important;
    gap: 0.5rem !important;
    padding: 0.6rem 0 !important;
}
.iph-day-border {
    border-bottom: 1px solid rgba(255,255,255,0.07) !important;
}
.iph-day-name {
    font-size: .9rem !important;
    font-weight: 600 !important;
    color: #fff !important;
}
.iph-day-icon-wrap {
    display: flex !important;
    flex-direction: column !important;
    align-items: center !important;
    gap: 1px !important;
}
.iph-day-icon {
    font-size: 1.25rem !important;
    line-height: 1 !important;
}
.iph-day-min {
    font-size: .85rem !important;
    color: rgba(255,255,255,0.45) !important;
    text-align: right !important;
    font-weight: 500 !important;
}
.iph-day-max {
    font-size: .85rem !important;
    font-weight: 700 !important;
    color: #fff !important;
}
.iph-day-bar-wrap {
    height: 5px !important;
    border-radius: 3px !important;
    background: rgba(255,255,255,0.1) !important;
    overflow: hidden !important;
    position: relative !important;
}
.iph-day-bar-fill {
    height: 100% !important;
    border-radius: 3px !important;
    background: linear-gradient(90deg,#f59e0b,#f97316) !important;
    position: absolute !important;
    top: 0 !important;
}
.auth-left {
    flex: 1.1;
    background: linear-gradient(145deg, #1a1060 0%, #0c0820 50%, #020408 100%);
    padding: 3.5rem;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    position: relative;
    overflow: hidden;
    border-right: 1px solid var(--border);
}
.auth-left::before {
    content: '';
    position: absolute;
    top: -30%;
    left: -30%;
    width: 300px;
    height: 300px;
    background: rgba(99, 102, 241, 0.15);
    filter: blur(80px);
    border-radius: 50%;
}
.auth-left::after {
    content: '';
    position: absolute;
    bottom: -20%;
    right: -20%;
    width: 260px;
    height: 260px;
    background: rgba(168, 85, 247, 0.12);
    filter: blur(80px);
    border-radius: 50%;
}

.brand-title {
    font-size: 1.8rem;
    font-weight: 800;
    text-align: center;
    margin-bottom: 0.5rem;
    background: linear-gradient(90deg, #818cf8, #38bdf8, #c084fc);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
.brand-sub {
    color: var(--muted);
    font-size: 0.88rem;
    text-align: center;
    line-height: 1.55;
    max-width: 300px;
    margin-top: 0.5rem;
}
.auth-badge {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    background: rgba(99, 102, 241, 0.15);
    border: 1px solid rgba(99, 102, 241, 0.35);
    border-radius: 99px;
    padding: 4px 12px;
    font-size: 0.72rem;
    font-weight: 600;
    color: #a5b4fc;
    margin: 4px;
}

.auth-right {
    flex: 0.9;
    background: rgba(14,16,32,0.95);
    backdrop-filter: blur(20px);
    padding: 3.5rem 3rem;
    display: flex;
    flex-direction: column;
    justify-content: center;
}

.auth-card-copy {
    margin-bottom: 1.25rem;
}
.auth-muted-link {
    text-align: right;
    color: var(--indigo);
    font-size: 0.82rem;
    font-weight: 600;
    cursor: pointer;
}
.auth-switch-copy {
    text-align: center;
    color: var(--muted);
    font-size: 0.88rem;
    margin: 1.25rem 0 0.5rem;
}
.auth-switch-copy a {
    color: var(--indigo);
    font-weight: 600;
    text-decoration: none;
}

/* Metric tweaks */
[data-testid="stMetric"] {
    background: rgba(255, 255, 255, 0.02) !important;
    border: 1px solid var(--border) !important;
    border-radius: 8px !important;
    padding: 0.5rem 0.75rem !important;
}
[data-testid="stMetricLabel"] { color: var(--muted) !important; font-size: 0.7rem !important; }
[data-testid="stMetricValue"] { color: var(--text) !important; font-size: 1rem !important; font-weight: 600 !important; }

/* History page item */
.history-item {
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 1.25rem;
    margin-bottom: 1rem;
    display: grid;
    grid-template-columns: 0.2fr 0.18fr 1fr 0.18fr;
    gap: 1rem;
    align-items: center;
    transition: border-color .2s;
}
.history-item:hover {
    border-color: rgba(99, 102, 241, 0.2);
}
.history-city {
    font-weight: 700;
    font-size: 0.95rem;
    color: var(--text);
}
.history-time {
    font-size: 0.72rem;
    color: var(--muted);
    margin-top: 2px;
}
.history-temp {
    font-size: 1.1rem;
    font-weight: 700;
    color: var(--text);
}
.history-cond {
    font-size: 0.78rem;
    color: var(--subtle);
    margin-top: 2px;
}
.history-summary {
    font-size: 0.82rem;
    color: var(--subtle);
    line-height: 1.4;
}

/* Saved cities page */
.cities-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 1.25rem;
}
.city-card {
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 1.5rem;
    transition: all 0.25s;
    position: relative;
    overflow: hidden;
}
.city-card:hover {
    border-color: rgba(99, 102, 241, 0.25);
    transform: translateY(-2px);
    box-shadow: 0 10px 30px rgba(0,0,0,0.3);
}
.city-label {
    font-size: 0.68rem;
    font-weight: 700;
    color: var(--muted);
    text-transform: uppercase;
    letter-spacing: 1px;
    margin-bottom: 0.4rem;
}
.city-name-lg {
    font-size: 1.3rem;
    font-weight: 800;
    margin-bottom: 0.25rem;
    color: var(--text);
}
.city-meta {
    font-size: 0.78rem;
    color: var(--subtle);
}
.city-temp {
    font-size: 2rem;
    font-weight: 900;
    margin: 0.6rem 0;
    color: var(--text);
}

/* Profile page */
.profile-grid {
    display: grid;
    grid-template-columns: 0.38fr 0.62fr;
    gap: 1.5rem;
}
.avatar-large {
    width: 80px;
    height: 80px;
    border-radius: 50%;
    background: var(--grad);
    display: flex;
    align-items: center;
    justify-content: center;
    font-weight: 700;
    font-size: 2rem;
    border: 3px solid rgba(255, 255, 255, 0.15);
    margin: 0 auto 1rem;
}
.stat-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 0.6rem 0;
    border-bottom: 1px solid var(--border);
    font-size: 0.88rem;
}
.stat-row:last-child {
    border-bottom: none;
}
.stat-val {
    font-weight: 700;
    color: var(--indigo);
}

/* Settings page */
.settings-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 1.5rem;
}
.toggle-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 0.75rem 0;
    border-bottom: 1px solid var(--border);
}
.toggle-info small {
    display: block;
    color: var(--muted);
    font-size: 0.75rem;
    margin-top: 2px;
}

/* Tags */
.tag {
    display: inline-block;
    border-radius: 6px;
    padding: 2px 8px;
    font-size: 0.7rem;
    font-weight: 600;
    margin-right: 4px;
}
.tag-green { background: rgba(16, 185, 129, 0.15); color: #6ee7b7; }
.tag-amber { background: rgba(245, 158, 11, 0.15); color: #fcd34d; }
.tag-red { background: rgba(239, 68, 68, 0.15); color: #fca5a5; }
.tag-blue { background: rgba(6, 182, 212, 0.15); color: #67e8f9; }

/* Responsive layout adjustments */
@media (max-width: 900px) {
    .block-container {
        padding: 1rem !important;
    }
    [data-testid="stHorizontalBlock"] {
        flex-direction: column !important;
        gap: 1.25rem !important;
    }
    [data-testid="column"] {
        width: 100% !important;
        flex: 1 1 100% !important;
    }
    .metrics-grid {
        grid-template-columns: repeat(2, 1fr);
    }
    .cities-grid {
        grid-template-columns: repeat(2, 1fr);
    }
    .profile-grid {
        grid-template-columns: 1fr;
    }
    .settings-grid {
        grid-template-columns: 1fr;
    }
}

@media (max-width: 640px) {
    .metrics-grid {
        grid-template-columns: 1fr;
    }
    .cities-grid {
        grid-template-columns: 1fr;
    }
}

/* History Row styling alignment */
div[data-testid="stHorizontalBlock"]:has(.history-city) {
    background: var(--card) !important;
    border: 1px solid var(--border) !important;
    border-radius: 14px !important;
    padding: 1.25rem !important;
    margin-bottom: 0.85rem !important;
    align-items: center !important;
}
div[data-testid="stHorizontalBlock"]:has(.history-city):hover {
    border-color: rgba(99, 102, 241, 0.2) !important;
}
div[data-testid="stHorizontalBlock"]:has(.history-city) .stButton > button {
    padding: 0.35rem 0.65rem !important;
    font-size: 0.78rem !important;
    margin-bottom: 4px !important;
}
div[data-testid="stHorizontalBlock"]:has(.history-city) .stButton:last-child > button {
    background: rgba(239, 68, 68, 0.1) !important;
    color: #fca5a5 !important;
    border: 1px solid rgba(239, 68, 68, 0.25) !important;
}
div[data-testid="stHorizontalBlock"]:has(.history-city) .stButton:last-child > button:hover {
    background: rgba(239, 68, 68, 0.25) !important;
    color: #ffffff !important;
}
div[data-testid="stHorizontalBlock"]:has(.history-city) .stButton:first-child > button {
    background: rgba(99, 102, 241, 0.1) !important;
    color: #a5b4fc !important;
    border: 1px solid rgba(99, 102, 241, 0.25) !important;
}
div[data-testid="stHorizontalBlock"]:has(.history-city) .stButton:first-child > button:hover {
    background: rgba(99, 102, 241, 0.25) !important;
    color: #ffffff !important;
}

/* Pinned City Column styling alignment */
div[data-testid="column"]:has(.city-name-lg) {
    background: var(--card) !important;
    border: 1px solid var(--border) !important;
    border-radius: 16px !important;
    padding: 1.5rem !important;
    position: relative !important;
    overflow: hidden !important;
    height: 100% !important;
}
div[data-testid="column"]:has(.city-name-lg):hover {
    border-color: rgba(99, 102, 241, 0.25) !important;
}
div[data-testid="column"]:has(.city-name-lg) .stButton > button {
    padding: 0.35rem 0.55rem !important;
    font-size: 0.78rem !important;
}
div[data-testid="column"]:has(.city-name-lg) .stButton:last-child > button {
    background: rgba(239, 68, 68, 0.1) !important;
    color: #fca5a5 !important;
    border: 1px solid rgba(239, 68, 68, 0.25) !important;
}
div[data-testid="column"]:has(.city-name-lg) .stButton:last-child > button:hover {
    background: rgba(239, 68, 68, 0.25) !important;
    color: #ffffff !important;
}
div[data-testid="column"]:has(.city-name-lg) .stButton:first-child > button {
    background: rgba(99, 102, 241, 0.1) !important;
    color: #a5b4fc !important;
    border: 1px solid rgba(99, 102, 241, 0.25) !important;
}
div[data-testid="column"]:has(.city-name-lg) .stButton:first-child > button:hover {
    background: rgba(99, 102, 241, 0.25) !important;
    color: #ffffff !important;
}

/* Quick search chips side-by-side flex layout */
div[data-testid="stHorizontalBlock"]:has(~ div.element-container #chip-row-marker) {
    gap: 0.5rem !important;
}
div[data-testid="stHorizontalBlock"]:has(~ div.element-container #chip-row-marker) > div[data-testid="column"] {
    width: max-content !important;
    max-width: none !important;
    flex: 0 0 auto !important;
}
div[data-testid="stHorizontalBlock"]:has(~ div.element-container #chip-row-marker) .stButton > button {
    background: rgba(255, 255, 255, 0.02) !important;
    border: 1px solid var(--border) !important;
    color: var(--subtle) !important;
    border-radius: 99px !important;
    padding: 0.35rem 0.75rem !important;
    font-size: 0.75rem !important;
    font-weight: 500 !important;
    width: max-content !important;
    white-space: nowrap !important;
}
div[data-testid="stHorizontalBlock"]:has(~ div.element-container #chip-row-marker) .stButton > button:hover {
    background: rgba(99, 102, 241, 0.06) !important;
    border-color: rgba(99, 102, 241, 0.25) !important;
    color: #ffffff !important;
}
</style>
"""

def sidebar_nav():
    """Sidebar HTML with logo."""
    return """
<div class="sidebar-logo">
  <div class="logo-icon">🌤️</div>
  <div class="logo-text">
    <span>Weather Advisor</span>
    <small>AI Premium v1.2</small>
  </div>
</div>
"""

def sidebar_logo():
    return sidebar_nav()

def sidebar_quote():
    import random
    quotes = [
        ("There is no such thing as bad weather, only different kinds of good weather.", "— John Ruskin"),
        ("In the depth of winter, I finally learned that within me there lay an invincible summer.", "— Albert Camus"),
        ("Sunshine is delicious, rain is refreshing, wind prepares us, snow is exhilarating.", "— John Ruskin"),
        ("For the man sound in body and serene of mind, there is no such thing as bad weather.", "— George Gissing")
    ]
    q, a = random.choice(quotes)
    return f"""
<div class="sidebar-quote">
  <p>"{q}"</p>
  <cite>{a}</cite>
</div>
"""

def sidebar_fact():
    import random
    facts = [
        "Lightning is 5× hotter than the surface of the sun.",
        "Raindrops can fall at speeds of up to 22 miles per hour.",
        "Snowflakes aren't always unique; some matched crystals have been cataloged.",
        "The highest air temperature ever recorded on Earth was 56.7°C (134°F) in Death Valley."
    ]
    f = random.choice(facts)
    return f"""
<div class="sidebar-quote" style="border-color:rgba(6,182,212,0.2);background:rgba(6,182,212,0.05)">
  <div style="font-size:.68rem;font-weight:700;color:var(--cyan);text-transform:uppercase;letter-spacing:1px;margin-bottom:.4rem">Weather Fact</div>
  <p style="color:var(--subtle)">{f}</p>
</div>
"""

def user_avatar(user):
    return ""

def render_sidebar(active_page: str):
    import streamlit as st
    user = st.session_state.get("user", {})
    st.markdown(sidebar_nav(), unsafe_allow_html=True)
    
    st.markdown('<div class="nav-section">Main</div>', unsafe_allow_html=True)
    pages = [
        ("🏠", "Dashboard"),
        ("⏳", "Search History"),
        ("📌", "Saved Cities"),
    ]
    for icon, label in pages:
        is_active = (label == active_page)
        if is_active:
            st.markdown('<div class="nav-active">', unsafe_allow_html=True)
        if st.button(f"{icon}  {label}", use_container_width=True, key=f"sidebar_nav_{label.lower().replace(' ', '_')}"):
            from frontend.page_nav import switch_page
            switch_page(label)
        if is_active:
            st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<div class="nav-section">Account</div>', unsafe_allow_html=True)
    pages_ac = [
        ("👤", "Profile"),
        ("⚙️", "Settings"),
    ]
    for icon, label in pages_ac:
        is_active = (label == active_page)
        if is_active:
            st.markdown('<div class="nav-active">', unsafe_allow_html=True)
        if st.button(f"{icon}  {label}", use_container_width=True, key=f"sidebar_nav_{label.lower().replace(' ', '_')}"):
            from frontend.page_nav import switch_page
            switch_page(label)
        if is_active:
            st.markdown('</div>', unsafe_allow_html=True)
            
    st.markdown('<div class="nav-section">Widgets</div>', unsafe_allow_html=True)
    st.markdown(sidebar_quote(), unsafe_allow_html=True)
    st.markdown(sidebar_fact(), unsafe_allow_html=True)
    
    st.markdown('<div class="sidebar-bottom">', unsafe_allow_html=True)
    if st.button("🚪  Logout", use_container_width=True, key="sidebar_logout_btn"):
        st.session_state.clear()
        st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)
