"""
Page 0 — Complete Profile
Shown to Google-login users on their FIRST sign-in so they can
pick their field, target role, and experience level before continuing.
"""

import streamlit as st
from utils.auth import require_login
from utils.google_auth import save_profile
from utils.ui import render_sidebar_profile
from data.sample_data import ROLE_CATEGORIES

st.set_page_config(page_title="Complete Profile — GapGenius", page_icon="🎓", layout="centered")

user = require_login()

with st.sidebar:
    render_sidebar_profile(user)

# If profile already complete, skip to dashboard
if not user.get("needs_profile", False):
    st.switch_page("pages/1_Dashboard.py")

first_name = user["name"].split()[0]

st.markdown(f"""
<div style="text-align:center; padding:16px 0 8px;">
    <h2>Welcome to GapGenius, {first_name}! 🎉</h2>
    <p style="color:#555;">
        You signed in with Google. Tell us a little about your career goals
        so we can personalise your experience.
    </p>
</div>
""", unsafe_allow_html=True)
st.divider()

with st.form("profile_form"):
    current_role = st.text_input(
        "Current Role / Degree",
        placeholder="e.g. B.Sc Chemistry Student, Working as HR Executive...",
    )
    experience = st.selectbox(
        "Experience Level",
        ["Student / Fresher", "0-1 years", "1-3 years", "3-5 years", "5+ years"],
    )

    st.markdown("**What field are you in or aiming for?**")
    field = st.selectbox("Field / Domain", list(ROLE_CATEGORIES.keys()))

    st.markdown("**Which role is your target?**")
    st.caption("This is used to identify your skill gaps. You can change it anytime.")
    target_role = st.selectbox("Target Job Role", ROLE_CATEGORIES[field])

    submitted = st.form_submit_button("Save & Continue", use_container_width=True, type="primary")

if submitted:
    if not current_role:
        st.error("Please enter your current role or degree.")
    else:
        save_profile(
            email=user["email"],
            field=field,
            target_role=target_role,
            current_role=current_role,
            experience=experience,
        )
        # Update session state immediately
        st.session_state.user.update({
            "field": field,
            "target_role": target_role,
            "current_role": current_role,
            "experience": experience,
            "needs_profile": False,
        })
        st.success("Profile saved!")
        st.switch_page("pages/1_Dashboard.py")
