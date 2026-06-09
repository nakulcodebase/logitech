# page_manager.py
import streamlit as st
import styles
import backend_services  # Call your decoupled service framework

def render():
    styles.render_logo_bar()
    st.markdown('<div class="amb"></div>', unsafe_allow_html=True)
    st.markdown("<h2>⚡ Administration Portal Core</h2>", unsafe_allow_html=True)
    
    # ROW 1: METRICS DISPLAY
    m_col1, m_col2, m_col3 = st.columns(3)
    with m_col1: st.markdown('<div class="gc" style="text-align:center;"><h5>🚚 AVAILABLE FREE TRUCKS</h5><span class="sv green">14 Units</span></div>', unsafe_allow_html=True)
    with m_col2: st.markdown('<div class="gc" style="text-align:center;"><h5>📦 UPCOMING ORDERS</h5><span class="sv amber">08 Loads</span></div>', unsafe_allow_html=True)
    with m_col3: st.markdown('<div class="gc" style="text-align:center;"><h5>📍 LIVE TRUCKS IN TRANSIT</h5><span class="sv">10 Fleet Cars</span></div>', unsafe_allow_html=True)

    # ROW 2: INPUT AND DATA REGISTRIES
    col_entry, col_tracking = st.columns([4, 6])
    
    with col_entry:
        st.markdown('<div class="gc">', unsafe_allow_html=True)
        st.markdown("<h4>📋 Add New Transport Card</h4>", unsafe_allow_html=True)
        new_name = st.text_input("Driver Name (Verified As per Aadhaar)")
        new_veh = st.text_input("Vehicle Number Plate")
        new_state = st.text_input("Registration State Location")
        new_age = st.number_input("Driver Age Profile", min_value=18, max_value=70, value=30)
        new_mob = st.text_input("Mobile Contact Number")
        
        if st.button("Commit Card Data to SQL Engine", type="primary"):
            if new_name and new_veh and new_mob:
                # TRIGGER BACKEND CALL: Push input params directly down into the isolated database execution code
                db_response = backend.insert_transport_card(new_name, new_veh, new_state, new_age, new_mob)
                if db_response["status"] == "success":
                    st.success(f"✓ Transport Card compiled systemically.")
            else:
                st.error("Missing parameter constraints required for injection processing loops.")
        st.markdown('</div>', unsafe_allow_html=True)

    with col_tracking:
        st.markdown('<div class="gc" style="min-height: 485px;">', unsafe_allow_html=True)
        st.markdown("<h4>🛰️ Live Spatial Tracking & Truck Locations</h4>", unsafe_allow_html=True)
        
        # TRIGGER BACKEND CALL: Pull raw array elements instantly out from isolated tracking layer
        truck_tracking_matrix = backend.get_live_truck_locations()
        
        for truck in truck_tracking_matrix:
            tag_type = "green-tag" if "Available" in truck["status"] else ("amber-tag" if "Upcoming" in truck["status"] else "red-tag")
            st.markdown(f"""
            <div class="row-item">
                <div>
                    <span style="font-weight:700;">{truck['plate']}</span> — <span style="opacity:0.7;">Driver: {truck['driver']}</span>
                    <span style="display:block; font-size:11px; opacity:0.4;">Current Location: {truck['location']}</span>
                </div>
                <span class="tag {tag_type}">{truck['status'].upper()}</span>
            </div>
            """, unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

    if st.button("← Terminate Admin Session"):
        st.session_state.clear()
        st.session_state.page = "login_gate"
        st.rerun()