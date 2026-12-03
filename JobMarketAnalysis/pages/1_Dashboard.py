"""Page 1 — Dashboard"""

import streamlit as st
from utils.auth import require_login
from utils.google_auth import save_profile
from utils.ui import render_sidebar
from utils.styles import inject_styles, gradient_header, stat_card, skill_chip, progress_bar
from data.sample_data import ROLE_SKILLS, ROLE_CATEGORIES

st.set_page_config(page_title="Dashboard — GapGenius", page_icon="🏠", layout="wide")
inject_styles()
user = require_login()
first_name = user["name"].split()[0]

# ── Sidebar ────────────────────────────────────────────────────────────────
render_sidebar(user, active_page="dashboard")

# ── Data ───────────────────────────────────────────────────────────────────
analysis        = st.session_state.get("analysis_result")
target_role     = user.get("target_role") or "your target role"
required_skills = ROLE_SKILLS.get(target_role, [])
have   = analysis["skills_have"]    if analysis else []
miss   = analysis["skills_missing"] if analysis else required_skills
match  = int(len(have)/len(required_skills)*100) if (required_skills and analysis) else 0

# ── Header ─────────────────────────────────────────────────────────────────
gradient_header(f"Welcome back, {first_name}!",
                f"Tracking your path to {target_role}", "👋")

# ── Stats row ──────────────────────────────────────────────────────────────
c1, c2, c3, c4 = st.columns(4)
with c1: stat_card("Role Match",      f"{match}%",    "🎯", "#667eea", "#f0f4ff")
with c2: stat_card("Skills You Have", str(len(have)), "✅", "#11998e", "#f0fff8")
with c3: stat_card("Skills Missing",  str(len(miss)), "❌", "#ee0979", "#fff0f5")
with c4: stat_card("Analyses Done",   str(len(user.get("history",[]))), "📋", "#f7971e", "#fffbf0")
st.markdown("<br>", unsafe_allow_html=True)

# ── Progress + actions ─────────────────────────────────────────────────────
col_main, col_side = st.columns([2, 1])

with col_main:
    if analysis:
        progress_bar(match, target_role)
        if miss:
            st.markdown("### 🔴 Top Skill Gaps to Close")
            for s in miss[:5]:
                st.markdown(f"""
<div style="background:white;border-radius:10px;padding:10px 16px;margin:5px 0;
            border-left:4px solid #ee0979;box-shadow:0 2px 10px rgba(238,9,121,0.1);">
  ✗ &nbsp;<strong style="color:#2d2d5e;">{s}</strong>
</div>""", unsafe_allow_html=True)
            if len(miss) > 5:
                st.caption(f"...and {len(miss)-5} more in Resume Analyzer.")
        else:
            st.success("🎉 All core skills covered — prepare for interviews!")
    else:
        st.markdown("""
<div style="background:linear-gradient(135deg,#f0f4ff,#f5f0ff);border-radius:16px;
            padding:28px;text-align:center;border:2px dashed #667eea;">
  <div style="font-size:3rem;">📄</div>
  <h3 style="color:#667eea;">No resume analysed yet</h3>
  <p style="color:#888;">Upload your resume to see your skill gap score and personalised recommendations.</p>
</div>""", unsafe_allow_html=True)

    # Skill chip map
    if required_skills:
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("### 🗺️ Core Skill Map")
        have_lower = [s.lower() for s in have]
        chips = "".join(skill_chip(s, s.lower() in have_lower) for s in required_skills)
        st.markdown(chips, unsafe_allow_html=True)

with col_side:
    st.markdown("""
<div style="background:linear-gradient(135deg,#667eea,#764ba2);border-radius:16px;
            padding:20px;color:white;margin-bottom:16px;">
  <div style="color:white;-webkit-text-fill-color:white!important;
              font-size:1.2rem;font-weight:800;margin:0 0 4px;">⚡ Quick Actions</div>
</div>""", unsafe_allow_html=True)

    if st.button("📄 Analyse My Resume", use_container_width=True, type="primary"):
        st.switch_page("pages/2_Resume_Analyzer.py")
    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("🤖 Talk to GapGenius AI", use_container_width=True):
        st.switch_page("pages/3_AI_Assistant.py")

    st.markdown("<br>", unsafe_allow_html=True)
    # Update profile expander
    with st.expander("✏️ Update Target Role", expanded=not user.get("target_role")):
        with st.form("update_role_form"):
            fields    = list(ROLE_CATEGORIES.keys())
            cur_field = user.get("field", fields[0])
            new_field = st.selectbox("Field", fields,
                                     index=fields.index(cur_field) if cur_field in fields else 0)
            r_list    = ROLE_CATEGORIES[new_field]
            cur_role  = user.get("target_role", r_list[0])
            new_role  = st.selectbox("Target Role", r_list,
                                     index=r_list.index(cur_role) if cur_role in r_list else 0)
            new_cur   = st.text_input("Current Role", value=user.get("current_role",""))
            exp_opts  = ["Student / Fresher","0-1 years","1-3 years","3-5 years","5+ years"]
            new_exp   = st.selectbox("Experience", exp_opts,
                                     index=exp_opts.index(user.get("experience","Student / Fresher"))
                                     if user.get("experience") in exp_opts else 0)
            if st.form_submit_button("Save", use_container_width=True, type="primary"):
                save_profile(user["email"], new_field, new_role, new_cur, new_exp)
                st.session_state.user.update({"field":new_field,"target_role":new_role,
                                              "current_role":new_cur,"experience":new_exp,
                                              "needs_profile":False})
                st.success("Saved!")
                st.rerun()

# ── History ────────────────────────────────────────────────────────────────
history = user.get("history", [])
if history:
    st.divider()
    st.markdown("### 📋 Recent Analysis History")
    for entry in reversed(history[-5:]):
        pct = entry.get("match_pct", 0)
        color = "#11998e" if pct >= 70 else "#f7971e" if pct >= 40 else "#ee0979"
        st.markdown(f"""
<div style="background:white;border-radius:12px;padding:12px 18px;margin:6px 0;
            box-shadow:0 2px 10px rgba(102,126,234,0.1);
            border-left:4px solid {color};display:flex;justify-content:space-between;align-items:center;">
  <div>
    <strong style="color:#2d2d5e;">📄 {entry.get('filename','Resume')}</strong>
    <span style="color:#888;font-size:0.82rem;margin-left:8px;">{entry.get('date','')}</span>
  </div>
  <div>
    <span style="background:{color};color:white;border-radius:20px;
                 padding:3px 12px;font-size:0.82rem;font-weight:700;">{pct}%</span>
    <span style="color:#888;font-size:0.82rem;margin-left:8px;">{entry.get('target_role','')}</span>
  </div>
</div>""", unsafe_allow_html=True)
