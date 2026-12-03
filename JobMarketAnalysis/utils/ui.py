"""
Shared UI helpers used across all pages.
"""

import streamlit as st


# ── Color palette for avatars ─────────────────────────────────────────────────
_AVATAR_COLORS = [
    "linear-gradient(135deg,#667eea,#764ba2)",
    "linear-gradient(135deg,#f093fb,#f5576c)",
    "linear-gradient(135deg,#4facfe,#00f2fe)",
    "linear-gradient(135deg,#43e97b,#38f9d7)",
    "linear-gradient(135deg,#fa709a,#fee140)",
    "linear-gradient(135deg,#a18cd1,#fbc2eb)",
]


def _avatar_bg(email: str) -> str:
    return _AVATAR_COLORS[sum(ord(c) for c in email) % len(_AVATAR_COLORS)]


def _info_chip(icon: str, label: str, value: str, color: str = "#667eea") -> str:
    return f"""
<div style="display:flex;align-items:center;gap:10px;
            background:rgba(255,255,255,0.05);
            border:1px solid rgba(255,255,255,0.08);
            border-radius:10px;padding:8px 12px;margin:5px 0;">
  <span style="font-size:1rem;">{icon}</span>
  <div style="overflow:hidden;">
    <div style="font-size:0.67rem;color:#8892b0;font-weight:600;
                text-transform:uppercase;letter-spacing:0.06em;">{label}</div>
    <div style="font-size:0.81rem;color:#e2e8ff;font-weight:700;
                text-transform:uppercase;letter-spacing:0.04em;
                white-space:nowrap;overflow:hidden;text-overflow:ellipsis;
                max-width:148px;">{value or "NOT SET"}</div>
  </div>
</div>"""


# ── Main sidebar renderer ─────────────────────────────────────────────────────
def render_sidebar(user: dict, active_page: str = "dashboard"):
    """
    Render the full redesigned sidebar.
    active_page: 'dashboard' | 'resume' | 'assistant'
    """
    name      = user.get("name", "User")
    email     = user.get("email", "")
    pic       = user.get("picture", "")
    field     = user.get("field", "")
    target    = user.get("target_role", "")
    current   = user.get("current_role", "")
    exp       = user.get("experience", "")
    is_google = user.get("auth_provider") == "google"

    with st.sidebar:
        # ── App brand ──────────────────────────────────────────────────────────
        st.markdown("""
<div style="padding:22px 18px 12px;text-align:center;">
  <div style="font-size:2.6rem;margin-bottom:2px;">🎓</div>
  <div style="font-size:1.4rem;font-weight:800;letter-spacing:0.08em;
              text-transform:uppercase;
              background:linear-gradient(135deg,#a78bfa 0%,#60a5fa 50%,#34d399 100%);
              -webkit-background-clip:text;-webkit-text-fill-color:transparent;
              background-clip:text;">GapGenius</div>
  <div style="font-size:0.62rem;color:#475569;letter-spacing:0.14em;
              text-transform:uppercase;margin-top:3px;font-weight:600;">Career Intelligence</div>
</div>
<div style="height:1px;background:linear-gradient(90deg,transparent,
            rgba(102,126,234,0.4),rgba(167,139,250,0.4),transparent);
            margin:0 12px 14px;"></div>""", unsafe_allow_html=True)

        # ── User card ──────────────────────────────────────────────────────────
        if pic:
            avatar_html = (
                f'<img src="{pic}" width="62" height="62"'
                f' style="border-radius:50%;object-fit:cover;'
                f'border:3px solid rgba(167,139,250,0.6);">'
            )
        else:
            initials = "".join(w[0].upper() for w in name.split()[:2])
            bg = _avatar_bg(email)
            avatar_html = (
                f'<div style="width:62px;height:62px;border-radius:50%;'
                f'background:{bg};color:white;font-size:1.45rem;font-weight:800;'
                f'line-height:62px;text-align:center;margin:0 auto;'
                f'border:3px solid rgba(167,139,250,0.5);">{initials}</div>'
            )

        badge = (
            '<span style="background:rgba(66,133,244,0.18);border:1px solid rgba(66,133,244,0.35);'
            'border-radius:10px;padding:2px 10px;font-size:0.68rem;color:#93c5fd;">🔵 Google</span>'
            if is_google else
            '<span style="background:rgba(102,126,234,0.18);border:1px solid rgba(102,126,234,0.3);'
            'border-radius:10px;padding:2px 10px;font-size:0.68rem;color:#c4b5fd;">✉️ Email</span>'
        )

        st.markdown(f"""
<div style="background:linear-gradient(135deg,
              rgba(102,126,234,0.14) 0%,
              rgba(167,139,250,0.1) 50%,
              rgba(96,165,250,0.08) 100%);
            border:1px solid rgba(167,139,250,0.22);
            border-radius:18px;padding:18px 14px;
            margin:0 10px 6px;text-align:center;
            box-shadow:0 8px 32px rgba(0,0,0,0.35),
                       inset 0 1px 0 rgba(255,255,255,0.07);">
  <div style="margin-bottom:10px;">{avatar_html}</div>
  <div style="font-weight:800;font-size:0.94rem;color:#e2e8ff;
              text-transform:uppercase;letter-spacing:0.06em;
              white-space:nowrap;overflow:hidden;text-overflow:ellipsis;">{name}</div>
  <div style="font-size:0.71rem;color:#475569;margin:3px 0 10px;
              white-space:nowrap;overflow:hidden;text-overflow:ellipsis;">{email}</div>
  {badge}
</div>""", unsafe_allow_html=True)

        st.markdown("<div style='height:4px'></div>", unsafe_allow_html=True)

        # ── Info chips ─────────────────────────────────────────────────────────
        st.markdown(
            "<div style='padding:0 10px'>"
            + _info_chip("🌐", "Field",       field,   "#60a5fa")
            + _info_chip("🎯", "Target Role",  target,  "#a78bfa")
            + _info_chip("🏷️", "Current Role", current, "#34d399")
            + _info_chip("💼", "Experience",  exp,     "#f472b6")
            + "</div>",
            unsafe_allow_html=True
        )

        # ── Navigation ─────────────────────────────────────────────────────────
        st.markdown("""
<div style="height:1px;background:linear-gradient(90deg,transparent,
            rgba(102,126,234,0.4),rgba(167,139,250,0.4),transparent);
            margin:14px 12px 10px;"></div>
<div style="padding:0 10px 4px;font-size:0.65rem;color:#4a5568;
            text-transform:uppercase;letter-spacing:0.14em;font-weight:800;">
  ── Navigation ──
</div>""", unsafe_allow_html=True)

        nav_items = [
            ("dashboard",  "🏠", "Dashboard"),
            ("resume",     "📄", "Resume Analyzer"),
            ("assistant",  "🤖", "AI Assistant"),
        ]
        pages = {
            "dashboard": "pages/1_Dashboard.py",
            "resume":    "pages/2_Resume_Analyzer.py",
            "assistant": "pages/3_AI_Assistant.py",
        }
        for key, icon, label in nav_items:
            is_active = active_page == key
            btn_type  = "primary" if is_active else "secondary"
            lbl       = f"{icon}  {label}"
            if is_active:
                lbl = f"{icon}  {label}  ●"
            if st.button(lbl, use_container_width=True, type=btn_type, key=f"nav_{key}"):
                st.switch_page(pages[key])

        # ── Footer + logout ────────────────────────────────────────────────────
        st.markdown("""
<div style="height:1px;background:linear-gradient(90deg,transparent,
            rgba(102,126,234,0.3),transparent);margin:14px 12px 10px;"></div>""",
            unsafe_allow_html=True)

        if st.button("🚪  Logout", use_container_width=True, key="nav_logout"):
            for k in ["user", "chat_history", "analysis_result"]:
                st.session_state[k] = None
            st.switch_page("app.py")

        st.markdown("""
<div style="text-align:center;padding:10px 0 4px;">
  <div style="font-size:0.62rem;color:#1e293b;font-weight:700;
              text-transform:uppercase;letter-spacing:0.1em;">
    SRMIST · GAPGENIUS · 2025
  </div>
</div>""", unsafe_allow_html=True)


# ── Legacy wrapper ────────────────────────────────────────────────────────────
def render_sidebar_profile(user: dict):
    """Legacy — calls render_sidebar with dashboard as default page."""
    render_sidebar(user, active_page="dashboard")
