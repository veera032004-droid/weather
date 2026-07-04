"""
Build a presentation-ready Word document for Weather Activity Advisor.
Run: python build_doc.py
"""

import subprocess, sys

# Auto-install python-docx if missing
try:
    from docx import Document
except ImportError:
    subprocess.check_call([sys.executable, "-m", "pip", "install", "python-docx", "-q"])
    from docx import Document

from docx.shared import Inches, Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import os

# ─── Image paths ───────────────────────────────────────────────────────────────
BASE = r"C:\Users\tprav\.gemini\antigravity\brain\9d993d86-e1e8-4d81-ac9b-bc32f53d0958"
IMG = {
    "hld":      os.path.join(BASE, "hld_diagram_1782749310605.png"),
    "lld":      os.path.join(BASE, "lld_multiagent_diagram_1782749331981.png"),
    "workflow": os.path.join(BASE, "workflow_diagram_1782749353066.png"),
    "ui":       os.path.join(BASE, "app_ui_screenshot_1782749376417.png"),
    "login":    os.path.join(BASE, "login_ui_screenshot_1782749398908.png"),
}
OUT = r"C:\Users\tprav\.gemini\antigravity\scratch\weather_advisor\WeatherActivityAdvisor_Report.docx"

# ─── Colours ───────────────────────────────────────────────────────────────────
INDIGO   = RGBColor(0x63, 0x66, 0xF1)
PURPLE   = RGBColor(0xA8, 0x55, 0xF7)
CYAN     = RGBColor(0x06, 0xB6, 0xD4)
WHITE    = RGBColor(0xFF, 0xFF, 0xFF)
DARK_BG  = RGBColor(0x0F, 0x10, 0x20)
DARK2    = RGBColor(0x1E, 0x22, 0x3A)
LIGHT_TXT= RGBColor(0x94, 0xA3, 0xB8)
GREEN    = RGBColor(0x10, 0xB9, 0x81)
AMBER    = RGBColor(0xF5, 0x9E, 0x0B)
RED      = RGBColor(0xEF, 0x44, 0x44)

# ─── Helpers ───────────────────────────────────────────────────────────────────
def set_cell_bg(cell, hex_color):
    """Set table cell background colour."""
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), hex_color)
    tcPr.append(shd)

def set_para_shading(para, hex_color):
    pPr = para._p.get_or_add_pPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), hex_color)
    pPr.append(shd)

def add_page_break(doc):
    doc.add_page_break()

def heading(doc, text, level=1, color=None, center=False):
    p = doc.add_heading(text, level=level)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER if center else WD_ALIGN_PARAGRAPH.LEFT
    for run in p.runs:
        if color:
            run.font.color.rgb = color
        run.font.bold = True
    return p

def body(doc, text, color=None, bold=False, italic=False, size=11, indent=False):
    p = doc.add_paragraph()
    if indent:
        p.paragraph_format.left_indent = Inches(0.3)
    run = p.add_run(text)
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic
    if color:
        run.font.color.rgb = color
    return p

def bullet(doc, text, color=None, indent_level=0):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.left_indent = Inches(0.3 + indent_level * 0.2)
    run = p.add_run(text)
    run.font.size = Pt(11)
    if color:
        run.font.color.rgb = color
    return p

def section_divider(doc, title, bg_hex="1E223A", fg=WHITE):
    """A full-width coloured section title bar."""
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(14)
    p.paragraph_format.space_after  = Pt(6)
    set_para_shading(p, bg_hex)
    run = p.add_run(f"  {title}  ")
    run.font.size = Pt(13)
    run.font.bold = True
    run.font.color.rgb = fg
    return p

def add_img(doc, key, width=Inches(6.0), caption=None):
    path = IMG.get(key)
    if path and os.path.exists(path):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run()
        run.add_picture(path, width=width)
    if caption:
        cp = doc.add_paragraph(caption)
        cp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for run in cp.runs:
            run.font.size = Pt(9)
            run.font.italic = True
            run.font.color.rgb = LIGHT_TXT

def kv_table(doc, rows_data, col1_w=Inches(2.0), col2_w=Inches(4.4)):
    """Two-column key-value table."""
    tbl = doc.add_table(rows=len(rows_data), cols=2)
    tbl.style = 'Table Grid'
    for i, (k, v) in enumerate(rows_data):
        r = tbl.rows[i]
        r.cells[0].text = k
        r.cells[1].text = v
        set_cell_bg(r.cells[0], "1E223A")
        for para in r.cells[0].paragraphs:
            for run in para.runs:
                run.font.bold = True
                run.font.color.rgb = CYAN
                run.font.size = Pt(10)
        for para in r.cells[1].paragraphs:
            for run in para.runs:
                run.font.size = Pt(10)
    tbl.columns[0].width = col1_w
    tbl.columns[1].width = col2_w
    return tbl

# ─── BUILD DOCUMENT ────────────────────────────────────────────────────────────
doc = Document()

# Page margins
for section in doc.sections:
    section.top_margin    = Cm(2.0)
    section.bottom_margin = Cm(2.0)
    section.left_margin   = Cm(2.5)
    section.right_margin  = Cm(2.5)

# Default font
doc.styles['Normal'].font.name = 'Calibri'
doc.styles['Normal'].font.size = Pt(11)

# ══════════════════════════════════════════════════════════════════════
# COVER PAGE
# ══════════════════════════════════════════════════════════════════════
doc.add_paragraph()
doc.add_paragraph()
doc.add_paragraph()

title_p = doc.add_paragraph()
title_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
title_run = title_p.add_run("🌤  Weather Activity Advisor")
title_run.font.size = Pt(32)
title_run.font.bold = True
title_run.font.color.rgb = INDIGO

sub_p = doc.add_paragraph()
sub_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
sub_run = sub_p.add_run("AI-Powered Multi-Agent Weather Intelligence Platform")
sub_run.font.size = Pt(16)
sub_run.font.color.rgb = PURPLE

doc.add_paragraph()

desc_p = doc.add_paragraph()
desc_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
desc_run = desc_p.add_run(
    "A premium SaaS prototype leveraging Llama 3.1 (via Ollama) and a four-layer\n"
    "multi-agent orchestration pipeline to deliver intelligent, context-aware\n"
    "weather activity recommendations in real time."
)
desc_run.font.size = Pt(12)
desc_run.font.color.rgb = LIGHT_TXT

doc.add_paragraph()
doc.add_paragraph()

meta_tbl = doc.add_table(rows=4, cols=2)
meta_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
meta_data = [
    ("Project Name",  "Weather Activity Advisor"),
    ("Version",       "v1.2 — Demo Build"),
    ("Technology",    "FastAPI · Streamlit · Llama 3.1 · OpenWeatherMap"),
    ("Prepared By",   "Eswar  |  AI SaaS Prototype — 2026"),
]
for i, (k, v) in enumerate(meta_data):
    row = meta_tbl.rows[i]
    row.cells[0].text = k
    row.cells[1].text = v
    set_cell_bg(row.cells[0], "0F1020")
    set_cell_bg(row.cells[1], "1E223A")
    for para in row.cells[0].paragraphs:
        for run in para.runs:
            run.font.bold = True
            run.font.color.rgb = CYAN
            run.font.size = Pt(11)
    for para in row.cells[1].paragraphs:
        for run in para.runs:
            run.font.color.rgb = WHITE
            run.font.size = Pt(11)

add_page_break(doc)

# ══════════════════════════════════════════════════════════════════════
# 1. OBJECTIVE
# ══════════════════════════════════════════════════════════════════════
section_divider(doc, "1.  OBJECTIVE", "6366F1")
body(doc,
    "The objective of the Weather Activity Advisor is to build a next-generation, "
    "AI-powered SaaS platform that intelligently analyses real-time meteorological data "
    "and translates it into actionable, human-centric activity recommendations. "
    "The system is designed to go beyond traditional weather applications by integrating "
    "a multi-agent AI reasoning pipeline powered by Llama 3.1, enabling nuanced, "
    "context-aware suggestions for outdoor and indoor activities, safety precautions, "
    "clothing choices, and travel conditions.",
    size=11
)
doc.add_paragraph()
body(doc, "Core Objectives:", bold=True, color=INDIGO)
for obj in [
    "Deliver real-time, AI-synthesised weather intelligence via a premium SaaS dashboard.",
    "Implement a four-layer multi-agent orchestration pipeline for structured reasoning.",
    "Provide personalised activity scores, risk assessments, and health advisories.",
    "Offer an enterprise-grade UI comparable to Linear, Notion AI, and Perplexity AI.",
    "Demonstrate the integration of Large Language Models (LLMs) in domain-specific planning.",
]:
    bullet(doc, obj)

add_page_break(doc)

# ══════════════════════════════════════════════════════════════════════
# 2. PROBLEM STATEMENT
# ══════════════════════════════════════════════════════════════════════
section_divider(doc, "2.  PROBLEM STATEMENT", "A855F7")
body(doc,
    "Traditional weather applications provide raw meteorological data — temperature, "
    "humidity, precipitation probabilities — without translating this information into "
    "practical, personalised guidance. Users are forced to independently interpret "
    "weather parameters and decide whether conditions are suitable for activities "
    "such as running, hiking, beach visits, or outdoor events.",
    size=11
)
doc.add_paragraph()
body(doc, "Key Gaps Identified:", bold=True, color=PURPLE)
for gap in [
    "No contextual intelligence: Raw data with no human-centric interpretation.",
    "No activity scoring: Cannot quantify suitability for specific activities (e.g., 'Is today a 90% jogging day?').",
    "No health or safety advisories: UV index, pollen, or frostbite warnings are rarely surfaced.",
    "No personalisation: Generic forecasts with no user preference learning.",
    "No AI synthesis: No LLM-powered summary that explains conditions in natural language.",
    "Poor UX: Most weather apps have outdated, non-interactive interfaces.",
]:
    bullet(doc, gap, color=RED if "No" in gap else None)
doc.add_paragraph()
body(doc,
    "Weather Activity Advisor addresses all these gaps by combining real-time weather APIs "
    "with a structured multi-agent AI reasoning pipeline, delivering rich, narrative "
    "summaries and granular suitability scores through a premium dark-mode dashboard.",
    size=11, bold=True
)

add_page_break(doc)

# ══════════════════════════════════════════════════════════════════════
# 3. REQUIREMENTS
# ══════════════════════════════════════════════════════════════════════
section_divider(doc, "3.  SYSTEM REQUIREMENTS", "06B6D4")

body(doc, "3.1  Functional Requirements", bold=True, color=CYAN, size=12)
doc.add_paragraph()
func_reqs = [
    ("FR-01", "User Authentication",       "Secure JWT-based login, registration, and password reset."),
    ("FR-02", "City Weather Search",        "Accept city name input and retrieve live meteorological data."),
    ("FR-03", "Multi-Agent Pipeline",       "Execute four sequential AI agents per search request."),
    ("FR-04", "Activity Scoring",           "Compute suitability scores (0–100%) for 6+ activity categories."),
    ("FR-05", "AI Summary Generation",      "Use Llama 3.1 to generate a natural-language executive summary."),
    ("FR-06", "7-Day Forecast Display",     "Render an iPhone-style 7-day forecast with range bars."),
    ("FR-07", "Hourly Forecast Display",    "Show scrollable hourly weather icons and temperatures."),
    ("FR-08", "Risk & Alert System",        "Surface weather warnings, UV alerts, and storm advisories."),
    ("FR-09", "Clothing & Health Tips",     "Provide context-aware clothing, driving, and health recommendations."),
    ("FR-10", "Search History",             "Persist and display recent city search sessions."),
    ("FR-11", "Saved Cities",               "Allow users to pin favourite cities for quick access."),
    ("FR-12", "AI Chat Copilot",            "Floating chat interface powered by LLM for Q&A."),
    ("FR-13", "Command Palette (⌘K)",        "Keyboard-driven navigation and quick city search."),
    ("FR-14", "User Profile & Settings",    "Profile management and API key configuration."),
]
tbl = doc.add_table(rows=1+len(func_reqs), cols=3)
tbl.style = 'Table Grid'
headers = ["ID", "Feature", "Description"]
for j, h in enumerate(headers):
    tbl.rows[0].cells[j].text = h
    set_cell_bg(tbl.rows[0].cells[j], "0F1020")
    for para in tbl.rows[0].cells[j].paragraphs:
        for run in para.runs:
            run.font.bold = True
            run.font.color.rgb = CYAN
            run.font.size = Pt(10)
for i, (rid, feat, desc) in enumerate(func_reqs):
    row = tbl.rows[i+1]
    row.cells[0].text = rid
    row.cells[1].text = feat
    row.cells[2].text = desc
    set_cell_bg(row.cells[0], "1E223A")
    for para in row.cells[0].paragraphs:
        for run in para.runs:
            run.font.bold = True
            run.font.color.rgb = INDIGO
            run.font.size = Pt(9)
    for k in [1, 2]:
        for para in row.cells[k].paragraphs:
            for run in para.runs:
                run.font.size = Pt(9)
tbl.columns[0].width = Inches(0.7)
tbl.columns[1].width = Inches(1.9)
tbl.columns[2].width = Inches(3.8)

doc.add_paragraph()
body(doc, "3.2  Non-Functional Requirements", bold=True, color=CYAN, size=12)
for nfr in [
    "Performance: AI pipeline response time < 5 seconds per query.",
    "Scalability: RESTful API architecture supports horizontal scaling.",
    "Security: All endpoints require JWT bearer token authentication.",
    "Usability: Dashboard must be operable with zero documentation.",
    "Availability: Target 99.5% uptime; graceful error handling for all external APIs.",
    "Compatibility: Runs in any modern Chromium/Firefox browser without plugins.",
    "Portability: Prototype ships as a single self-contained HTML file.",
]:
    bullet(doc, nfr)

add_page_break(doc)

# ══════════════════════════════════════════════════════════════════════
# 4. HIGH-LEVEL ARCHITECTURE
# ══════════════════════════════════════════════════════════════════════
section_divider(doc, "4.  HIGH-LEVEL ARCHITECTURE (HLD)", "6366F1")
body(doc,
    "The system is structured into three distinct tiers following a classic client-server model, "
    "extended with an AI inference layer. The User Layer communicates exclusively with the "
    "Application Layer via RESTful HTTP. The Application Layer hosts the FastAPI backend, "
    "the multi-agent orchestrator, and the Streamlit/HTML frontend. "
    "The Data & AI Layer provides weather telemetry (OpenWeatherMap) and LLM inference (Ollama/Llama 3.1).",
    size=11
)
doc.add_paragraph()
add_img(doc, "hld", width=Inches(6.2), caption="Figure 1 — High-Level Architecture: Three-Tier System Design")

add_page_break(doc)

body(doc, "Tier Breakdown:", bold=True, color=INDIGO)
kv_table(doc, [
    ("User Layer",        "Web Browser / HTML Client. Sends HTTP requests, renders the UI. No server dependency in demo mode."),
    ("Application Layer", "FastAPI Backend (REST API), Multi-Agent Orchestrator (Python agents), Streamlit/HTML Frontend."),
    ("Data / AI Layer",   "OpenWeatherMap REST API (weather telemetry), Ollama + Llama 3.1 (LLM inference), SQLite (persistence)."),
    ("Communication",     "REST over HTTP/HTTPS between layers. Agent-to-agent: in-process Python function calls with JSON payloads."),
    ("Auth",              "JWT Bearer Token generated on login, validated per request by FastAPI middleware."),
])

add_page_break(doc)

# ══════════════════════════════════════════════════════════════════════
# 5. LOW-LEVEL ARCHITECTURE
# ══════════════════════════════════════════════════════════════════════
section_divider(doc, "5.  LOW-LEVEL ARCHITECTURE (LLD) — Multi-Agent Pipeline", "A855F7")
body(doc,
    "The core intelligence of the system is implemented as a sequential four-agent pipeline. "
    "Each agent is a discrete Python class with a single responsibility. "
    "The Orchestrator invokes agents in order, passing the output of each as input to the next.",
    size=11
)
doc.add_paragraph()
add_img(doc, "lld", width=Inches(6.2), caption="Figure 2 — Low-Level Architecture: Four-Agent Intelligence Pipeline")

doc.add_paragraph()
body(doc, "Agent Specifications:", bold=True, color=PURPLE)
agent_data = [
    ("Agent 1: Weather Fetcher",     "Parses city input → calls OWM REST API → normalises JSON response → resolves coordinates.",              "Raw Weather JSON"),
    ("Agent 2: Intelligence Agent",  "Consumes weather JSON → computes UV risk, comfort index, wind scores, precipitation probability.",       "Scored Metric Object"),
    ("Agent 3: Activity Planner",    "Maps scored metrics → ranks activity categories → generates clothing, driving, health tip strings.",      "Structured Activity Plan"),
    ("Agent 4: Response Generator",  "Builds Llama 3.1 prompt from plan → calls Ollama API → parses LLM response → returns final summary.",   "NLP Summary + JSON Report"),
]
tbl2 = doc.add_table(rows=1+len(agent_data), cols=3)
tbl2.style = 'Table Grid'
for j, h in enumerate(["Agent", "Responsibilities", "Output"]):
    tbl2.rows[0].cells[j].text = h
    set_cell_bg(tbl2.rows[0].cells[j], "0F1020")
    for para in tbl2.rows[0].cells[j].paragraphs:
        for run in para.runs:
            run.font.bold = True
            run.font.color.rgb = PURPLE
            run.font.size = Pt(10)
for i, (ag, resp, out) in enumerate(agent_data):
    row = tbl2.rows[i+1]
    row.cells[0].text = ag
    row.cells[1].text = resp
    row.cells[2].text = out
    set_cell_bg(row.cells[0], "1E223A")
    for para in row.cells[0].paragraphs:
        for run in para.runs:
            run.font.bold = True
            run.font.color.rgb = CYAN
            run.font.size = Pt(9)
    for k in [1, 2]:
        for para in row.cells[k].paragraphs:
            for run in para.runs:
                run.font.size = Pt(9)
tbl2.columns[0].width = Inches(1.6)
tbl2.columns[1].width = Inches(3.0)
tbl2.columns[2].width = Inches(1.8)

add_page_break(doc)

# ══════════════════════════════════════════════════════════════════════
# 6. APPLICATION WORKFLOW
# ══════════════════════════════════════════════════════════════════════
section_divider(doc, "6.  APPLICATION WORKFLOW DIAGRAM", "06B6D4")
body(doc,
    "The following diagram illustrates the end-to-end request lifecycle — "
    "from user authentication through pipeline execution to dashboard rendering.",
    size=11
)
doc.add_paragraph()
add_img(doc, "workflow", width=Inches(5.5), caption="Figure 3 — Application Workflow: End-to-End Request Lifecycle")

doc.add_paragraph()
body(doc, "Workflow Steps:", bold=True, color=CYAN)
steps = [
    ("Step 1 — App Launch",        "User opens index.html in a browser. Particle animation and gradient mesh initialise."),
    ("Step 2 — Authentication",    "User enters credentials. JWT session is created and stored. Dashboard unlocks."),
    ("Step 3 — City Search",       "User types a city name or selects a quick chip. Multi-agent pipeline is triggered."),
    ("Step 4 — Agent 1 (Fetch)",   "WeatherFetcherAgent calls OWM API, parses and normalises the meteorological payload."),
    ("Step 5 — Agent 2 (Score)",   "IntelligenceAgent computes suitability scores for outdoor, picnic, jogging, cycling, beach, hiking."),
    ("Step 6 — Agent 3 (Plan)",    "ActivityPlannerAgent maps scores to human-readable recommendations and safety tips."),
    ("Step 7 — Agent 4 (Generate)","ResponseGeneratorAgent builds a prompt, calls Llama 3.1, and returns a polished summary."),
    ("Step 8 — Render",            "Frontend renders weather hero card, metrics grid, iPhone forecast, AI panel, and tip cards."),
    ("Step 9 — User Actions",      "User may pin a city, view history, export report, or query the AI Chat Copilot."),
]
for label, desc in steps:
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Inches(0.2)
    p.paragraph_format.space_after = Pt(2)
    run1 = p.add_run(f"{label}: ")
    run1.font.bold = True
    run1.font.color.rgb = INDIGO
    run1.font.size = Pt(10)
    run2 = p.add_run(desc)
    run2.font.size = Pt(10)

add_page_break(doc)

# ══════════════════════════════════════════════════════════════════════
# 7. MULTI-AGENT DESIGN
# ══════════════════════════════════════════════════════════════════════
section_divider(doc, "7.  MULTI-AGENT DESIGN & ORCHESTRATION", "6366F1")
body(doc,
    "The multi-agent architecture follows the Sequential Pipeline pattern — "
    "a proven design in LLM-integrated systems where each agent has a bounded, "
    "testable responsibility and hands off a structured payload to the next agent. "
    "This ensures modularity, independent testability, and clean separation of concerns.",
    size=11
)
doc.add_paragraph()

body(doc, "Design Principles:", bold=True, color=INDIGO)
for dp in [
    "Single Responsibility: Each agent performs exactly one logical function.",
    "Structured IO: Agents communicate via typed Python dataclasses / JSON dicts.",
    "Failure Isolation: Each agent has independent error handling; pipeline degrades gracefully.",
    "LLM at Boundary: The LLM is invoked only at the final synthesis step to control latency and cost.",
    "Stateless Agents: Agents hold no session state; all context is passed via the payload.",
    "Extensible Pipeline: New agents (e.g., a Personalisation Agent) can be inserted with zero refactoring.",
]:
    bullet(doc, dp)

doc.add_paragraph()
body(doc, "Agent Communication Pattern:", bold=True, color=INDIGO)
body(doc,
    "User Input  →  [Orchestrator]  →  Agent1.run(city)  →  Agent2.run(weather_data)  →  "
    "Agent3.run(scored_metrics)  →  Agent4.run(activity_plan)  →  Final JSON Response",
    bold=True, color=CYAN, size=10
)
doc.add_paragraph()

body(doc, "Scoring Algorithm (Agent 2):", bold=True, color=INDIGO)
body(doc,
    "Each activity score is computed as a weighted sum of meteorological indices. "
    "For example, the Outdoor Rating is calculated as:",
    size=11
)
body(doc,
    "  Outdoor Score = (0.4 × temp_comfort) + (0.25 × sky_clarity) + "
    "(0.2 × wind_factor) + (0.15 × precipitation_penalty)",
    bold=True, color=CYAN, size=10, indent=True
)
body(doc,
    "Each factor is normalised to [0, 100]. "
    "The final score gates the activity recommendations in Agent 3 "
    "(scores below 40 trigger indoor alternative suggestions).",
    size=11
)
doc.add_paragraph()
body(doc, "LLM Prompt Design (Agent 4):", bold=True, color=INDIGO)
body(doc,
    "Agent 4 constructs a structured prompt that includes the city, weather condition, "
    "top activity scores, and risk level. Llama 3.1 is instructed via a system message "
    "to act as an 'expert meteorological activity advisor' and return a concise, "
    "professional executive summary in plain English. The response is parsed and "
    "displayed verbatim in the AI panel on the dashboard.",
    size=11
)

add_page_break(doc)

# ══════════════════════════════════════════════════════════════════════
# 8. UI/UX DESIGN
# ══════════════════════════════════════════════════════════════════════
section_divider(doc, "8.  UI / UX DESIGN & APPLICATION SCREENS", "A855F7")
body(doc,
    "The frontend is architected as a single-page application (SPA) within a standalone HTML file. "
    "The design philosophy is inspired by premium AI tools like Linear, Notion AI, and Perplexity. "
    "Every component uses glassmorphism, indigo/purple/cyan gradients, "
    "micro-animations, and floating blur effects to create a futuristic, premium feel.",
    size=11
)

# App link
doc.add_paragraph()
body(doc, "🔗  Application File:", bold=True, color=CYAN)
link_p = doc.add_paragraph()
link_p.paragraph_format.left_indent = Inches(0.3)
link_run = link_p.add_run(
    r"file:///C:/Users/tprav/.gemini/antigravity/scratch/weather_advisor/index.html"
)
link_run.font.size = Pt(10)
link_run.font.color.rgb = INDIGO
link_run.font.bold = True

body(doc, "Demo Credentials:", bold=True, color=CYAN)
kv_table(doc, [("Username", "eswar"), ("Password", "demo1234")], col1_w=Inches(1.5), col2_w=Inches(2.0))

doc.add_paragraph()
body(doc, "8.1  Login Page", bold=True, color=PURPLE, size=12)
body(doc,
    "Split-screen design: The left panel features a glowing weather SVG, brand title, "
    "and AI badge pills. The right panel contains a glass-styled login form with "
    "JWT authentication feedback.",
    size=11
)
add_img(doc, "login", width=Inches(6.0), caption="Figure 4 — Login Page: Split-screen glassmorphic auth UI")

add_page_break(doc)

body(doc, "8.2  Main Dashboard", bold=True, color=PURPLE, size=12)
body(doc,
    "The dashboard is divided into a fixed sidebar (navigation, weather widgets, quote) "
    "and a scrollable main area with: search hero, agent pipeline visualiser, "
    "weather hero card, AI synthesis panel, metrics grid, iPhone-style forecast, "
    "and the right-column tip cards.",
    size=11
)
add_img(doc, "ui", width=Inches(6.2), caption="Figure 5 — Main Dashboard: Full weather intelligence report view")

doc.add_paragraph()
body(doc, "8.3  Key UI Components", bold=True, color=PURPLE, size=12)
ui_comps = [
    ("Search Hero",            "Glassmorphic search bar with quick city chips and unit selector (°C / °F)."),
    ("Agent Pipeline Visual",  "Animated 4-step circle flow with glowing active state and progress bar."),
    ("Weather Hero Card",      "Condition-themed gradient card (sunny/rainy/stormy/snowy) with floating emoji."),
    ("AI Synthesis Panel",     "Purple-bordered glass card with LLM summary, activity list, and confidence bar."),
    ("Metrics Grid",           "8-cell dark glass grid: Wind, UV, Visibility, Pressure, Sunrise, Sunset, Pollen, AQI."),
    ("Hourly Forecast",        "Horizontally scrollable iPhone-style row: Time → Emoji → Temperature."),
    ("7-Day Forecast",         "iPhone Weather-style list: Day | Emoji+Precip% | Min Temp | Range Bar | Max Temp."),
    ("Tip Cards (Right Col)",  "Frosted glass cards for Clothing, Driving, and Health advisories — stacked in right panel."),
    ("AI Chat Copilot",        "Floating bottom-right bubble opens a chat panel with Llama 3.1 contextual responses."),
    ("Command Palette (⌘K)",   "Full-screen modal with keyboard navigation for instant page/city switching."),
    ("Notification Centre",    "Dropdown bell icon with live storm warnings, UV alerts, and system status."),
]
tbl3 = doc.add_table(rows=1+len(ui_comps), cols=2)
tbl3.style = 'Table Grid'
for j, h in enumerate(["Component", "Description"]):
    tbl3.rows[0].cells[j].text = h
    set_cell_bg(tbl3.rows[0].cells[j], "0F1020")
    for para in tbl3.rows[0].cells[j].paragraphs:
        for run in para.runs:
            run.font.bold = True
            run.font.color.rgb = PURPLE
            run.font.size = Pt(10)
for i, (comp, desc) in enumerate(ui_comps):
    row = tbl3.rows[i+1]
    row.cells[0].text = comp
    row.cells[1].text = desc
    set_cell_bg(row.cells[0], "1E223A")
    for para in row.cells[0].paragraphs:
        for run in para.runs:
            run.font.bold = True
            run.font.color.rgb = CYAN
            run.font.size = Pt(9)
    for para in row.cells[1].paragraphs:
        for run in para.runs:
            run.font.size = Pt(9)
tbl3.columns[0].width = Inches(1.9)
tbl3.columns[1].width = Inches(4.5)

add_page_break(doc)

# ══════════════════════════════════════════════════════════════════════
# 9. TECH STACK SUMMARY
# ══════════════════════════════════════════════════════════════════════
section_divider(doc, "9.  TECHNOLOGY STACK", "06B6D4")
kv_table(doc, [
    ("Frontend",         "HTML5, Vanilla CSS (Glassmorphism), JavaScript ES6+, Chart.js"),
    ("Backend",          "Python 3.11, FastAPI, Uvicorn, Pydantic v2"),
    ("AI / LLM",         "Ollama runtime, Llama 3.1 (8B parameter model)"),
    ("Weather Data",     "OpenWeatherMap REST API (current weather + forecast endpoints)"),
    ("Auth",             "JWT (python-jose), Passlib bcrypt for password hashing"),
    ("Database",         "SQLite via SQLAlchemy ORM"),
    ("Fonts / Design",   "Google Fonts (Outfit), CSS custom properties, backdrop-filter blur"),
    ("Deployment",       "Single-file HTML prototype; full build: Docker-ready FastAPI + Streamlit"),
])

add_page_break(doc)

# ══════════════════════════════════════════════════════════════════════
# 10. CONCLUSION
# ══════════════════════════════════════════════════════════════════════
section_divider(doc, "10.  CONCLUSION & FUTURE SCOPE", "6366F1")
body(doc,
    "Weather Activity Advisor successfully demonstrates the viability of a multi-agent LLM "
    "orchestration architecture for domain-specific, real-world planning applications. "
    "The prototype delivers a premium, production-grade user experience with all core "
    "intelligence features operational in a single portable HTML file.",
    size=11
)
doc.add_paragraph()
body(doc, "Future Enhancements:", bold=True, color=INDIGO)
for fe in [
    "Live OWM API integration with real-time weather data (production build).",
    "Personalisation Agent: Learn user preferences over time via feedback loops.",
    "Mobile PWA: Convert to a Progressive Web App for offline capability.",
    "Push Notifications: Server-sent storm and UV alerts via WebSockets.",
    "Multi-city Comparison: Side-by-side AI analysis for trip planning.",
    "Voice Interface: Integrate Whisper ASR for hands-free city search.",
    "Calendar Integration: Export AI activity plans to Google Calendar.",
]:
    bullet(doc, fe, color=GREEN)

doc.add_paragraph()
doc.add_paragraph()
final_p = doc.add_paragraph()
final_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
final_run = final_p.add_run("— End of Document —")
final_run.font.size = Pt(11)
final_run.font.italic = True
final_run.font.color.rgb = LIGHT_TXT

# ─── SAVE ──────────────────────────────────────────────────────────────────────
doc.save(OUT)
print(f"\n✅  Document saved successfully!\n📄  Path: {OUT}\n")
