# page_home.py
import streamlit as st
import styles 

def render():
    """Row-by-Row rendering layout for the public introduction interface page"""
    styles.render_logo_bar() # Load top header bar component
    
    st.markdown("""
    <div style="text-align:center; padding:32px 8px 36px 8px;">
        <span class="hud amber" style="color:#f59e0b !important;">// Next-Gen Autonomous Logistics</span>
        <h1 style="font-size:clamp(1.8rem,6vw,3rem); font-weight:900; letter-spacing:0.15em; margin:12px 0 0 0; line-height:1.1;">
            INTELLIGENT ROUTING.<br><span style="font-weight:200; opacity:0.35;">AI-DRIVEN COCKPIT.</span>
        </h1>
    </div>
    <div class="amb"></div>
    """, unsafe_allow_html=True)

    # Modular Features Advertisement Grid Rows
    f1, f2 = st.columns(2)
    features = [
        ("🗺️", "Real-Time Traffic Analysis", "Ingests spatial traffic loops to avoid bottlenecks automatically."),
        ("🔮", "Auto Rerouting Engine", "Recalculates Dijkstra network path updates on the fly."),
        ("🧠", "AI Decision Making", "Optimizes driver payloads using predictive history modules."),
        ("⚠️", "Route Pre-Warnings", "Proactively broadcasts real-time anomaly alerts directly down to dashboards."),
    ]
    for i, (icon, title, desc) in enumerate(features):
        with (f1 if i % 2 == 0 else f2):
            st.markdown(f"""
            <div class="gc" style="min-height:110px;">
                <div style="font-size:13px; font-weight:700; margin-bottom:5px;">{icon} {title}</div>
                <div style="font-size:11px; opacity:0.45; line-height:1.7; font-family:monospace;">{desc}</div>
            </div>
            """, unsafe_allow_html=True)

    st.write("")
    if st.button("LAUNCH SECURE CHECKPOINT SYSTEM →", type="primary", use_container_width=True):
        st.session_state.page = "login_gate"
        st.rerun()