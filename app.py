"""
╔══════════════════════════════════════════════════════════════════╗
║         AI-POWERED SMART CLASSROOM ANALYTICS SYSTEM             ║
║              NeuralAttend Pro — Main Entry Point                 ║
╚══════════════════════════════════════════════════════════════════╝

Entry point for the multi-page Streamlit dashboard.
Handles routing, sidebar navigation, and shared state.
"""

import streamlit as st
from components import setup_page, sidebar_brand, inject_css, init_session_state

# ─── Page config MUST be first Streamlit call ─────────────────────
st.set_page_config(
    page_title="NeuralAttend Pro",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── Inject global CSS ────────────────────────────────────────────
inject_css()

# ─── Init shared session state ────────────────────────────────────
init_session_state()

# ─── Sidebar Navigation ───────────────────────────────────────────
sidebar_brand()

st.sidebar.markdown("""
<div style="font-size:0.65rem; letter-spacing:0.15em; color:#8892B0;
            text-transform:uppercase; font-weight:600; margin-bottom:8px;">
  Navigation
</div>
""", unsafe_allow_html=True)

NAV_ITEMS = {
    "🏠  Dashboard":          "dashboard",
    "📡  Live Monitoring":    "live_monitoring",
    "📋  Attendance Records": "attendance_records",
    "📊  Analytics":          "analytics",
    "⚙️  Settings":           "settings",
    "ℹ️  About Project":      "about",
}

# Use radio for clean navigation
page_key = st.sidebar.radio(
    label="nav",
    options=list(NAV_ITEMS.keys()),
    label_visibility="collapsed",
)
selected_page = NAV_ITEMS[page_key]

# ─── Optional session status in sidebar ───────────────────────────
st.sidebar.markdown("<br>", unsafe_allow_html=True)
if st.session_state.running and not st.session_state.paused:
    st.sidebar.markdown("""
    <div style="background:rgba(0,230,118,0.08); border:1px solid #00E676;
                border-radius:8px; padding:8px 12px; text-align:center;">
        <span style="color:#00E676; font-size:0.75rem; font-weight:600;
                     letter-spacing:0.08em; font-family:'JetBrains Mono',monospace;">
            ● MONITORING ACTIVE
        </span>
    </div>
    """, unsafe_allow_html=True)
elif st.session_state.paused:
    st.sidebar.markdown("""
    <div style="background:rgba(255,213,79,0.08); border:1px solid #FFD54F;
                border-radius:8px; padding:8px 12px; text-align:center;">
        <span style="color:#FFD54F; font-size:0.75rem; font-weight:600;
                     letter-spacing:0.08em; font-family:'JetBrains Mono',monospace;">
            ⏸ SESSION PAUSED
        </span>
    </div>
    """, unsafe_allow_html=True)
else:
    st.sidebar.markdown("""
    <div style="background:rgba(255,82,82,0.08); border:1px solid rgba(255,82,82,0.3);
                border-radius:8px; padding:8px 12px; text-align:center;">
        <span style="color:#8892B0; font-size:0.75rem; font-weight:600;
                     letter-spacing:0.08em; font-family:'JetBrains Mono',monospace;">
            ○ STANDBY
        </span>
    </div>
    """, unsafe_allow_html=True)

st.sidebar.markdown("<br>", unsafe_allow_html=True)
st.sidebar.markdown("""
<div style="font-size:0.6rem; color:#8892B0; text-align:center; padding-top:1rem;
            border-top:1px solid rgba(100,255,218,0.08);">
    Built with ❤ using Streamlit + YOLO<br>
    <span style="color:rgba(100,255,218,0.5);">NeuralAttend Pro v3.0</span>
</div>
""", unsafe_allow_html=True)

# ─── Page Router ──────────────────────────────────────────────────
if selected_page == "dashboard":
    from pages.dashboard import render
    render()
elif selected_page == "live_monitoring":
    from pages.live_monitoring import render
    render()
elif selected_page == "attendance_records":
    from pages.attendance_records import render
    render()
elif selected_page == "analytics":
    from pages.analytics import render
    render()
elif selected_page == "settings":
    from pages.settings import render
    render()
elif selected_page == "about":
    from pages.about import render
    render()