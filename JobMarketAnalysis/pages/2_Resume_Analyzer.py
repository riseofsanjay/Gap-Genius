"""Page 2 — Resume Analyzer"""

import streamlit as st
import pandas as pd
from datetime import datetime

from utils.auth import require_login, update_history
from utils.ui import render_sidebar
from utils.styles import inject_styles, gradient_header, skill_chip, course_card, progress_bar
from pipeline.resume_parser import parse_resume
from pipeline.preprocess import preprocess
from pipeline.encoder import TextEncoder
from pipeline.skill_extractor import SkillExtractor
from data.sample_data import ESCO_SKILLS, ROLE_SKILLS, ROLE_CATEGORIES
from data.course_catalog import get_courses_for_skills

st.set_page_config(page_title="Resume Analyzer — GapGenius", page_icon="📄", layout="wide")
inject_styles()
user = require_login()

# ── Sidebar ────────────────────────────────────────────────────────────────
render_sidebar(user, active_page="resume")

with st.sidebar:
    st.markdown("""
<div style="height:1px;background:linear-gradient(90deg,transparent,
    rgba(102,126,234,0.4),transparent);margin:4px 12px 10px;"></div>
<div style="padding:0 10px 4px;font-size:0.67rem;color:#334155;
    text-transform:uppercase;letter-spacing:0.1em;font-weight:700;">Analysis Settings</div>
""", unsafe_allow_html=True)
    field = st.selectbox("🌐 Field", list(ROLE_CATEGORIES.keys()))
    roles = ROLE_CATEGORIES[field]
    default = user.get("target_role", roles[0])
    target_role = st.selectbox("🎯 Target Role", roles,
                               index=roles.index(default) if default in roles else 0)
    threshold = st.slider("🔍 Sensitivity", 0.05, 0.50, 0.25, 0.01)
    top_k     = st.slider("📊 Max Skills",  5, 30, 15)

@st.cache_resource(show_spinner="Building skill model...")
def build_extractor():
    from data.sample_data import generate_corpus
    df = generate_corpus(n_per_role=5)
    enc = TextEncoder(n_components=64)
    enc.fit(df["description"].apply(preprocess).tolist())
    ext = SkillExtractor(enc, ESCO_SKILLS)
    ext.fit()
    return enc, ext

# ── Header ─────────────────────────────────────────────────────────────────
gradient_header("Resume Analyzer", "Upload your resume and discover your skill gaps instantly", "📄")

# ── Upload ─────────────────────────────────────────────────────────────────
uploaded = st.file_uploader("", type=["pdf","docx","txt"],
                             label_visibility="collapsed")
if not uploaded:
    st.markdown("""
<div style="text-align:center;padding:32px;background:linear-gradient(135deg,#f0f4ff,#f5f0ff);
            border-radius:16px;border:2px dashed #667eea;">
  <div style="font-size:3rem;">📂</div>
  <p style="color:#667eea;font-weight:600;font-size:1.05rem;">
    Drag &amp; drop or click above to upload your resume
  </p>
  <p style="color:#999;font-size:0.85rem;">Supports PDF, DOCX, TXT</p>
</div>""", unsafe_allow_html=True)
    st.stop()

with st.spinner("Reading resume..."):
    try:    resume_text = parse_resume(uploaded)
    except Exception as e: st.error(f"Could not read file: {e}"); st.stop()

if not resume_text.strip():
    st.error("No text extracted. Try a different format."); st.stop()

with st.expander("📄 View extracted resume text"):
    st.text(resume_text[:3000] + ("..." if len(resume_text) > 3000 else ""))

enc, ext = build_extractor()
with st.spinner("Analysing skills..."):
    emb      = enc.transform([preprocess(resume_text)])
    detected = ext.extract(emb[0], threshold=threshold, top_k=top_k)

required  = ROLE_SKILLS[target_role]
det_lower = [s.lower() for s in detected]
have      = [s for s in required if s.lower() in det_lower]
missing   = [s for s in required if s.lower() not in det_lower]
bonus     = [s for s in detected if s.lower() not in [r.lower() for r in required]]
match_pct = int(len(have)/len(required)*100) if required else 0

st.session_state.analysis_result = {"skills_have":have,"skills_missing":missing,
                                     "target_role":target_role,"match_pct":match_pct}
update_history(user["email"], {"filename":uploaded.name,"target_role":target_role,
                                "match_pct":match_pct,"date":datetime.now().strftime("%d %b %Y")})

# ── Stats ──────────────────────────────────────────────────────────────────
gradient_header(f"Results for {target_role}", "", "📊")
c1,c2,c3,c4 = st.columns(4)
from utils.styles import stat_card
with c1: stat_card("Role Match",    f"{match_pct}%",    "🎯", "#667eea", "#f0f4ff")
with c2: stat_card("Skills Found",  str(len(have)),     "✅", "#11998e", "#f0fff8")
with c3: stat_card("Skills Missing",str(len(missing)),  "❌", "#ee0979", "#fff0f5")
with c4: stat_card("Bonus Skills",  str(len(bonus)),    "⭐", "#f7971e", "#fffbf0")
st.markdown("<br>", unsafe_allow_html=True)
progress_bar(match_pct, target_role)

# ── Skill chips ────────────────────────────────────────────────────────────
st.divider()
col1, col2 = st.columns(2)
with col1:
    st.markdown(f"### ✅ Skills You Have ({len(have)})")
    if have:
        st.markdown("".join(skill_chip(s, True) for s in have), unsafe_allow_html=True)
    else:
        st.warning("No matching skills detected. Lower the sensitivity slider.")

with col2:
    st.markdown(f"### ❌ Missing Skills ({len(missing)})")
    if missing:
        st.markdown("".join(skill_chip(s, False) for s in missing), unsafe_allow_html=True)
    else:
        st.success("Your resume covers all core skills!")

if bonus:
    st.markdown("### ⭐ Bonus Skills")
    st.markdown("".join(
        f'<span style="display:inline-block;background:linear-gradient(135deg,#f7971e,#ffd200);'
        f'color:white;border-radius:20px;padding:4px 14px;margin:3px;'
        f'font-size:0.82rem;font-weight:600;">{s}</span>'
        for s in bonus), unsafe_allow_html=True)

# ── Courses ────────────────────────────────────────────────────────────────
st.divider()
gradient_header("Recommended Courses", "Personalised to your skill gaps", "📚")

if not missing:
    st.success("No missing skills — you're fully prepared! Ask the AI Assistant for interview tips.")
else:
    levels   = st.multiselect("Filter by level",
                               ["Beginner","Intermediate","Advanced","Varies"],
                               default=["Beginner","Intermediate","Advanced","Varies"])
    cmap     = get_courses_for_skills(missing)
    all_rows = [{"Skill Gap":sk,"Course Title":c["title"],
                 "Platform":c["platform"],"Level":c["level"]}
                for sk, cs in cmap.items() for c in cs]
    df_c  = pd.DataFrame(all_rows)
    filt  = df_c[df_c["Level"].isin(levels)]

    for skill in missing:
        sub = filt[filt["Skill Gap"] == skill]
        if sub.empty: continue
        with st.expander(f"**{skill}** — {len(sub)} course(s)",
                         expanded=(missing.index(skill) < 3)):
            for _, row in sub.iterrows():
                st.markdown(course_card(row["Course Title"],row["Platform"],row["Level"]),
                            unsafe_allow_html=True)

    st.download_button("⬇️  Download course list as CSV",
                       data=df_c.to_csv(index=False).encode("utf-8"),
                       file_name=f"courses_{target_role.replace(' ','_')}.csv", mime="text/csv")

st.divider()
if st.button("🤖 Discuss with GapGenius AI", type="primary", use_container_width=True):
    st.switch_page("pages/3_AI_Assistant.py")
