# components.py
import streamlit as st
import time

def render_logo_bar():
    """Row Component: Main Brand Identifier Strip"""
    st.markdown(f"""
    <div style="display:flex; justify-content:space-between; align-items:center; padding-bottom:16px; border-bottom:1px solid rgba(65,45,21,0.35); margin-bottom:4px;">
        <div>
            <span class="hud amber" style="color:#f59e0b !important;">// logitech control engine</span>
            <div style="font-size:clamp(1rem,3vw,1.25rem); font-weight:900; letter-spacing:0.15em; margin-top:2px;">
                LOGITECH<span style="font-weight:200; opacity:0.35;"> SYSTEMS</span>
            </div>
        </div>
        <div style="text-align:right; font-family:monospace;">
            <div style="font-size:11px; opacity:0.6;">{time.strftime("%b %d, %Y")}</div>
            <div class="hud" style="margin-top:2px;">V2.1 // SECURE OPERATOR PORTAL</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

def render_page_header(eyebrow, title, sub=None, color="amber"):
    """Row Component: Unified Section Frame Title Block"""
    col = "#f59e0b" if color == "amber" else "#10b981"
    sub_html = f'<p style="font-size:11px; opacity:0.4; font-family:monospace; margin-top:6px;">{sub}</p>' if sub else ""
    st.markdown(f"""
    <div class="amb"></div>
    <div style="margin-bottom:24px;">
        <span class="hud" style="color:{col} !important;">{eyebrow}</span>
        <h1 class="ptitle">{title}</h1>
        {sub_html}
    </div>
    """, unsafe_allow_html=True)

def render_metrics_row(columns_list, data_pills):
    """Row Component: Maps data arrays across layout columns automatically"""
    for col, icon, label, val, sub in data_pills:
        with col:
            st.markdown(f"""
            <div class="gc" style="text-align:center; padding:22px 14px;">
                <span style="font-size:1.6rem;">{icon}</span>
                <span class="hud" style="display:block; margin-top:10px;">{label}</span>
                <span class="sv amber">{val}</span>
                <span style="font-size:10px; opacity:0.35; font-family:monospace;">{sub}</span>
            </div>
            """, unsafe_allow_html=True)

def render_traffic_analysis_table(fleet_data):
    """Row Component: Glass card wrapping custom live monitoring data lists"""
    st.markdown("""
    <div class="gc">
        <span class="hud amber" style="color:#f59e0b !important; display:block; margin-bottom:12px;">// Real-time Traffic Analysis & Status Log</span>
    """, unsafe_allow_html=True)
    
    for vid, name, route, status in fleet_data:
        tag_cls = "amber-tag" if status == "auto-rerouted" else ("green-tag" if status == "optimal" else ("red-tag" if status == "pre-warning" else ""))
        st.markdown(f"""
        <div class="row-item">
            <div>
                <span style="font-weight:700; font-size:11px;">{name}</span>
                <span style="opacity:0.4; font-size:10px; display:block;">System Tracking: {vid}</span>
            </div>
            <div style="text-align:center; font-size:10px; opacity:0.5; font-family:monospace;">{route}</div>
            <span class="tag {tag_cls}">{status.upper()}</span>
        </div>
        """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)