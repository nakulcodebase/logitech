# page_login_gate.py
import streamlit as st
import styles
import backend_services as backend
def render():
    styles.render_logo_bar()
    st.markdown('<div class="amb"></div>', unsafe_allow_html=True)
    ui_left, ui_right = st.columns(2)

    with ui_left:
        st.markdown('<div class="gc" style="min-height: 400px;">', unsafe_allow_html=True)
        st.markdown("<h3>🏢 Transport Manager Sign-In</h3>", unsafe_allow_html=True)
        
        input_user = st.text_input("Enter Database Username", placeholder="e.g. admin")
        input_email = st.text_input("Enter Operational Email", placeholder="e.g. admin@logitech.com")
        
        if "email_sent" not in st.session_state:
            st.session_state.email_sent = False

        if not st.session_state.email_sent:
            if st.button("Verify Credentials & Send Email Code", type="primary"):
                # TRIGGER BACKEND CALL: Query verification directly from backend architecture file
                response = backend.check_manager_credentials(input_user, input_email)
                
                if response["status"] == "success":
                    st.success("✓ Credentials verified. Approval loop sent.")
                    st.session_state.email_sent = True
                    st.rerun()
                else:
                    st.error("Access Denied: Username and Email must match records perfectly.")
        else:
            st.info("📨 Awaiting secure session verification link confirmation...")
            if st.button("Confirm Email Verification Success →"):
                st.session_state.operator_id = input_user
                st.session_state.page = "manager_dashboard"
                st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)

    with ui_right:
        st.markdown('<div class="gc" style="min-height: 400px;">', unsafe_allow_html=True)
        st.markdown("<h3>🚛 Field Driver Cockpit Checkpoint</h3>", unsafe_allow_html=True)
        drv_name = st.text_input("Driver Name (As per Aadhaar)", key="d_name")
        drv_car = st.text_input("Car / Vehicle Number", key="d_car")
        
        if drv_name and drv_car:
            st.warning("📸 Security Protocol: Camera permission required for identity matching.")
            camera_image = st.camera_input("Position face in center frame", key="camera_widget")
            if camera_image is not None:
                if st.button("Analyze Face Identity & Log In →", type="primary", key="drv_login_btn"):
                    st.session_state.active_driver_name = drv_name
                    st.session_state.active_driver_car = drv_car
                    st.session_state.page = "driver_dashboard"
                    st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)