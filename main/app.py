# app.py
import sys
import os

# Force Python to read from your current active folder root
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import streamlit as st
import styles
import page_home
import page_login_gate
import page_manager
import page_driver

def main():
    """Master Multi-File Routing Switchboard Engine"""
    st.markdown(styles.GLOBAL_CSS, unsafe_allow_html=True)

    if "page" not in st.session_state:
        st.session_state.page = "home"

    route_directory_tree = {
        "home": page_home.render,
        "login_gate": page_login_gate.render,
        "manager_dashboard": page_manager.render,
        "driver_dashboard": page_driver.render
    }

    _, content_canvas_pane, _ = st.columns([0.3, 11, 0.3])
    with content_canvas_pane:
        execute_target_view = route_directory_tree.get(st.session_state.page, page_home.render)
        execute_target_view()

if __name__ == "__main__":
    main()