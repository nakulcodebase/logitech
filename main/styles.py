# styles.py
import streamlit as st
import time

"""
Logitech Command Platform - Extended Enterprise Design Token Sheet
"""

# CRITICAL FIX: Added 'r' to force Python to interpret this block as a raw string literal,
# which bypasses string tokenization issues caused by URLs containing '//' or syntax brackets.
GLOBAL_CSS = r"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700;900&display=swap');

/* Base canvas settings */
html, body, .stApp {
    background-color: #000000 !important; /* Pure Black Base Layer */
    color: #E1DCC9 !important;            /* High-Readability Cream Typography */
    font-family: 'Inter', system-ui, sans-serif;
    overflow-y: auto !important;          /* Explicitly force native vertical scrolling */
}

/* ======================================================================
   CRITICAL EXTENSION: EXPANDING APPARATUS CONTAINER SPACE
   ======================================================================
   - Increased max-width from 960px to 1440px for cinematic wide-aspect layouts.
   - Boosted bottom padding to 10rem to guarantee smooth scrolling room at the base.
*/
.block-container {
    padding: 3rem 2rem 10rem 2rem !important;
    max-width: 1440px !important; 
    margin: 0 auto !important;
}

/* Clean UI defaults */
section[data-testid="stSidebar"], header[data-testid="stHeader"] { display: none !important; }
h1, h2, h3, h4, h5, p, span, label, div { color: #E1DCC9 !important; }

/* ======================================================================
   SPACIOUS GLASS CARD MODULES
   ======================================================================
   - Padding expanded to 32px to let widgets and numbers breathe naturally.
   - Margin-bottom increased to 24px to separate spatial tracking modules.
*/
.gc {
    background: rgba(31, 21, 12, 0.45);        /* #1F150C Alpha Box */
    border: 1px solid rgba(65, 45, 21, 0.75);   /* #412D15 Design Borders */
    border-radius: 16px;
    padding: 32px 32px;                         /* Expanded interior breathing space */
    margin-bottom: 24px;                        /* Increased gap distance between rows */
    box-shadow: 0 12px 40px 0 rgba(0, 0, 0, 0.6);
}
.gc:hover { border-color: rgba(225, 220, 201, 0.25); }

/* Ambient Laser Glow Accents */
.amb {
    width: 100%;
    height: 1px;
    background: linear-gradient(to right, transparent, #412D15 30%, #412D15 70%, transparent);
    margin: 12px 0 32px 0;
}
.hud { font-family: monospace; font-size: 11px; letter-spacing: 2px; text-transform: uppercase; opacity: 0.45; }
.ptitle { font-size: clamp(1.8rem, 5vw, 2.6rem); font-weight: 900; letter-spacing: 0.22em; text-transform: uppercase; margin: 6px 0 0 0; }
.amber { color: #f59e0b !important; }
.green { color: #10b981 !important; }

/* Form Component Overrides */
div[data-testid="stTextInput"] input, div[data-testid="stTextArea"] textarea {
    background-color: rgba(0,0,0,0.6) !important;
    border: 1px solid #412D15 !important;
    color: #E1DCC9 !important;
    border-radius: 10px !important;
    padding: 14px !important; /* Larger text boxes */
    font-family: monospace !important;
}
div[data-testid="stTextInput"] input:focus, div[data-testid="stTextArea"] textarea:focus {
    border-color: #f59e0b !important;
    box-shadow: 0 0 0 2px rgba(245,158,11,0.12) !important;
}

/* Tactical Switch Button Overrides */
.stButton > button {
    background: transparent !important;
    border: 1px solid rgba(65, 45, 21, 0.85) !important;
    color: #E1DCC9 !important;
    border-radius: 10px !important;
    font-family: monospace !important;
    font-size: 12px !important;
    letter-spacing: 1.5px !important;
    padding: 12px 24px !important; /* Substantially chunkier button actions */
    width: 100% !important;
    transition: all 0.2s ease !important;
}
.stButton > button:hover { border-color: #f59e0b !important; color: #f59e0b !important; background: rgba(245,158,11,0.07) !important; }
.stButton > button[kind="primary"] { border-color: #f59e0b !important; color: #f59e0b !important; background: rgba(245,158,11,0.1) !important; }

/* Custom Badge Tags */
.tag {
    display: inline-block;
    background: rgba(65,45,21,0.5);
    border: 1px solid rgba(65,45,21,0.8);
    border-radius: 6px;
    padding: 4px 12px;
    font-size: 10px;
    font-family: monospace;
}
.tag.green-tag { background: rgba(16,185,129,0.1); border-color: rgba(16,185,129,0.4); color: #10b981 !important; }
.tag.amber-tag { background: rgba(245,158,11,0.1); border-color: rgba(245,158,11,0.4); color: #f59e0b !important; }
.tag.red-tag { background: rgba(239,68,68,0.1); border-color: rgba(239,68,68,0.35); color: #ef4444 !important; }

/* Spaced Data Grid Matrix Lists */
.row-item {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 16px 0; /* Expanded padding height for scannable data grids */
    border-bottom: 1px solid rgba(65,45,21,0.25);
    font-size: 13px;
    font-family: monospace;
}
.row-item:last-child { border-bottom: none; }
</style>
"""

def render_logo_bar():
    current_time_str = time.strftime("%b %d, %Y")
    st.markdown(f"""
    <div style="display:flex; justify-content:space-between; align-items:center; padding-bottom:20px; border-bottom:1px solid rgba(65,45,21,0.35); margin-bottom:12px;">
        <div>
            <span class="hud amber" style="color:#f59e0b !important;">LOGITECH AUTONOMOUS ENTERPRISE PLATFORM</span>
            <div style="font-size:1.5rem; font-weight:900; letter-spacing:0.2em; margin-top:4px;">
                LOGITECH<span style="font-weight:200; opacity:0.35;"> SYSTEMS</span>
            </div>
        </div>
        <div style="text-align:right; font-family:monospace;">
            <div style="font-size:12px; opacity:0.6;">{current_time_str}</div>
            <div class="hud" style="margin-top:4px; color:#f59e0b !important;">V2.1 SECURE CONSOLE ENGINE</div>
        </div>
    </div>
    """, unsafe_allow_html=True)