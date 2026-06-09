# page_driver.py
import streamlit as st
import styles 

def render():
    """Separated Page View: Complete Tactical Field Operator Driver Cabin Cockpit"""
    styles.render_logo_bar()
    
    driver = st.session_state.get("driver_id", "DRV-FIELD")
    st.markdown(f"""
    <div class="amb"></div>
    <span class="hud" style="color:#10b981 !important;">// vehicle cockpit tracking feed</span>
    <h1 class="ptitle">Driver Cockpit Dashboard</h1>
    <p style="font-size:11px; opacity:0.4; font-family:monospace; margin-top:4px;">Active Cabin Node Instance: {driver}</p>
    """, unsafe_allow_html=True)

    # Row 1: Simplified scannable indicators for driver viewports
    c1, c2, c3 = st.columns(3)
    for col, label, val in [
        (c1, "🔮 AI OPTIMIZED RECOMMENDED PATH", "Route 14-B"),
        (c2, "📦 DELIVERY COMPLETION RESOLUTION", "6 Done // 2 Pending"),
        (c3, "⏱️ CURRENT ETA TO NEXT NODE", "14 Minutes")
    ]:
        with col:
            st.markdown(f"""
            <div class="gc" style="text-align:center; padding:18px 10px; min-height:110px;">
                <span class="hud" style="display:block;">{label}</span>
                <span style="font-family:monospace; font-size:1.3rem; font-weight:300; display:block; margin-top:10px; color:#10b981 !important;">{val}</span>
            </div>
            """, unsafe_allow_html=True)

    # Row 2: In-transit path stops list timeline structure sheets
    left_stops, right_controls = st.columns([3, 2])
    
    with left_stops:
        st.markdown("""
        <div class="gc">
            <span class="hud" style="color:#10b981 !important; display:block; margin-bottom:12px;">// Current Shift Stops Ledger Log</span>
        """, unsafe_allow_html=True)
        
        stops = [
            ("Kolkata HQ Center Node", "08:30 Expected Window", "Delivered"),
            ("Howrah Depot Core Terminal", "09:45 Expected Window", "Auto-Rerouted"),
            ("Park Street Gate Corridor", "12:30 Expected Window", "Pre-Warning Active"),
        ]
        for stop, time_s, status in stops:
            tag_cls = "green-tag" if status == "Delivered" else ("amber-tag" if status == "Auto-Rerouted" else "red-tag")
            st.markdown(f"""
            <div class="row-item">
                <div>
                    <span style="font-weight:700; font-size:11px;">{stop}</span>
                    <span style="opacity:0.4; font-size:10px; display:block;">Scheduled Timeline Matrix: {time_s}</span>
                </div>
                <span class="tag {tag_cls}">{status.upper()}</span>
            </div>
            """, unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with right_controls:
        st.markdown('<div class="gc"><span class="hud">// Cabin Systems Controls</span>', unsafe_allow_html=True)
        if st.button("✅ Mark Drop Node as Resolved", type="primary", use_container_width=True):
            st.success("Drop signal transmitted down onto central manager logs.")
        st.write("")
        if st.button("⚠️ Broadcast Anomaly Warning Signal", use_container_width=True):
            st.warning("Pre-warning anomaly registered onto active map line models.")
        st.markdown('</div>', unsafe_allow_html=True)

    if st.button("← Log Out and Power Down Cabin Session"):
        st.session_state.clear()
        st.session_state.page = "login_gate"
        st.rerun()