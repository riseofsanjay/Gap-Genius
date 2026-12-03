"""
Global CSS — injected on every page via inject_styles().
Covers sidebar, cards, buttons, chips, metrics, animations.
"""

import streamlit as st


GLOBAL_CSS = """
<style>

/* ── Google Font ─────────────────────────────────────────────────────────── */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

* { font-family: 'Inter', sans-serif !important; }

/* ── Sidebar ─────────────────────────────────────────────────────────────── */
[data-testid="stSidebar"] {
    background: linear-gradient(160deg,
        #0d0221 0%, #1a0533 20%,
        #16213e 45%, #0f3460 75%,
        #1a1a4e 100%) !important;
    border-right: 1px solid rgba(102,126,234,0.25) !important;
    box-shadow: 4px 0 24px rgba(0,0,0,0.4) !important;
}
[data-testid="stSidebar"] * { color: #e2e8ff !important; }
[data-testid="stSidebar"] hr {
    border: none !important;
    height: 1px !important;
    background: linear-gradient(90deg,
        transparent, rgba(102,126,234,0.5),
        rgba(167,139,250,0.5), transparent) !important;
    margin: 12px 0 !important;
}
[data-testid="stSidebar"] .stMarkdown p {
    font-size: 0.82rem !important;
    color: #a0aec0 !important;
    line-height: 1.5 !important;
}

/* Sidebar nav buttons */
[data-testid="stSidebar"] .stButton > button {
    background: rgba(255,255,255,0.04) !important;
    color: #c4cfff !important;
    border: 1px solid rgba(255,255,255,0.08) !important;
    border-radius: 12px !important;
    font-size: 0.82rem !important;
    font-weight: 700 !important;
    padding: 10px 16px !important;
    text-align: left !important;
    text-transform: uppercase !important;
    letter-spacing: 0.08em !important;
    transition: all 0.22s ease !important;
    backdrop-filter: blur(6px) !important;
}
[data-testid="stSidebar"] .stButton > button:hover {
    background: linear-gradient(135deg,
        rgba(102,126,234,0.28) 0%,
        rgba(167,139,250,0.22) 100%) !important;
    border-color: rgba(167,139,250,0.55) !important;
    color: #ffffff !important;
    transform: translateX(6px) !important;
    box-shadow: 0 0 18px rgba(102,126,234,0.35),
                inset 0 1px 0 rgba(255,255,255,0.1) !important;
}
[data-testid="stSidebar"] .stButton > button[kind="primary"] {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%) !important;
    color: white !important;
    border: none !important;
    font-weight: 700 !important;
    box-shadow: 0 4px 20px rgba(102,126,234,0.5) !important;
}
[data-testid="stSidebar"] .stButton > button[kind="primary"]:hover {
    transform: translateX(4px) scale(1.02) !important;
    box-shadow: 0 6px 28px rgba(118,75,162,0.65) !important;
}

/* ── Built-in Streamlit page navigation (stSidebarNav) ───────────────────── */
[data-testid="stSidebarNav"] {
    background: transparent !important;
    padding: 6px 0 !important;
}
[data-testid="stSidebarNav"]::before {
    content: "PAGES";
    display: block;
    padding: 4px 18px 6px;
    font-size: 0.62rem;
    font-weight: 800;
    letter-spacing: 0.14em;
    color: #4a5568;
    text-transform: uppercase;
}
[data-testid="stSidebarNav"] a {
    display: flex !important;
    align-items: center !important;
    padding: 9px 16px !important;
    margin: 3px 8px !important;
    border-radius: 10px !important;
    border: 1px solid rgba(255,255,255,0.06) !important;
    background: rgba(255,255,255,0.03) !important;
    text-decoration: none !important;
    transition: all 0.2s ease !important;
}
[data-testid="stSidebarNav"] a:hover {
    background: linear-gradient(135deg,
        rgba(102,126,234,0.28), rgba(167,139,250,0.22)) !important;
    border-color: rgba(167,139,250,0.5) !important;
    transform: translateX(5px) !important;
    box-shadow: 0 0 14px rgba(102,126,234,0.3) !important;
}
[data-testid="stSidebarNav"] a[aria-current="page"] {
    background: linear-gradient(135deg, #667eea, #764ba2) !important;
    border-color: rgba(167,139,250,0.6) !important;
    box-shadow: 0 4px 18px rgba(102,126,234,0.45) !important;
}
/* THE KEY RULE — uppercase all page link text */
[data-testid="stSidebarNav"] a span,
[data-testid="stSidebarNav"] span {
    text-transform: uppercase !important;
    font-weight: 700 !important;
    font-size: 0.78rem !important;
    letter-spacing: 0.08em !important;
    color: #c4cfff !important;
}
[data-testid="stSidebarNav"] a[aria-current="page"] span {
    color: #ffffff !important;
}

/* ── Main page background ─────────────────────────────────────────────────── */
.stApp {
    background: linear-gradient(135deg, #f5f7ff 0%, #f0f4ff 50%, #faf5ff 100%) !important;
}

/* ── Page title gradient text ─────────────────────────────────────────────── */
h1 {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    -webkit-background-clip: text !important;
    -webkit-text-fill-color: transparent !important;
    background-clip: text !important;
    font-weight: 800 !important;
}
h2 {
    color: #2d2d5e;
    font-weight: 700 !important;
}
h3 {
    color: #3a3a6e;
    font-weight: 600 !important;
}

/* ── Metric cards ─────────────────────────────────────────────────────────── */
div[data-testid="metric-container"] {
    background: linear-gradient(135deg, #ffffff 0%, #f0f4ff 100%) !important;
    border: 1px solid rgba(102,126,234,0.2) !important;
    border-radius: 16px !important;
    padding: 16px !important;
    box-shadow: 0 4px 20px rgba(102,126,234,0.12) !important;
    transition: transform 0.2s ease, box-shadow 0.2s ease !important;
}
div[data-testid="metric-container"]:hover {
    transform: translateY(-3px) !important;
    box-shadow: 0 8px 30px rgba(102,126,234,0.22) !important;
}
div[data-testid="metric-container"] [data-testid="stMetricValue"] {
    color: #667eea !important;
    font-weight: 800 !important;
    font-size: 1.8rem !important;
}
div[data-testid="metric-container"] [data-testid="stMetricLabel"] {
    color: #5a5a8a !important;
    font-weight: 600 !important;
}

/* ── Primary buttons ──────────────────────────────────────────────────────── */
.stButton > button[kind="primary"] {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%) !important;
    color: white !important;
    border: none !important;
    border-radius: 12px !important;
    font-weight: 600 !important;
    font-size: 0.92rem !important;
    padding: 10px 20px !important;
    box-shadow: 0 4px 15px rgba(102,126,234,0.45) !important;
    transition: all 0.3s ease !important;
}
.stButton > button[kind="primary"]:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 25px rgba(102,126,234,0.6) !important;
}

/* Secondary buttons */
.stButton > button[kind="secondary"] {
    background: white !important;
    color: #667eea !important;
    border: 2px solid #667eea !important;
    border-radius: 12px !important;
    font-weight: 600 !important;
    transition: all 0.25s ease !important;
}
.stButton > button[kind="secondary"]:hover {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%) !important;
    color: white !important;
    transform: translateY(-2px) !important;
}

/* ── Tabs ─────────────────────────────────────────────────────────────────── */
.stTabs [data-baseweb="tab-list"] {
    background: rgba(102,126,234,0.08) !important;
    border-radius: 12px !important;
    padding: 4px !important;
    gap: 4px !important;
}
.stTabs [data-baseweb="tab"] {
    border-radius: 10px !important;
    font-weight: 600 !important;
    color: #667eea !important;
    padding: 8px 20px !important;
    transition: all 0.2s ease !important;
}
.stTabs [aria-selected="true"] {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%) !important;
    color: white !important;
}

/* ── Expanders ────────────────────────────────────────────────────────────── */
.streamlit-expanderHeader {
    background: linear-gradient(135deg, #f0f4ff 0%, #f5f0ff 100%) !important;
    border-radius: 12px !important;
    font-weight: 600 !important;
    color: #4a4a8a !important;
    border: 1px solid rgba(102,126,234,0.2) !important;
    transition: all 0.2s ease !important;
}
.streamlit-expanderHeader:hover {
    background: linear-gradient(135deg, #e8eeff 0%, #ede8ff 100%) !important;
    border-color: #667eea !important;
}

/* ── Select boxes & inputs ────────────────────────────────────────────────── */
.stSelectbox > div > div {
    background: white !important;
    border: 2px solid rgba(102,126,234,0.25) !important;
    border-radius: 10px !important;
    transition: border-color 0.2s !important;
}
.stSelectbox > div > div:focus-within {
    border-color: #667eea !important;
    box-shadow: 0 0 0 3px rgba(102,126,234,0.15) !important;
}
.stTextInput > div > div > input {
    border: 2px solid rgba(102,126,234,0.25) !important;
    border-radius: 10px !important;
    transition: border-color 0.2s !important;
}
.stTextInput > div > div > input:focus {
    border-color: #667eea !important;
    box-shadow: 0 0 0 3px rgba(102,126,234,0.15) !important;
}

/* ── Sliders ──────────────────────────────────────────────────────────────── */
.stSlider [data-baseweb="slider"] div[role="slider"] {
    background: linear-gradient(135deg, #667eea, #764ba2) !important;
    border: 3px solid white !important;
    box-shadow: 0 2px 8px rgba(102,126,234,0.4) !important;
}

/* ── File uploader ────────────────────────────────────────────────────────── */
[data-testid="stFileUploader"] {
    background: linear-gradient(135deg, #f0f4ff, #f5f0ff) !important;
    border: 2px dashed #667eea !important;
    border-radius: 16px !important;
    padding: 20px !important;
    transition: all 0.3s ease !important;
}
[data-testid="stFileUploader"]:hover {
    background: linear-gradient(135deg, #e8eeff, #ede8ff) !important;
    border-color: #764ba2 !important;
    box-shadow: 0 4px 20px rgba(118,75,162,0.15) !important;
}

/* ── Info / Success / Warning / Error boxes ──────────────────────────────── */
.stAlert[data-baseweb="notification"] {
    border-radius: 12px !important;
    border-left-width: 5px !important;
}

/* ── Divider ──────────────────────────────────────────────────────────────── */
hr {
    background: linear-gradient(90deg, transparent, #667eea, #764ba2, transparent) !important;
    height: 2px !important;
    border: none !important;
    opacity: 0.4 !important;
}

/* ── Chat messages ────────────────────────────────────────────────────────── */
[data-testid="stChatMessage"] {
    border-radius: 16px !important;
    margin-bottom: 8px !important;
    border: 1px solid rgba(102,126,234,0.12) !important;
    box-shadow: 0 2px 12px rgba(102,126,234,0.08) !important;
}

/* ── Chat input ───────────────────────────────────────────────────────────── */
[data-testid="stChatInputContainer"] {
    background: white !important;
    border: 2px solid rgba(102,126,234,0.3) !important;
    border-radius: 16px !important;
    box-shadow: 0 4px 20px rgba(102,126,234,0.12) !important;
}

/* ── Download button ──────────────────────────────────────────────────────── */
.stDownloadButton > button {
    background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%) !important;
    color: white !important;
    border: none !important;
    border-radius: 10px !important;
    font-weight: 600 !important;
    box-shadow: 0 4px 15px rgba(17,153,142,0.35) !important;
    transition: all 0.3s ease !important;
}
.stDownloadButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 22px rgba(17,153,142,0.5) !important;
}

/* ── Multiselect chips ────────────────────────────────────────────────────── */
span[data-baseweb="tag"] {
    background: linear-gradient(135deg, #667eea, #764ba2) !important;
    border-radius: 20px !important;
    color: white !important;
}

/* ── Spinner ──────────────────────────────────────────────────────────────── */
.stSpinner > div {
    border-top-color: #667eea !important;
}

/* ── Fade-in animation for main content ──────────────────────────────────── */
.main .block-container {
    animation: fadeInUp 0.5s ease-out !important;
}
@keyframes fadeInUp {
    from { opacity: 0; transform: translateY(16px); }
    to   { opacity: 1; transform: translateY(0); }
}

/* ── Scrollbar ────────────────────────────────────────────────────────────── */
::-webkit-scrollbar { width: 6px; height: 6px; }
::-webkit-scrollbar-track { background: #f0f4ff; }
::-webkit-scrollbar-thumb {
    background: linear-gradient(180deg, #667eea, #764ba2);
    border-radius: 10px;
}

</style>
"""


def inject_styles():
    """Call once at the top of every page."""
    st.markdown(GLOBAL_CSS, unsafe_allow_html=True)


# ── Reusable colourful components ─────────────────────────────────────────────

def gradient_header(title: str, subtitle: str = "", icon: str = ""):
    st.markdown(f"""
<div style="background:linear-gradient(135deg,#667eea 0%,#764ba2 100%);
            border-radius:18px; padding:28px 32px; margin-bottom:20px;
            box-shadow:0 8px 32px rgba(102,126,234,0.35);">
  <div style="color:white; -webkit-text-fill-color:white !important;
              background:none !important; -webkit-background-clip:unset !important;
              background-clip:unset !important;
              margin:0; font-size:2rem; font-weight:800; line-height:1.2;">
    {icon} {title}
  </div>
  {"<p style='color:rgba(255,255,255,0.85);margin:8px 0 0;font-size:1rem;'>"+subtitle+"</p>" if subtitle else ""}
</div>""", unsafe_allow_html=True)


def stat_card(label: str, value: str, icon: str, color: str = "#667eea", bg: str = "#f0f4ff"):
    st.markdown(f"""
<div style="background:{bg}; border:1px solid {color}33;
            border-radius:16px; padding:18px 20px; text-align:center;
            box-shadow:0 4px 18px {color}22;
            transition:transform 0.2s ease;">
  <div style="font-size:2rem;">{icon}</div>
  <div style="font-size:1.7rem; font-weight:800; color:{color};">{value}</div>
  <div style="font-size:0.8rem; color:#666; font-weight:600; margin-top:2px;">{label}</div>
</div>""", unsafe_allow_html=True)


def skill_chip(skill: str, have: bool):
    if have:
        return (f'<span style="display:inline-block;background:linear-gradient(135deg,#11998e,#38ef7d);'
                f'color:white;border-radius:20px;padding:4px 14px;margin:3px;'
                f'font-size:0.82rem;font-weight:600;box-shadow:0 2px 8px rgba(17,153,142,0.3);">'
                f'✓ {skill}</span>')
    else:
        return (f'<span style="display:inline-block;background:linear-gradient(135deg,#ee0979,#ff6a00);'
                f'color:white;border-radius:20px;padding:4px 14px;margin:3px;'
                f'font-size:0.82rem;font-weight:600;box-shadow:0 2px 8px rgba(238,9,121,0.3);">'
                f'✗ {skill}</span>')


def course_card(title: str, platform: str, level: str):
    level_grad = {
        "Beginner":     ("linear-gradient(135deg,#11998e,#38ef7d)", "white"),
        "Intermediate": ("linear-gradient(135deg,#f7971e,#ffd200)", "white"),
        "Advanced":     ("linear-gradient(135deg,#ee0979,#ff6a00)", "white"),
    }.get(level, ("linear-gradient(135deg,#667eea,#764ba2)", "white"))

    return f"""
<div style="background:white; border-radius:14px; padding:14px 18px; margin-bottom:10px;
            box-shadow:0 4px 18px rgba(102,126,234,0.1);
            border-left:5px solid #667eea;
            transition:transform 0.2s ease;">
  <div style="font-weight:700; color:#2d2d5e; font-size:0.92rem;">{title}</div>
  <div style="color:#666; font-size:0.82rem; margin-top:4px;">🎓 {platform}</div>
  <div style="margin-top:6px;">
    <span style="background:{level_grad[0]}; color:{level_grad[1]};
                 padding:3px 12px; border-radius:20px; font-size:0.72rem; font-weight:700;">
      {level}
    </span>
  </div>
</div>"""


def progress_bar(match_pct: int, role: str):
    color = ("#11998e" if match_pct >= 70
             else "#f7971e" if match_pct >= 40
             else "#ee0979")
    grad  = ("linear-gradient(90deg,#11998e,#38ef7d)" if match_pct >= 70
             else "linear-gradient(90deg,#f7971e,#ffd200)" if match_pct >= 40
             else "linear-gradient(90deg,#ee0979,#ff6a00)")
    st.markdown(f"""
<div style="background:white; border-radius:14px; padding:16px 20px; margin:10px 0;
            box-shadow:0 4px 18px rgba(102,126,234,0.1);
            border:1px solid rgba(102,126,234,0.15);">
  <div style="display:flex; justify-content:space-between; margin-bottom:8px;">
    <span style="font-weight:700; color:#2d2d5e;">Resume Readiness for {role}</span>
    <span style="font-weight:800; color:{color}; font-size:1.1rem;">{match_pct}%</span>
  </div>
  <div style="background:#f0f0f8; border-radius:10px; height:14px; overflow:hidden;">
    <div style="background:{grad}; width:{match_pct}%; height:14px; border-radius:10px;
                transition:width 1s ease; box-shadow:0 2px 8px {color}66;">
    </div>
  </div>
</div>""", unsafe_allow_html=True)
