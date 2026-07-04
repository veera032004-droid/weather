import json
import time

def inject_mesh_background():
    """Returns CSS background mesh overlay code."""
    return """
    <div class="gradient-mesh"></div>
    """

def get_navbar_html(username="Eswar", theme="dark"):
    """Generates the premium top navigation bar HTML."""
    greeting = "Good Evening"
    current_time = time.strftime("%H:%M")
    current_date = time.strftime("%A, %b %d")
    
    return f"""
    <div class="top-navbar">
        <div class="navbar-brand">
            <svg width="24" height="24" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg" style="margin-right: 10px;">
                <path d="M12 2V6M12 18V22M4.93 4.93L7.76 7.76M16.24 16.24L19.07 19.07M2 12H6M18 12H22M4.93 19.07L7.76 16.24M16.24 7.76L19.07 4.93" stroke="url(#logo-grad)" stroke-width="2.5" stroke-linecap="round"/>
                <circle cx="12" cy="12" r="5" fill="url(#logo-grad-fill)"/>
                <defs>
                    <linearGradient id="logo-grad" x1="2" y1="2" x2="22" y2="22" gradientUnits="userSpaceOnUse">
                        <stop stop-color="#818cf8"/>
                        <stop offset="1" stop-color="#c084fc"/>
                    </linearGradient>
                    <linearGradient id="logo-grad-fill" x1="7" y1="7" x2="17" y2="17" gradientUnits="userSpaceOnUse">
                        <stop stop-color="#6366f1"/>
                        <stop offset="1" stop-color="#a855f7"/>
                    </linearGradient>
                </defs>
            </svg>
            <span>Weather Activity Advisor <span class="ai-badge" style="vertical-align: middle; margin-left: 8px;">AI v1.2</span></span>
        </div>
        <div class="navbar-actions">
            <span style="font-size: 0.9rem; color: #94a3b8;"><span class="glowing-dot"></span>Active Session</span>
            <div style="position: relative; cursor: pointer;">
                <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#94a3b8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                    <path d="M18 8A6 6 0 0 0 6 8c0 7-3 9-3 9h18s-3-2-3-9"></path>
                    <path d="M13.73 21a2 2 0 0 1-3.46 0"></path>
                </svg>
                <span style="position: absolute; top: -3px; right: -3px; width: 8px; height: 8px; background-color: #ef4444; border-radius: 50%;"></span>
            </div>
            <div style="display: flex; align-items: center; gap: 10px;">
                <div style="width: 32px; height: 32px; border-radius: 50%; background: linear-gradient(135deg, #6366f1 0%, #a855f7 100%); display: flex; justify-content: center; align-items: center; font-weight: 700; color: white; font-size: 0.85rem; border: 1px solid rgba(255,255,255,0.2);">
                    {username[0].upper() if username else "E"}
                </div>
                <span style="font-weight: 500; font-size: 0.95rem; color: #e2e8f0;">{username}</span>
            </div>
        </div>
    </div>
    """

def get_sidebar_header():
    """Generates styled header tag for Streamlit Sidebar."""
    return """
    <div style="padding: 1rem 0; text-align: center; border-bottom: 1px solid rgba(255,255,255,0.05); margin-bottom: 1.5rem;">
        <h3 style="background: linear-gradient(90deg, #818cf8 0%, #a855f7 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent; font-weight: 800; font-size: 1.4rem; margin: 0;">ADVISOR CORE</h3>
        <p style="font-size: 0.75rem; color: #64748b; margin: 5px 0 0 0; text-transform: uppercase; letter-spacing: 1.5px;">Premium AI SaaS</p>
    </div>
    """

def get_agent_pipeline_html(current_step=0):
    """
    Renders an animated agent execution pipeline.
    current_step: 0 (Idle), 1 (Fetcher), 2 (Intelligence), 3 (Planner), 4 (Response Gen), 5 (Finished)
    """
    steps = [
        {"name": "Weather Fetcher", "desc": "OWM Meteorological Pull", "icon": "⚡"},
        {"name": "Intelligence Agent", "desc": "Activity Scoring Engine", "icon": "🧠"},
        {"name": "Activity Planner", "desc": "Clothing & Health Synthesis", "icon": "📋"},
        {"name": "Response Generator", "desc": "AI Executive Synthesizer", "icon": "✨"}
    ]
    
    html = """
    <div class="glass-card" style="margin-bottom: 2rem; padding: 2rem;">
        <h4 style="margin-top: 0; margin-bottom: 1.5rem; color: #818cf8; font-weight: 600; display: flex; align-items: center; gap: 8px;">
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="animation: spin 6s linear infinite;"><path d="M21.5 2v6h-6M21.34 15.57a10 10 0 1 1-.57-8.38l5.67-5.67"/></svg>
            Multi-Agent Reasoning Pipeline
        </h4>
        <div style="display: flex; justify-content: space-between; align-items: center; position: relative; flex-wrap: wrap; gap: 1.5rem;">
            <!-- Connector Line Background -->
            <div style="position: absolute; top: 35px; left: 5%; right: 5%; height: 3px; background: rgba(255,255,255,0.06); z-index: 1;"></div>
    """
    
    # Render active connecting line width
    if current_step > 1:
        progress_pct = min(100, ((current_step - 1) / 3) * 90)
        html += f"""
            <div style="position: absolute; top: 35px; left: 5%; width: {progress_pct}%; height: 3px; background: linear-gradient(90deg, #6366f1 0%, #a855f7 100%); z-index: 1; transition: all 0.5s ease;"></div>
        """
        
    for i, step in enumerate(steps, 1):
        is_active = i == current_step
        is_completed = i < current_step
        
        status_bg = "rgba(99, 102, 241, 0.1)"
        status_border = "rgba(99, 102, 241, 0.2)"
        status_color = "#94a3b8"
        animation_class = ""
        glow = ""
        
        if is_active:
            status_bg = "linear-gradient(135deg, rgba(99, 102, 241, 0.3) 0%, rgba(168, 85, 247, 0.3) 100%)"
            status_border = "#818cf8"
            status_color = "#e2e8f0"
            animation_class = "style='animation: float 2s ease-in-out infinite;'"
            glow = "box-shadow: 0 0 20px rgba(99, 102, 241, 0.4);"
        elif is_completed:
            status_bg = "linear-gradient(135deg, #10b981 0%, #059669 100%)"
            status_border = "#10b981"
            status_color = "#ffffff"
            
        html += f"""
        <div {animation_class} style="flex: 1; min-width: 150px; text-align: center; z-index: 2; display: flex; flex-direction: column; align-items: center;">
            <div style="width: 70px; height: 70px; border-radius: 50%; background: {status_bg}; border: 2px solid {status_border}; display: flex; justify-content: center; align-items: center; font-size: 1.5rem; color: {status_color}; margin-bottom: 0.75rem; transition: all 0.3s ease; {glow}">
                {step["icon"] if not is_completed else "✓"}
            </div>
            <div style="font-weight: 600; font-size: 0.95rem; color: {'#fff' if is_active or is_completed else '#94a3b8'};">{step["name"]}</div>
            <div style="font-size: 0.75rem; color: #64748b; margin-top: 3px; max-width: 130px;">{step["desc"]}</div>
        </div>
        """
        
    html += """
        </div>
    </div>
    <style>
    @keyframes spin { 100% { transform: rotate(360deg); } }
    </style>
    """
    return html

def get_animated_weather_graphic(condition="Sunny"):
    """Generates custom animated SVG markup for weather representations."""
    cond = condition.strip().title()
    
    if cond == "Sunny":
        return """
        <svg width="120" height="120" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg">
            <defs>
                <radialGradient id="sun-glow" cx="50%" cy="50%" r="50%">
                    <stop offset="0%" stop-color="#fbbf24" stop-opacity="0.8"/>
                    <stop offset="40%" stop-color="#f59e0b" stop-opacity="0.5"/>
                    <stop offset="100%" stop-color="#d97706" stop-opacity="0"/>
                </radialGradient>
            </defs>
            <circle cx="50" cy="50" r="28" fill="url(#sun-glow)">
                <animate attributeName="r" values="24;28;24" dur="4s" repeatCount="indefinite"/>
            </circle>
            <circle cx="50" cy="50" r="18" fill="#fbbf24"/>
            <!-- Sun Rays -->
            <g stroke="#fbbf24" stroke-width="4" stroke-linecap="round">
                <line x1="50" y1="12" x2="50" y2="22" />
                <line x1="50" y1="78" x2="50" y2="88" />
                <line x1="12" y1="50" x2="22" y2="50" />
                <line x1="78" y1="50" x2="88" y2="50" />
                <line x1="23" y1="23" x2="30" y2="30" />
                <line x1="70" y1="70" x2="77" y2="77" />
                <line x1="23" y1="77" x2="30" y2="70" />
                <line x1="70" y1="30" x2="77" y2="23" />
                <animateTransform 
                    attributeName="transform" 
                    type="rotate" 
                    from="0 50 50" 
                    to="360 50 50" 
                    dur="20s" 
                    repeatCount="indefinite"
                />
            </g>
        </svg>
        """
    elif cond == "Rainy":
        return """
        <svg width="120" height="120" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg">
            <!-- Cloud Body -->
            <path d="M30 65 A 15 15 0 0 1 40 38 A 20 20 0 0 1 72 40 A 15 15 0 0 1 75 65 Z" fill="#475569">
                <animate attributeName="transform" type="translate" values="0,0; 0,-3; 0,0" dur="5s" repeatCount="indefinite" additive="sum"/>
            </path>
            <!-- Rain Drops -->
            <g stroke="#0284c7" stroke-width="3" stroke-linecap="round">
                <line x1="38" y1="72" x2="33" y2="82">
                    <animate attributeName="y1" values="72;82;72" dur="1.5s" repeatCount="indefinite"/>
                    <animate attributeName="y2" values="82;92;82" dur="1.5s" repeatCount="indefinite"/>
                </line>
                <line x1="50" y1="75" x2="45" y2="85">
                    <animate attributeName="y1" values="75;85;75" dur="1.8s" repeatCount="indefinite"/>
                    <animate attributeName="y2" values="85;95;85" dur="1.8s" repeatCount="indefinite"/>
                </line>
                <line x1="62" y1="72" x2="57" y2="82">
                    <animate attributeName="y1" values="72;82;72" dur="1.4s" repeatCount="indefinite"/>
                    <animate attributeName="y2" values="82;92;82" dur="1.4s" repeatCount="indefinite"/>
                </line>
            </g>
        </svg>
        """
    elif cond == "Stormy":
        return """
        <svg width="120" height="120" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg">
            <path d="M30 60 A 15 15 0 0 1 40 33 A 20 20 0 0 1 72 35 A 15 15 0 0 1 75 60 Z" fill="#1e293b"/>
            <!-- Lightning Bolt -->
            <polygon points="48,62 38,78 48,78 42,94 58,74 48,74" fill="#fbbf24">
                <animate attributeName="opacity" values="0.2;1;0.2;1;0.2" dur="2.5s" repeatCount="indefinite"/>
            </polygon>
        </svg>
        """
    elif cond == "Snowy":
        return """
        <svg width="120" height="120" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg">
            <path d="M30 60 A 15 15 0 0 1 40 33 A 20 20 0 0 1 72 35 A 15 15 0 0 1 75 60 Z" fill="#cbd5e1"/>
            <!-- Snowflakes -->
            <g fill="white">
                <circle cx="38" cy="72" r="3">
                    <animate attributeName="cy" values="72;92" dur="2s" repeatCount="indefinite"/>
                    <animate attributeName="opacity" values="1;0" dur="2s" repeatCount="indefinite"/>
                </circle>
                <circle cx="50" cy="76" r="3">
                    <animate attributeName="cy" values="76;96" dur="2.5s" repeatCount="indefinite"/>
                    <animate attributeName="opacity" values="1;0" dur="2.5s" repeatCount="indefinite"/>
                </circle>
                <circle cx="62" cy="72" r="3">
                    <animate attributeName="cy" values="72;92" dur="1.8s" repeatCount="indefinite"/>
                    <animate attributeName="opacity" values="1;0" dur="1.8s" repeatCount="indefinite"/>
                </circle>
            </g>
        </svg>
        """
    elif cond == "Windy":
        return """
        <svg width="120" height="120" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg">
            <!-- Wind Lines -->
            <g stroke="#14b8a6" stroke-width="4" stroke-linecap="round" fill="none">
                <path d="M 20 35 L 70 35 A 8 8 0 1 0 70 23">
                    <animate attributeName="stroke-dasharray" values="0,150; 150,0" dur="2s" repeatCount="indefinite"/>
                </path>
                <path d="M 15 50 L 80 50 A 8 8 0 1 1 80 62">
                    <animate attributeName="stroke-dasharray" values="0,150; 150,0" dur="2.4s" repeatCount="indefinite"/>
                </path>
                <path d="M 25 65 L 65 65">
                    <animate attributeName="stroke-dasharray" values="0,150; 150,0" dur="1.8s" repeatCount="indefinite"/>
                </path>
            </g>
        </svg>
        """
    else: # Cloudy
        return """
        <svg width="120" height="120" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg">
            <g fill="#64748b">
                <!-- Back Cloud -->
                <path d="M20 60 A 12 12 0 0 1 30 38 A 16 16 0 0 1 58 40 A 12 12 0 0 1 60 60 Z" opacity="0.7"/>
                <!-- Front Cloud -->
                <path d="M35 65 A 15 15 0 0 1 45 38 A 20 20 0 0 1 77 40 A 15 15 0 0 1 80 65 Z">
                    <animate attributeName="transform" type="translate" values="0,0; 3,0; 0,0" dur="6s" repeatCount="indefinite"/>
                </path>
            </g>
        </svg>
        """

def get_air_quality_gauge(aqi="Good"):
    """Circular/Arc SVG scale indicator for air quality."""
    color = "#10b981"
    pct = 20
    if aqi == "Fair":
        color = "#eab308"
        pct = 45
    elif aqi == "Moderate":
        color = "#f97316"
        pct = 70
    elif aqi == "Poor":
        color = "#ef4444"
        pct = 95
        
    circumference = 2 * 3.14159 * 25
    stroke_dash = (pct / 100) * circumference
    
    return f"""
    <div style="text-align: center;">
        <svg width="90" height="90" viewBox="0 0 60 60">
            <circle cx="30" cy="30" r="25" fill="none" stroke="rgba(255,255,255,0.05)" stroke-width="4.5"/>
            <circle cx="30" cy="30" r="25" fill="none" stroke="{color}" stroke-width="4.5" 
                    stroke-dasharray="{stroke_dash} {circumference - stroke_dash}" 
                    stroke-linecap="round" transform="rotate(-90 30 30)"/>
            <text x="30" y="35" text-anchor="middle" fill="#fff" font-size="10" font-weight="700" font-family="sans-serif">{aqi}</text>
        </svg>
        <div style="font-size: 0.8rem; color: #64748b; margin-top: 5px; font-weight: 500;">Air Quality</div>
    </div>
    """

def get_humidity_ring(humidity=60):
    """Circular circular percentage ring for humidity."""
    circumference = 2 * 3.14159 * 25
    stroke_dash = (humidity / 100) * circumference
    
    return f"""
    <div style="text-align: center;">
        <svg width="90" height="90" viewBox="0 0 60 60">
            <circle cx="30" cy="30" r="25" fill="none" stroke="rgba(255,255,255,0.05)" stroke-width="4.5"/>
            <circle cx="30" cy="30" r="25" fill="none" stroke="url(#humi-grad)" stroke-width="4.5" 
                    stroke-dasharray="{stroke_dash} {circumference - stroke_dash}" 
                    stroke-linecap="round" transform="rotate(-90 30 30)"/>
            <defs>
                <linearGradient id="humi-grad" x1="0%" y1="0%" x2="100%" y2="100%">
                    <stop offset="0%" stop-color="#38bdf8"/>
                    <stop offset="100%" stop-color="#0284c7"/>
                </linearGradient>
            </defs>
            <text x="30" y="35" text-anchor="middle" fill="#fff" font-size="10" font-weight="700" font-family="sans-serif">{humidity}%</text>
        </svg>
        <div style="font-size: 0.8rem; color: #64748b; margin-top: 5px; font-weight: 500;">Humidity</div>
    </div>
    """

def get_wind_compass(speed=12, angle=180):
    """Rotated Wind needle compass SVG."""
    return f"""
    <div style="text-align: center;">
        <svg width="90" height="90" viewBox="0 0 60 60">
            <circle cx="30" cy="30" r="25" fill="none" stroke="rgba(255,255,255,0.05)" stroke-width="4.5"/>
            <text x="30" y="14" text-anchor="middle" fill="#64748b" font-size="6" font-weight="700">N</text>
            <text x="30" y="52" text-anchor="middle" fill="#64748b" font-size="6" font-weight="700">S</text>
            <text x="48" y="32" text-anchor="middle" fill="#64748b" font-size="6" font-weight="700">E</text>
            <text x="12" y="32" text-anchor="middle" fill="#64748b" font-size="6" font-weight="700">W</text>
            <g transform="rotate({angle} 30 30)">
                <polygon points="30,16 34,35 30,30 26,35" fill="#f43f5e"/>
            </g>
            <text x="30" y="33" text-anchor="middle" fill="#fff" font-size="8" font-weight="700">{speed}</text>
        </svg>
        <div style="font-size: 0.8rem; color: #64748b; margin-top: 5px; font-weight: 500;">Wind Compass</div>
    </div>
    """

def get_login_left_illustration():
    """Generates the left side illustration for our premium split login screen."""
    return """
    <div class="login-left">
        <!-- Floating Blur Circles -->
        <div style="position: absolute; top: -10%; left: -10%; width: 250px; height: 250px; background: rgba(99, 102, 241, 0.15); filter: blur(80px); border-radius: 50%;"></div>
        <div style="position: absolute; bottom: -10%; right: -10%; width: 250px; height: 250px; background: rgba(168, 85, 247, 0.15); filter: blur(80px); border-radius: 50%;"></div>
        
        <div class="floating-icon" style="margin-bottom: 2rem;">
            <svg width="150" height="150" viewBox="0 0 100 100" fill="none" xmlns="http://www.w3.org/2000/svg">
                <circle cx="50" cy="45" r="20" fill="url(#sun-grad)" />
                <path d="M25 70 C25 55, 38 52, 45 55 C50 48, 65 48, 70 58 C78 58, 80 70, 72 72 L25 72 Z" fill="url(#cloud-grad)" opacity="0.95"/>
                <defs>
                    <linearGradient id="sun-grad" x1="30" y1="25" x2="70" y2="65" gradientUnits="userSpaceOnUse">
                        <stop stop-color="#fbbf24"/>
                        <stop offset="1" stop-color="#f97316"/>
                    </linearGradient>
                    <linearGradient id="cloud-grad" x1="25" y1="50" x2="80" y2="72" gradientUnits="userSpaceOnUse">
                        <stop stop-color="#818cf8"/>
                        <stop offset="1" stop-color="#38bdf8"/>
                    </linearGradient>
                </defs>
            </svg>
        </div>
        <h2 style="font-weight: 800; font-size: 2rem; margin: 0; text-align: center; background: linear-gradient(90deg, #818cf8 0%, #38bdf8 50%, #c084fc 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">Weather Activity Advisor</h2>
        <p style="color: #64748b; font-size: 1rem; text-align: center; max-width: 320px; line-height: 1.6; margin-top: 10px;">
            The next-generation AI planning core that aligns local meteorological indexes with daily productivity schedules.
        </p>
        <div style="display: flex; gap: 15px; margin-top: 1.5rem;">
            <span class="ai-badge">JWT Authentication</span>
            <span class="ai-badge">Llama 3.1 Reasoning</span>
        </div>
    </div>
    """

def get_floating_chat_assistant_html():
    """Generates JS-based togglable floating AI Chat overlay button and panel."""
    # We will return the button HTML and Javascript. 
    # Because Streamlit updates everything, we inject this on the main page to show a functional floating chat box.
    return """
    <!-- Floating Button -->
    <div id="ai-assistant-btn" class="floating-assistant-btn" onclick="toggleChatPanel()">
        <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="white" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">
            <path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"></path>
        </svg>
    </div>

    <!-- Chat Panel -->
    <div id="ai-chat-panel" style="position: fixed; bottom: 105px; right: 30px; width: 360px; height: 500px; background: rgba(13, 14, 24, 0.95); backdrop-filter: blur(20px); border: 1px solid rgba(99, 102, 241, 0.25); border-radius: 20px; box-shadow: 0 20px 50px rgba(0,0,0,0.6); z-index: 9998; display: none; flex-direction: column; overflow: hidden; transition: all 0.3s ease;">
        <!-- Header -->
        <div style="background: linear-gradient(135deg, #1e1b4b 0%, #030712 100%); padding: 1rem; display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid rgba(255,255,255,0.05);">
            <div style="display: flex; align-items: center; gap: 8px;">
                <div style="width: 10px; height: 10px; border-radius: 50%; background-color: #10b981; box-shadow: 0 0 8px #10b981;"></div>
                <span style="font-weight: 600; font-size: 0.95rem; color: #fff;">Llama 3.1 Copilot</span>
            </div>
            <button onclick="toggleChatPanel()" style="background: transparent; border: none; color: #94a3b8; font-size: 1.25rem; cursor: pointer; padding: 0;">✕</button>
        </div>
        
        <!-- Messages -->
        <div id="chat-messages" style="flex: 1; padding: 1rem; overflow-y: auto; display: flex; flex-direction: column; gap: 10px; font-size: 0.85rem; color: #cbd5e1;">
            <div style="background: rgba(255,255,255,0.03); border: 1px solid rgba(255,255,255,0.05); padding: 0.75rem; border-radius: 12px; max-width: 85%; align-self: flex-start; line-height: 1.45;">
                Hello Eswar! I am your AI Activity Copilot. Ask me anything about today's conditions or request custom activity adjustments!
            </div>
        </div>
        
        <!-- Input Form -->
        <div style="padding: 0.75rem; border-top: 1px solid rgba(255,255,255,0.05); background: rgba(0,0,0,0.2); display: flex; gap: 8px;">
            <input type="text" id="chat-input" placeholder="Type a message..." style="flex: 1; background: rgba(255,255,255,0.04); border: 1px solid rgba(255,255,255,0.1); border-radius: 8px; padding: 0.5rem 0.75rem; color: white; outline: none; font-size: 0.85rem;" onkeydown="checkSubmit(event)">
            <button onclick="sendChatMessage()" style="background: linear-gradient(135deg, #6366f1 0%, #a855f7 100%); border: none; border-radius: 8px; width: 32px; height: 32px; display: flex; justify-content: center; align-items: center; cursor: pointer; color: white;">
                ➔
            </button>
        </div>
    </div>

    <script>
    function toggleChatPanel() {
        const panel = document.getElementById('ai-chat-panel');
        if (panel.style.display === 'none' || panel.style.display === '') {
            panel.style.display = 'flex';
            setTimeout(() => {
                document.getElementById('chat-input').focus();
            }, 100);
        } else {
            panel.style.display = 'none';
        }
    }

    function checkSubmit(event) {
        if (event.key === 'Enter') {
            sendChatMessage();
        }
    }

    function sendChatMessage() {
        const input = document.getElementById('chat-input');
        const text = input.value.trim();
        if (text === '') return;

        // Append user message
        const messages = document.getElementById('chat-messages');
        const userDiv = document.createElement('div');
        userDiv.style.background = 'linear-gradient(135deg, rgba(99, 102, 241, 0.25) 0%, rgba(168, 85, 247, 0.25) 100%)';
        userDiv.style.border = '1px solid rgba(99, 102, 241, 0.4)';
        userDiv.style.padding = '0.75rem';
        userDiv.style.borderRadius = '12px';
        userDiv.style.maxWidth = '85%';
        userDiv.style.alignSelf = 'flex-end';
        userDiv.style.lineHeight = '1.45';
        userDiv.style.color = '#fff';
        userDiv.innerText = text;
        messages.appendChild(userDiv);
        
        input.value = '';
        messages.scrollTop = messages.scrollHeight;

        // Generate response
        setTimeout(() => {
            let reply = "I've analyzed that request. ";
            const lowerText = text.toLowerCase();
            
            if (lowerText.includes('rain') || lowerText.includes('umbrella')) {
                reply += "Currently, taking an umbrella is recommended for rainy thresholds. Outdoor rating drops to 45% during active precipitation. I suggest indoor alternatives like visiting the museum.";
            } else if (lowerText.includes('sunny') || lowerText.includes('hot')) {
                reply += "Under clear sunshine, UV levels can spike. Remember to wear SPF 50+ sunblock and stay hydrated. Excellent hours for jogging are before 10 AM or after 6 PM.";
            } else if (lowerText.includes('sport') || lowerText.includes('jog') || lowerText.includes('cycle')) {
                reply += "Excellent indices are computed for general cardio today. If wind speeds exceed 20 km/h, road cycling might suffer drag; hiking is favored instead.";
            } else if (lowerText.includes('hello') || lowerText.includes('hi')) {
                reply += "Hello! How can I assist you with your weather planning or outdoor schedules today?";
            } else {
                reply += "Based on current meteorological readings, the activity index is favorable at 75%. Safe driving speed is standard. Always pack correct thermal/outer layers.";
            }

            const aiDiv = document.createElement('div');
            aiDiv.style.background = 'rgba(255, 255, 255, 0.03)';
            aiDiv.style.border = '1px solid rgba(255, 255, 255, 0.05)';
            aiDiv.style.padding = '0.75rem';
            aiDiv.style.borderRadius = '12px';
            aiDiv.style.maxWidth = '85%';
            aiDiv.style.alignSelf = 'flex-start';
            aiDiv.style.lineHeight = '1.45';
            aiDiv.innerText = reply;
            
            messages.appendChild(aiDiv);
            messages.scrollTop = messages.scrollHeight;
        }, 1000);
    }
    </script>
    """

def get_command_palette_html():
    """Generates the Ctrl + K hotkey Command Palette overlay components and logic."""
    return """
    <div id="cmd-backdrop" class="cmd-palette-backdrop" style="display: none;" onclick="closeCmdPalette(event)">
        <div class="cmd-palette-card" onclick="event.stopPropagation()">
            <input type="text" id="cmd-search-input" class="cmd-input" placeholder="Type a command or city (e.g. London)..." onkeyup="filterCommands(event)">
            <div class="cmd-list" id="cmd-results-list">
                <div class="cmd-item" onclick="triggerCommand('dashboard')">
                    <span>🏠 Go to Dashboard</span>
                    <span class="cmd-shortcut">Ctrl + D</span>
                </div>
                <div class="cmd-item" onclick="triggerCommand('history')">
                    <span>⏳ View Search History</span>
                    <span class="cmd-shortcut">Ctrl + H</span>
                </div>
                <div class="cmd-item" onclick="triggerCommand('saved_cities')">
                    <span>📌 View Saved Cities</span>
                    <span class="cmd-shortcut">Ctrl + S</span>
                </div>
                <div class="cmd-item" onclick="triggerCommand('profile')">
                    <span>👤 View Profile</span>
                    <span class="cmd-shortcut">Ctrl + P</span>
                </div>
                <div class="cmd-item" onclick="triggerCommand('settings')">
                    <span>⚙️ Manage Settings</span>
                    <span class="cmd-shortcut">Ctrl + ,</span>
                </div>
                <div class="cmd-item" onclick="triggerCommand('search_london')">
                    <span>🔍 Quick Search: London</span>
                    <span class="cmd-shortcut">London</span>
                </div>
                <div class="cmd-item" onclick="triggerCommand('search_tokyo')">
                    <span>🔍 Quick Search: Tokyo</span>
                    <span class="cmd-shortcut">Tokyo</span>
                </div>
            </div>
            <div style="background: rgba(0,0,0,0.3); padding: 0.5rem 1.25rem; font-size: 0.7rem; color: #64748b; border-top: 1px solid rgba(255,255,255,0.05); display: flex; justify-content: space-between;">
                <span>Press ESC to close</span>
                <span>Weather Activity Advisor Core</span>
            </div>
        </div>
    </div>

    <!-- Hidden Streamlit link buttons that can be clicked from JS to navigate or search -->
    <div style="display:none;">
        <button id="btn-nav-dashboard" onclick="window.parent.postMessage({type: 'streamlit:setComponentValue', value: 'nav_dashboard'}, '*')"></button>
        <button id="btn-nav-history" onclick="window.parent.postMessage({type: 'streamlit:setComponentValue', value: 'nav_history'}, '*')"></button>
        <button id="btn-nav-saved" onclick="window.parent.postMessage({type: 'streamlit:setComponentValue', value: 'nav_saved'}, '*')"></button>
        <button id="btn-nav-profile" onclick="window.parent.postMessage({type: 'streamlit:setComponentValue', value: 'nav_profile'}, '*')"></button>
        <button id="btn-nav-settings" onclick="window.parent.postMessage({type: 'streamlit:setComponentValue', value: 'nav_settings'}, '*')"></button>
        <button id="btn-quick-london" onclick="window.parent.postMessage({type: 'streamlit:setComponentValue', value: 'search:London'}, '*')"></button>
        <button id="btn-quick-tokyo" onclick="window.parent.postMessage({type: 'streamlit:setComponentValue', value: 'search:Tokyo'}, '*')"></button>
    </div>

    <script>
    // Listen for Ctrl + K globally
    window.parent.document.addEventListener('keydown', function(e) {
        if ((e.ctrlKey || e.metaKey) && e.key === 'k') {
            e.preventDefault();
            showCmdPalette();
        }
        if (e.key === 'Escape') {
            hideCmdPalette();
        }
    });

    // Also listen locally within the iframe
    window.addEventListener('keydown', function(e) {
        if ((e.ctrlKey || e.metaKey) && e.key === 'k') {
            e.preventDefault();
            showCmdPalette();
        }
        if (e.key === 'Escape') {
            hideCmdPalette();
        }
    });

    function showCmdPalette() {
        const backdrop = document.getElementById('cmd-backdrop');
        backdrop.style.display = 'flex';
        setTimeout(() => {
            document.getElementById('cmd-search-input').focus();
        }, 100);
    }

    function hideCmdPalette() {
        document.getElementById('cmd-backdrop').style.display = 'none';
    }

    function closeCmdPalette(event) {
        hideCmdPalette();
    }

    function filterCommands(e) {
        if (e.key === 'Escape') {
            hideCmdPalette();
            return;
        }
        const val = e.target.value.toLowerCase();
        const items = document.querySelectorAll('.cmd-item');
        
        items.forEach(item => {
            const txt = item.innerText.toLowerCase();
            if (txt.includes(val)) {
                item.style.display = 'flex';
            } else {
                item.style.display = 'none';
            }
        });

        // If they hit Enter, run the first visible command or quick search
        if (e.key === 'Enter') {
            const visibleItems = Array.from(items).filter(i => i.style.display !== 'none');
            if (visibleItems.length > 0) {
                visibleItems[0].click();
            } else if (val.trim() !== '') {
                window.parent.location.search = '?search=' + encodeURIComponent(val.trim());
                hideCmdPalette();
            }
        }
    }

    function triggerCommand(cmd) {
        hideCmdPalette();
        if (cmd === 'dashboard') {
            window.parent.location.search = '?nav=dashboard';
        } else if (cmd === 'history') {
            window.parent.location.search = '?nav=history';
        } else if (cmd === 'saved_cities') {
            window.parent.location.search = '?nav=saved_cities';
        } else if (cmd === 'profile') {
            window.parent.location.search = '?nav=profile';
        } else if (cmd === 'settings') {
            window.parent.location.search = '?nav=settings';
        } else if (cmd === 'search_london') {
            window.parent.location.search = '?search=London';
        } else if (cmd === 'search_tokyo') {
            window.parent.location.search = '?search=Tokyo';
        }
    }
    </script>
    """

def get_weather_quote_widget():
    """Returns Today's Quote / Weather Facts widget."""
    quotes = [
        {"quote": "There is no such thing as bad weather, only different kinds of good weather.", "author": "John Ruskin"},
        {"quote": "In the depth of winter, I finally learned that within me there lay an invincible summer.", "author": "Albert Camus"},
        {"quote": "Sunshine is delicious, rain is refreshing, wind prepares us, snow is exhilarating.", "author": "John Ruskin"},
        {"quote": "For the man sound in body and serene of mind, there is no such thing as bad weather.", "author": "George Gissing"}
    ]
    # Determinsitc quote based on the current day of the year
    day_of_year = int(time.strftime("%j"))
    q = quotes[day_of_year % len(quotes)]
    
    return f"""
    <div class="glass-card" style="padding: 1.25rem;">
        <div style="font-size: 0.75rem; color: #818cf8; text-transform: uppercase; letter-spacing: 1.5px; font-weight: 700; margin-bottom: 8px;">Thought of the Day</div>
        <div style="font-style: italic; font-size: 0.9rem; line-height: 1.4; color: #e2e8f0;">"{q['quote']}"</div>
        <div style="font-size: 0.75rem; color: #64748b; text-align: right; margin-top: 6px; font-weight: 500;">— {q['author']}</div>
    </div>
    """

def get_weather_fact_widget():
    """Returns weather tips widget."""
    facts = [
        "A lightning bolt is 5 times hotter than the surface of the sun.",
        "Raindrops can fall at speeds of up to 22 miles per hour.",
        "Snowflakes aren't always unique; some matched crystals have been cataloged.",
        "The highest air temperature ever recorded on Earth was 56.7°C (134°F) in Death Valley."
    ]
    day_of_year = int(time.strftime("%j"))
    f = facts[(day_of_year + 1) % len(facts)]
    return f"""
    <div class="glass-card" style="padding: 1.25rem; margin-top: 1rem;">
        <div style="font-size: 0.75rem; color: #06b6d4; text-transform: uppercase; letter-spacing: 1.5px; font-weight: 700; margin-bottom: 8px;">Weather Intel Fact</div>
        <div style="font-size: 0.85rem; line-height: 1.4; color: #cbd5e1;">{f}</div>
    </div>
    """
