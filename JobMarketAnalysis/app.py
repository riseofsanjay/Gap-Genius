"""
Entry point — Login / Sign Up
"""

import streamlit as st
from utils.auth import login, signup
from utils.google_auth import google_configured, render_google_button, process_google_result, save_profile
from utils.styles import inject_styles
from data.sample_data import ROLE_CATEGORIES

st.set_page_config(page_title="GapGenius", page_icon="🎓", layout="centered")
inject_styles()

if st.session_state.get("user"):
    st.switch_page("pages/1_Dashboard.py")

# ── Interactive grid background ────────────────────────────────────────────
st.markdown("""
<style>
#gg-grid-canvas {
  position: fixed;
  top: 0; left: 0;
  width: 100vw; height: 100vh;
  pointer-events: none;
  z-index: 0;
}
/* subtle ambient blobs behind the grid for depth */
.blob-wrap{position:fixed;top:0;left:0;width:100%;height:100%;
  pointer-events:none;z-index:0;overflow:hidden;}
@keyframes float1{0%,100%{transform:translate(0,0)scale(1);}50%{transform:translate(30px,-25px)scale(1.04);}}
@keyframes float2{0%,100%{transform:translate(0,0)scale(1);}50%{transform:translate(-28px,22px)scale(1.03);}}
.blob{position:absolute;border-radius:50%;filter:blur(90px);opacity:0.10;}
.blob1{width:560px;height:560px;background:radial-gradient(circle,#667eea,#764ba2);
  top:-140px;left:-120px;animation:float1 11s ease-in-out infinite;}
.blob2{width:440px;height:440px;background:radial-gradient(circle,#00ffc8,#0066ff);
  bottom:-100px;right:-80px;animation:float2 13s ease-in-out infinite;}
</style>

<div class="blob-wrap">
  <div class="blob blob1"></div>
  <div class="blob blob2"></div>
</div>

<canvas id="gg-grid-canvas"></canvas>

<script>
(function() {
  const canvas = document.getElementById("gg-grid-canvas");
  if (!canvas) return;
  const ctx = canvas.getContext("2d");

  const SQ = 72;
  let W, H, grid = [];
  let mouse = { x: -9999, y: -9999 };

  // Colour palette: cycle through these per cell for variety
  const COLORS = [
    [102, 126, 234],   // purple-blue
    [0,   255, 200],   // teal
    [167, 139, 250],   // violet
    [96,  165, 250],   // sky blue
    [52,  211, 153],   // emerald
  ];

  function colorFor(cell) {
    const idx = ((cell.col * 3 + cell.row * 7) % COLORS.length + COLORS.length) % COLORS.length;
    return COLORS[idx];
  }

  function resize() {
    W = canvas.width  = window.innerWidth;
    H = canvas.height = window.innerHeight;
    buildGrid();
  }

  function buildGrid() {
    grid = [];
    const cols = Math.ceil(W / SQ) + 1;
    const rows = Math.ceil(H / SQ) + 1;
    for (let c = 0; c < cols; c++) {
      for (let r = 0; r < rows; r++) {
        grid.push({ x: c * SQ, y: r * SQ, col: c, row: r,
                    alpha: 0, fading: false, lastTouched: 0 });
      }
    }
  }

  function getCell(mx, my) {
    const c = Math.floor(mx / SQ);
    const r = Math.floor(my / SQ);
    return grid.find(g => g.col === c && g.row === r) || null;
  }

  // Track mouse on the real document (canvas is pointer-events:none,
  // so we listen on window and translate to viewport coords)
  window.addEventListener("mousemove", function(e) {
    mouse.x = e.clientX;
    mouse.y = e.clientY;
    const cell = getCell(mouse.x, mouse.y);
    if (cell && cell.alpha < 0.15) {
      cell.alpha = 1;
      cell.fading = false;
      cell.lastTouched = Date.now();
      // also light up immediate neighbours at lower intensity
      [-1,0,1].forEach(dc => [-1,0,1].forEach(dr => {
        if (dc === 0 && dr === 0) return;
        const nb = grid.find(g => g.col === cell.col+dc && g.row === cell.row+dr);
        if (nb && nb.alpha < 0.35) {
          nb.alpha = 0.35;
          nb.fading = false;
          nb.lastTouched = Date.now() - 200;
        }
      }));
    }
  });

  function draw() {
    ctx.clearRect(0, 0, W, H);
    const now = Date.now();

    for (let i = 0; i < grid.length; i++) {
      const cell = grid[i];

      if (cell.alpha > 0 && !cell.fading && now - cell.lastTouched > 450)
        cell.fading = true;

      if (cell.fading) {
        cell.alpha -= 0.018;
        if (cell.alpha <= 0) { cell.alpha = 0; cell.fading = false; }
      }

      if (cell.alpha <= 0.005) continue;

      const [r, g, b] = colorFor(cell);
      const cx = cell.x + SQ / 2;
      const cy = cell.y + SQ / 2;

      // Radial glow fill
      const grad = ctx.createRadialGradient(cx, cy, 2, cx, cy, SQ * 0.8);
      grad.addColorStop(0, `rgba(${r},${g},${b},${(cell.alpha * 0.18).toFixed(3)})`);
      grad.addColorStop(1, `rgba(${r},${g},${b},0)`);
      ctx.fillStyle = grad;
      ctx.fillRect(cell.x, cell.y, SQ, SQ);

      // Glowing border
      ctx.strokeStyle = `rgba(${r},${g},${b},${cell.alpha.toFixed(3)})`;
      ctx.lineWidth = 1.2;
      ctx.shadowColor = `rgba(${r},${g},${b},${(cell.alpha * 0.8).toFixed(3)})`;
      ctx.shadowBlur = 8;
      ctx.strokeRect(cell.x + 0.5, cell.y + 0.5, SQ - 1, SQ - 1);
      ctx.shadowBlur = 0;
    }

    // Faint static grid lines so structure is visible even without hover
    ctx.strokeStyle = "rgba(255,255,255,0.03)";
    ctx.lineWidth = 0.5;
    ctx.shadowBlur = 0;
    for (let x = 0; x <= W; x += SQ) {
      ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, H); ctx.stroke();
    }
    for (let y = 0; y <= H; y += SQ) {
      ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(W, y); ctx.stroke();
    }

    requestAnimationFrame(draw);
  }

  window.addEventListener("resize", resize);
  resize();
  draw();
})();
</script>
""", unsafe_allow_html=True)

# ── Hero ───────────────────────────────────────────────────────────────────
st.markdown("""
<div style="text-align:center;padding:42px 0 12px;position:relative;z-index:1;">
  <div style="font-size:4rem;margin-bottom:6px;
              filter:drop-shadow(0 4px 16px rgba(102,126,234,0.45));">🎓</div>
  <h1 style="font-size:3rem;margin:0;
             background:linear-gradient(135deg,#667eea 0%,#a78bfa 40%,#60a5fa 70%,#34d399 100%);
             -webkit-background-clip:text;-webkit-text-fill-color:transparent;
             background-clip:text;letter-spacing:-0.02em;">GapGenius</h1>
  <p style="font-size:1.05rem;color:#6b7280;margin-top:10px;margin-bottom:0;">
    Upload your resume &nbsp;·&nbsp; Discover skill gaps &nbsp;·&nbsp; AI-powered career guidance
  </p>
</div>
""", unsafe_allow_html=True)

# Feature pills
st.markdown("""
<div style="display:flex; justify-content:center; gap:10px; flex-wrap:wrap; margin:16px 0 28px;">
  <span style="background:linear-gradient(135deg,#667eea,#764ba2);color:white;
               border-radius:20px;padding:5px 16px;font-size:0.82rem;font-weight:600;">
    🤖 AI Career Coach
  </span>
  <span style="background:linear-gradient(135deg,#11998e,#38ef7d);color:white;
               border-radius:20px;padding:5px 16px;font-size:0.82rem;font-weight:600;">
    📊 Skill Gap Analysis
  </span>
  <span style="background:linear-gradient(135deg,#f7971e,#ffd200);color:white;
               border-radius:20px;padding:5px 16px;font-size:0.82rem;font-weight:600;">
    🎤 Voice Emotion Detection
  </span>
  <span style="background:linear-gradient(135deg,#ee0979,#ff6a00);color:white;
               border-radius:20px;padding:5px 16px;font-size:0.82rem;font-weight:600;">
    📚 Course Recommendations
  </span>
</div>
""", unsafe_allow_html=True)

tab_login, tab_signup = st.tabs(["🔐  Login", "✨  Create Account"])

# ── LOGIN ──────────────────────────────────────────────────────────────────
with tab_login:
    st.markdown("<br>", unsafe_allow_html=True)
    if google_configured():
        result = render_google_button(key="google_login")
        if result:
            user = process_google_result(result)
            if user:
                st.session_state.user = user
                st.session_state.chat_history = []
                st.session_state.analysis_result = None
                st.switch_page("pages/0_Complete_Profile.py" if user.get("needs_profile") else "pages/1_Dashboard.py")

        st.markdown("""
<div style="display:flex;align-items:center;margin:14px 0;">
  <div style="flex:1;height:1px;background:linear-gradient(90deg,transparent,#ccc);"></div>
  <span style="padding:0 14px;color:#999;font-size:0.85rem;font-weight:500;">or sign in with email</span>
  <div style="flex:1;height:1px;background:linear-gradient(90deg,#ccc,transparent);"></div>
</div>""", unsafe_allow_html=True)

    with st.form("login_form"):
        email    = st.text_input("📧 Email", placeholder="you@example.com")
        password = st.text_input("🔒 Password", type="password")
        submitted = st.form_submit_button("Login  →", use_container_width=True, type="primary")

    if submitted:
        if not email or not password:
            st.error("Please fill in all fields.")
        else:
            ok, user, msg = login(email, password)
            if ok:
                st.session_state.user = user
                st.session_state.chat_history = []
                st.session_state.analysis_result = None
                st.switch_page("pages/1_Dashboard.py")
            else:
                st.error(msg)

# ── SIGN UP ────────────────────────────────────────────────────────────────
with tab_signup:
    st.markdown("<br>", unsafe_allow_html=True)
    if google_configured():
        result_s = render_google_button(key="google_signup")
        if result_s:
            user = process_google_result(result_s)
            if user:
                st.session_state.user = user
                st.session_state.chat_history = []
                st.session_state.analysis_result = None
                st.switch_page("pages/0_Complete_Profile.py")

        st.markdown("""
<div style="display:flex;align-items:center;margin:14px 0;">
  <div style="flex:1;height:1px;background:linear-gradient(90deg,transparent,#ccc);"></div>
  <span style="padding:0 14px;color:#999;font-size:0.85rem;font-weight:500;">or create account with email</span>
  <div style="flex:1;height:1px;background:linear-gradient(90deg,#ccc,transparent);"></div>
</div>""", unsafe_allow_html=True)

    with st.form("signup_form"):
        col1, col2 = st.columns(2)
        with col1:
            name       = st.text_input("👤 Full Name",  placeholder="Alex Johnson")
            email_s    = st.text_input("📧 Email",      placeholder="you@example.com")
            password_s = st.text_input("🔒 Password",  type="password", help="At least 6 characters")
        with col2:
            experience   = st.selectbox("💼 Experience Level",
                ["Student / Fresher","0-1 years","1-3 years","3-5 years","5+ years"])
            current_role = st.text_input("🏷️ Current Role / Degree", placeholder="e.g. B.Sc Chemistry Student")
            field        = st.selectbox("🌐 Field / Domain", list(ROLE_CATEGORIES.keys()))
            target_role  = st.selectbox("🎯 Target Job Role", ROLE_CATEGORIES[field])

        agreed    = st.checkbox("I agree to the terms of use")
        submitted_s = st.form_submit_button("Create Account  →", use_container_width=True, type="primary")

    if submitted_s:
        if not all([name, email_s, password_s, current_role]):
            st.error("Please fill in all fields.")
        elif len(password_s) < 6:
            st.error("Password must be at least 6 characters.")
        elif not agreed:
            st.error("Please accept the terms to continue.")
        else:
            ok, msg = signup(name, email_s, password_s, current_role, target_role, experience, field)
            if ok:
                st.success(msg + " Please log in.")
            else:
                st.error(msg)

st.divider()
st.markdown("<p style='text-align:center;color:#aaa;font-size:0.8rem;'>GapGenius — Resume Skill Gap Analyzer | SRMIST Project</p>",
            unsafe_allow_html=True)
