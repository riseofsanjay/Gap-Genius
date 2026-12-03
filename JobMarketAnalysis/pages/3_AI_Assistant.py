"""Page 3 — AI Career Assistant with voice + emotion detection"""

import streamlit as st
from audio_recorder_streamlit import audio_recorder
from utils.auth import require_login
from utils.ui import render_sidebar
from utils.styles import inject_styles, gradient_header
from utils.speech import detect_emotion, get_motivational_message, transcribe_audio
from utils.ai_assistant import GapGenius
from data.sample_data import ROLE_CATEGORIES

st.set_page_config(page_title="AI Assistant — GapGenius", page_icon="🤖", layout="wide")
inject_styles()
user = require_login()
first_name = user["name"].split()[0]

# ── Sidebar ────────────────────────────────────────────────────────────────
render_sidebar(user, active_page="assistant")

with st.sidebar:
    st.markdown("""
<div style="height:1px;background:linear-gradient(90deg,transparent,
    rgba(102,126,234,0.4),transparent);margin:4px 12px 10px;"></div>
<div style="padding:0 10px 4px;font-size:0.67rem;color:#334155;
    text-transform:uppercase;letter-spacing:0.1em;font-weight:700;">Focus Settings</div>
""", unsafe_allow_html=True)
    field   = st.selectbox("🌐 Field", list(ROLE_CATEGORIES.keys()))
    r_list  = ROLE_CATEGORIES[field]
    default = user.get("target_role", r_list[0])
    target_role = st.selectbox("🎯 Focus Role", r_list,
                               index=r_list.index(default) if default in r_list else 0)
    if st.button("🗑️  Clear Chat", use_container_width=True):
        st.session_state.chat_history = []
        st.session_state.last_emotion = None
        st.rerun()

# ── Session defaults ───────────────────────────────────────────────────────
if "chat_history"  not in st.session_state: st.session_state.chat_history  = []
if "last_emotion"  not in st.session_state: st.session_state.last_emotion  = None

analysis     = st.session_state.get("analysis_result")
skill_gaps   = analysis["skills_missing"] if analysis else []
cur_emotion  = st.session_state.last_emotion or "Neutral"
ai = GapGenius(user=user, skill_gaps=skill_gaps, target_role=target_role, emotion=cur_emotion)

# ── Header ─────────────────────────────────────────────────────────────────
gradient_header("GapGenius AI Assistant",
                f"Your personal career coach for {target_role}", "🤖")

col_chat, col_emotion = st.columns([3, 1])

# ── Emotion display ────────────────────────────────────────────────────────
with col_emotion:
    if st.session_state.last_emotion:
        e = st.session_state.last_emotion
        configs = {
            "Excited":    ("#ffd700","#856404","⚡","linear-gradient(135deg,#f7971e,#ffd200)"),
            "Happy":      ("#d4edda","#155724","😊","linear-gradient(135deg,#11998e,#38ef7d)"),
            "Confident":  ("#cce5ff","#004085","💪","linear-gradient(135deg,#4facfe,#00f2fe)"),
            "Motivated":  ("#d1ecf1","#0c5460","🚀","linear-gradient(135deg,#667eea,#764ba2)"),
            "Anxious":    ("#f8d7da","#721c24","😰","linear-gradient(135deg,#ee0979,#ff6a00)"),
            "Frustrated": ("#f8d7da","#721c24","😤","linear-gradient(135deg,#ee0979,#ff6a00)"),
            "Confused":   ("#fff3cd","#856404","🤔","linear-gradient(135deg,#f7971e,#ffd200)"),
            "Neutral":    ("#e2e3e5","#383d41","😐","linear-gradient(135deg,#96a6c8,#b0bec5)"),
        }
        _, _, emoji, grad = configs.get(e, configs["Neutral"])
        st.markdown(f"""
<div style="background:{grad};border-radius:16px;padding:20px;text-align:center;
            box-shadow:0 4px 20px rgba(0,0,0,0.15);color:white;">
  <div style="font-size:2.5rem;">{emoji}</div>
  <div style="font-size:0.8rem;font-weight:600;opacity:0.9;margin-top:4px;">Detected Emotion</div>
  <div style="font-size:1.2rem;font-weight:800;margin-top:2px;">{e}</div>
</div>""", unsafe_allow_html=True)

        motiv = get_motivational_message(e)
        st.markdown(f"""
<div style="background:white;border-radius:12px;padding:14px;margin-top:12px;
            border-left:4px solid #667eea;box-shadow:0 2px 10px rgba(102,126,234,0.1);">
  <p style="color:#2d2d5e;font-size:0.82rem;margin:0;font-style:italic;">"{motiv}"</p>
</div>""", unsafe_allow_html=True)

# ── Voice Input ────────────────────────────────────────────────────────────
with col_chat:
    st.markdown("""
<div style="background:linear-gradient(135deg,#f0f4ff,#f5f0ff);border-radius:14px;
            padding:16px 20px;margin-bottom:16px;border:1px solid rgba(102,126,234,0.2);">
  <div style="display:flex;align-items:center;gap:10px;margin-bottom:6px;">
    <div style="color:#2d2d5e;font-size:1rem;font-weight:800;">🎤 Voice Input</div>
    <span style="background:linear-gradient(135deg,#667eea,#764ba2);color:white;
                 font-size:0.62rem;font-weight:700;letter-spacing:0.08em;
                 text-transform:uppercase;padding:2px 9px;border-radius:20px;">Live</span>
  </div>
  <p style="margin:0;color:#666;font-size:0.85rem;">Click the mic, speak your question, click again to stop.</p>
</div>""", unsafe_allow_html=True)

    audio_bytes = audio_recorder(
        text="Click to record",
        recording_color="#ee0979",
        neutral_color="#667eea",
        icon_size="2x",
        pause_threshold=3.0,
        key="voice_recorder",
    )
    voice_text = ""
    if audio_bytes and len(audio_bytes) > 2000:
        with st.spinner("Transcribing..."):
            ok, result = transcribe_audio(audio_bytes)
        if ok:
            voice_text = result
            emotion, _, _, emoji = detect_emotion(voice_text)
            st.session_state.last_emotion = emotion
            st.markdown(f"""
<div style="background:linear-gradient(135deg,#667eea,#764ba2);color:white;
            border-radius:10px;padding:8px 14px;margin:6px 0 4px;font-size:0.8rem;">
  {emoji} <strong>Emotion detected:</strong> {emotion}
</div>""", unsafe_allow_html=True)
            st.text_area(
                "📝 Transcribed text",
                value=voice_text,
                height=80,
                key="transcribed_display",
                help="This is what GapGenius heard. It will be sent as your message.",
            )
        else:
            st.warning(f"Transcription failed: {result}")

# ── Chat ───────────────────────────────────────────────────────────────────
st.divider()
st.markdown("### 💬 Chat")

for msg in st.session_state.chat_history:
    avatar = "🧑" if msg["role"] == "user" else "🤖"
    with st.chat_message(msg["role"], avatar=avatar):
        st.markdown(msg["content"])
        if msg.get("emotion") and msg["emotion"] != "Neutral":
            st.caption(f"Emotion: {msg['emotion']}")

if not st.session_state.chat_history:
    with st.chat_message("assistant", avatar="🤖"):
        greeting = ai.respond("hello")
        st.markdown(greeting)
    st.session_state.chat_history.append({"role":"assistant","content":greeting})

user_input = st.chat_input("Ask me about your career, skill gaps, courses...")
already_sent = [m["content"] for m in st.session_state.chat_history if m["role"]=="user"]
final_input  = user_input or (voice_text if voice_text and voice_text not in already_sent else None)

if final_input:
    emotion, _, _, emoji = detect_emotion(final_input)
    if not voice_text:
        st.session_state.last_emotion = emotion
    ai.emotion = st.session_state.last_emotion or emotion

    with st.chat_message("user", avatar="🧑"):
        st.markdown(final_input)
        if emotion != "Neutral":
            st.caption(f"{emoji} {emotion}")
    st.session_state.chat_history.append({"role":"user","content":final_input,"emotion":emotion})

    with st.chat_message("assistant", avatar="🤖"):
        with st.spinner("GapGenius is thinking..."):
            response = ai.respond(final_input)
        st.markdown(response)
    st.session_state.chat_history.append({"role":"assistant","content":response})
    st.rerun()

# ── Quick prompts ──────────────────────────────────────────────────────────
st.divider()
st.markdown("**⚡ Quick Prompts:**")
prompts = ["What are my top skill gaps?","How do I improve my resume?",
           "How long to be job-ready?","Give me some motivation!"]
cols = st.columns(4)
for col, prompt in zip(cols, prompts):
    if col.button(prompt, use_container_width=True):
        ai.emotion = st.session_state.last_emotion or "Neutral"
        with st.chat_message("user", avatar="🧑"):   st.markdown(prompt)
        with st.chat_message("assistant", avatar="🤖"):
            r = ai.respond(prompt); st.markdown(r)
        st.session_state.chat_history += [{"role":"user","content":prompt},
                                           {"role":"assistant","content":r}]
        st.rerun()

# ── Context card ───────────────────────────────────────────────────────────
if skill_gaps:
    with st.expander("📊 Skill Gaps GapGenius is using as context"):
        st.markdown(f"**Target Role:** `{target_role}`")
        st.markdown("**Missing Skills:** " + " ".join(f"`{s}`" for s in skill_gaps))
elif not analysis:
    st.markdown("""
<div style="background:linear-gradient(135deg,#f0f4ff,#f5f0ff);border-radius:12px;
            padding:14px 18px;border:1px solid rgba(102,126,234,0.2);margin-top:16px;">
  💡 <strong>Tip:</strong> Run the <strong>Resume Analyzer</strong> first so GapGenius can
  give personalised advice based on your actual skill gaps.
</div>""", unsafe_allow_html=True)
