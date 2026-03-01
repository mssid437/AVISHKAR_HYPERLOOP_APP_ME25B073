"""
Docstring for ClAviCode.hyperloop_v3

This is a streamlit application, helpful to keep tract of various aspects of the hyperloop pods, weather recommendationns, etc...

I am Mahith sai ME25B073, and this is my submission for the GUI subsystem of Avishkar 2026 recruitment. 

I usually do comment my code, but i kinda overdid that here, since this is an application for a recruitment process, i have added deep comments to make it easier to understand my thought process and the code itself.
"""
import streamlit as st
import pandas as pd
import random
import requests
import os
import base64
from datetime import datetime
from PIL import Image
try:
    import pydeck as pdk
except Exception:
    pdk = None

# configuring the page is one of the first steps, as any page rendered by streamlit needs to have a title

#for some reason the logo doesnt work in app so im using "image" module to make it into an icon

icon = Image.open("avilogo_background_removed.png")

# Yay! the logo i took shows up in browser, but i think due to resize issues it looks bad

# i really dont want to let down u guys by keeping a weird logo, so imma try something to resize it

icon = icon.resize((32, 32)) # gpt told me this is a good size so

# im dumb not to save the change, yup i deserved running this like 6 times.
icon.save("icon.png")

#wow its better but i still dont like it, ill get back to this if i finish rest of the app ig

st.set_page_config(
    page_title="Avishkar Hyperloop Control Centre", # this would be the name of the browser tab, or the default bookmark name

    page_icon="icon.png", # this is the icon that appears in the browser tab, and also in the bookmark

    layout="wide" # using wide layout, cuz centred one looks gay
)


# i bascially felt deafault streamlit colouring was not matching avishkar theme

# then i stumbled across st.markdown (it basically allows you to "inject" custom theme via css)
#---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# ST.MARKDOWN() = it is similar to st.write() but it helps in formatting the text inside it
#  it can create headings, subheadings using the #,##,### syntax, (also used in NOTION syntax), links, CODE BLOCKS,and css html ofc
# 
#--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# i also know i have peak skill issue in html and css, im more confident in streamlit than css n stuff atp

# so im gpting the css part for the styling (hopefully i dont get asked in interview about this)

# ------------------------------------------------------------
# MASTER UI STYLE INJECTION
# ------------------------------------------------------------
def inject_master_css():
    st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@700;800;900&display=swap');

:root {
    --neon-primary: #00ff88;
    --neon-secondary: #00e5b8;
    --panel-bg: rgba(7, 28, 24, 0.66);
    --panel-border: rgba(0, 255, 136, 0.25);
    --text-main: #d8fff1;
    --text-dim: #9fd8c1;
}

/* ===== GLOBAL BACKGROUND ===== */

/* ================================================= */
/*         SMOOTH DULL NEON CONTROL BACKGROUND      */
/* ================================================= */

[data-testid="stAppViewContainer"] {
    position: relative;
    background:
        radial-gradient(circle at 18% 24%, rgba(0,255,136,0.09), transparent 45%),
        radial-gradient(circle at 82% 76%, rgba(0,229,184,0.08), transparent 44%),
        radial-gradient(circle at 50% 12%, rgba(0,255,136,0.05), transparent 40%),
        linear-gradient(135deg, #03110f 0%, #041815 50%, #03110f 100%);
    overflow-x: hidden;
    overflow-y: auto;

}

/* Smooth moving soft light layer */
[data-testid="stAppViewContainer"]::before {
    content: "";
    position: fixed;
    top: -100%;
    left: -100%;
    width: 300%;
    height: 300%;

    background: linear-gradient(
        120deg,
        transparent 40%,
        rgba(0,255,136,0.035) 50%,
        transparent 60%
    );

    animation: smoothNeonMove 40s linear infinite;
    pointer-events: none;
}

/* Subtle vignette */
[data-testid="stAppViewContainer"]::after {
    content: "";
    position: fixed;
    inset: 0;
    box-shadow: inset 0 0 180px rgba(0,0,0,0.75);
    pointer-events: none;
}

/* Seamless animation */
@keyframes smoothNeonMove {
    0% {
        transform: translateX(-10%) translateY(-10%) rotate(20deg);
    }
    100% {
        transform: translateX(10%) translateY(10%) rotate(20deg);
    }
}
/* Subtle grid overlay */
.main::before {
    content: "";
    position: fixed;
    inset: 0;
    background-image:
        linear-gradient(rgba(0,255,136,0.05) 1px, transparent 1px),
        linear-gradient(90deg, rgba(0,255,136,0.05) 1px, transparent 1px);
    background-size: 40px 40px;
    pointer-events: none;
}

/* ===== HERO HEADER ===== */
.hero-header {
    width: min(820px, 94%);
    margin: 2px auto 24px auto;
    padding: 8px 10px 10px 10px;
    text-align: center;
    border: 1px solid rgba(0,255,136,0.26);
    border-radius: 12px;
    background: linear-gradient(125deg, rgba(8,34,29,0.62), rgba(5,22,18,0.55));
    box-shadow: inset 0 0 20px rgba(0,255,136,0.08), 0 0 22px rgba(0,255,136,0.10);
}

.hero-main {
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    gap: 2px;
}

.hero-kicker-line,
.hero-loop-line,
.hero-control-line {
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 12px;
    flex-wrap: wrap;
}

.hero-loop-line {
    gap: 0;
}

.hero-heading-text {
    font-family: "Montserrat", sans-serif;
    color: var(--neon-primary);
    font-weight: 800;
    text-transform: uppercase;
    text-shadow:
        0 0 8px rgba(0,255,136,0.68),
        0 0 16px rgba(0,255,136,0.34);
}

.hero-kicker-line .hero-heading-text {
    color: #e8fff5;
    font-size: clamp(1.75rem, 3.8vw, 2.45rem);
    letter-spacing: 9.6px;
    text-shadow:
        0 0 10px rgba(0,255,136,0.86),
        0 0 26px rgba(0,255,136,0.48);
}

.hero-loop-line .hero-heading-text {
    font-size: clamp(1.45rem, 3.25vw, 1.95rem);
    letter-spacing: 3.3px;
    opacity: 0.9;
}

.hero-control-line .hero-heading-text {
    font-size: clamp(0.96rem, 1.9vw, 1.22rem);
    letter-spacing: 4.3px;
    opacity: 0.82;
}

.hero-logo {
    width: 64px;
    height: 64px;
    object-fit: contain;
    margin: 0 -2px;
    transform-origin: center;
    filter:
        brightness(1.08)
        saturate(1.22)
        drop-shadow(0 0 12px rgba(0,255,136,0.9))
        drop-shadow(0 0 34px rgba(0,255,136,0.7))
        drop-shadow(0 0 56px rgba(0,255,136,0.46));
    animation: heroLogoHighPulse 3s ease-in-out infinite;
}

.hero-logo-fallback {
    width: 18px;
    height: 18px;
    background: #00ff88;
    transform: rotate(45deg);
    box-shadow: 0 0 12px rgba(0,255,136,0.86);
    animation: heroFallbackHighPulse 3s ease-in-out infinite;
}

@keyframes heroLogoHighPulse {
    0%, 100% {
        transform: scale(1);
        filter:
            brightness(1.06)
            saturate(1.18)
            drop-shadow(0 0 12px rgba(0,255,136,0.85))
            drop-shadow(0 0 30px rgba(0,255,136,0.62))
            drop-shadow(0 0 52px rgba(0,255,136,0.4));
    }
    50% {
        transform: scale(1.05);
        filter:
            brightness(1.2)
            saturate(1.35)
            drop-shadow(0 0 26px rgba(0,255,136,1))
            drop-shadow(0 0 64px rgba(0,255,136,0.94))
            drop-shadow(0 0 96px rgba(0,255,136,0.62));
    }
}

@keyframes heroFallbackHighPulse {
    0%, 100% {
        transform: rotate(45deg) scale(1);
        box-shadow: 0 0 10px rgba(0,255,136,0.7);
    }
    50% {
        transform: rotate(45deg) scale(1.08);
        box-shadow: 0 0 24px rgba(0,255,136,0.98);
    }
}

.hero-rail {
    width: min(540px, 82%);
    height: 2px;
    margin: 10px auto 9px auto;
    border-radius: 999px;
    background: linear-gradient(90deg, transparent, rgba(0,255,136,0.86), transparent);
    box-shadow: 0 0 12px rgba(0,255,136,0.5);
}

.hero-subtitle {
    color: var(--text-dim);
    font-size: 0.86rem;
    letter-spacing: 3.3px;
    margin-top: 3px;
    text-transform: uppercase;
    opacity: 0.95;
}

/* ===== SECTION HEADERS ===== */
h2, h3 {
    color: var(--neon-primary) !important;
    font-weight: 600 !important;
    letter-spacing: 1.3px;
    text-shadow: 0 0 8px rgba(0,255,136,0.5);
}

@media (max-width: 640px) {
    .hero-kicker-line .hero-heading-text {
        font-size: 1.4rem;
        letter-spacing: 5.2px;
    }
    .hero-loop-line .hero-heading-text {
        font-size: 1.16rem;
        letter-spacing: 1.9px;
    }
    .hero-control-line .hero-heading-text {
        font-size: 0.86rem;
        letter-spacing: 2.4px;
    }
    .hero-logo {
        width: 50px;
        height: 50px;
    }
    .hero-logo-fallback {
        width: 14px;
        height: 14px;
    }
    .hyperloop_section_module_title,
.section-module-title {
        font-size: 1.1rem;
    }
}

/* ================================================= */
/* ================== METRICS ====================== */
/* ================================================= */

/* Card Container */
[data-testid="stMetric"] {
    background: rgba(13, 38, 38, 0.6);
    border: 1px solid rgba(0,255,136,0.2);
    border-radius: 14px;
    padding: 20px 20px;
    backdrop-filter: blur(6px);
    transition: all 0.3s ease;

    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
}

/* Hover effect */
[data-testid="stMetric"]:hover {
    border: 1px solid rgba(0,255,136,0.5);
    box-shadow: 0 0 20px rgba(0,255,136,0.25);
    transform: translateY(-4px);
}

/* Metric Label */
[data-testid="stMetricLabel"] {
    color: #00ffcc !important;
    font-size: 14px !important;
    font-weight: 700;
    letter-spacing: 1.5px;
    text-transform: uppercase;

    background: rgba(0, 255, 136, 0.15);
    padding: 6px 14px;
    border-radius: 8px;
    display: inline-block;

    border: 1px solid rgba(0, 255, 136, 0.4);
    box-shadow: 0 0 8px rgba(0, 255, 136, 0.35);

    margin-bottom: 18px !important;
    text-align: center !important;
}

/* Metric Value */
[data-testid="stMetricValue"] {
    color: #e6fff5;
    font-size: 48px !important;
    font-weight: 800;
    text-align: center !important;
    margin-top: 5px !important;
    text-shadow: none;
}

/* ================================================= */

/* ===== BUTTONS ===== */
.stButton>button {
    background: linear-gradient(130deg, #0e342a 0%, #125640 100%);
    color: #f4fff9 !important;
    font-weight: 700;
    letter-spacing: 0.5px;
    border: 1px solid rgba(0, 255, 136, 0.48);
    border-radius: 10px;
    padding: 12px 24px;
    transition: all 0.3s ease;
    box-shadow: inset 0 0 12px rgba(0,255,136,0.09), 0 0 9px rgba(0,255,136,0.22);
}

.stButton>button:hover {
    background: linear-gradient(130deg, #137655 0%, #0fa96f 100%);
    color: #f5fff9 !important;
    border-color: rgba(0, 255, 136, 0.75);
    transform: translateY(-2px);
    box-shadow: 0 0 20px rgba(0,255,136,0.45);
}

.stButton>button:focus,
.stButton>button:focus-visible {
    outline: none !important;
    color: #f5fff9 !important;
    border-color: rgba(0, 255, 136, 0.8);
    box-shadow:
        0 0 0 2px rgba(0,255,136,0.22),
        0 0 18px rgba(0,255,136,0.35) !important;
}

/* Sidebar action controls */
[data-testid="stSidebar"] .stButton button {
    background: linear-gradient(135deg, #4f1f24 0%, #a93546 100%);
    border: 1px solid rgba(255, 111, 125, 0.7);
    color: #fff7f8 !important;
    box-shadow: inset 0 0 10px rgba(255, 135, 150, 0.14), 0 0 12px rgba(255, 106, 130, 0.28);
}

[data-testid="stSidebar"] .stButton button:hover {
    background: linear-gradient(135deg, #702a33 0%, #d1465b 100%);
    box-shadow: 0 0 18px rgba(255, 106, 130, 0.45);
}

[data-testid="stSidebar"] .stDownloadButton button {
    background: linear-gradient(130deg, #114034 0%, #16755a 100%);
    border: 1px solid rgba(81, 255, 186, 0.62);
    color: #f2fff9 !important;
}

[data-testid="stSidebar"] .stDownloadButton button:hover {
    background: linear-gradient(130deg, #16624b 0%, #1b916d 100%);
}

/* Sidebar export trigger button */
div.st-key-export_trigger_btn button {
    background: linear-gradient(135deg, #0f5c47 0%, #13a778 100%) !important;
    border: 1px solid rgba(120, 255, 205, 0.84) !important;
    color: #f6fff9 !important;
    box-shadow:
        inset 0 0 10px rgba(160, 255, 220, 0.12),
        0 0 14px rgba(0, 255, 136, 0.42) !important;
}

div.st-key-export_trigger_btn button:hover {
    background: linear-gradient(135deg, #13966f 0%, #18d495 100%) !important;
    border-color: rgba(198, 255, 231, 0.98) !important;
    box-shadow:
        inset 0 0 10px rgba(189, 255, 231, 0.2),
        0 0 24px rgba(0, 255, 136, 0.62) !important;
}

div.st-key-export_trigger_btn button:focus,
div.st-key-export_trigger_btn button:focus-visible {
    outline: none !important;
    border-color: rgba(210, 255, 236, 1) !important;
    box-shadow:
        0 0 0 2px rgba(142, 255, 210, 0.28),
        0 0 22px rgba(0, 255, 136, 0.58) !important;
}

/* ===== DATAFRAME ===== */
[data-testid="stDataFrame"] {
    background-color: rgba(13, 38, 38, 0.6);
    border: 1px solid rgba(0, 255, 136, 0.3);
    border-radius: 8px;
}

/* ===== SIDEBAR ===== */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #081616 0%, #0d2626 100%);
    border-right: 2px solid rgba(0, 255, 136, 0.2);
}

/* Force sidebar vertical scroll when content exceeds viewport */
[data-testid="stSidebarContent"],
[data-testid="stSidebar"] > div:first-child {
    height: 100vh;
    overflow-y: auto !important;
    overflow-x: hidden;
}

/* ===== ALERT BOXES ===== */
.stAlert {
    background-color: rgba(13, 38, 38, 0.8);
    border-left: 4px solid #00ff88;
    border-radius: 4px;
    box-shadow: 0 0 10px rgba(0,255,136,0.2);
}

/* ===== TEXT COLORS ===== */
p, span, div, label {
    color: #c0e5d5 !important;
}

/* ===== TABS ===== */
.stTabs [data-baseweb="tab-list"] {
    gap: 10px;
}

.stTabs [data-baseweb="tab"] {
    background-color: rgba(13, 38, 38, 0.6);
    color: #00ff88;
    border: 1px solid rgba(0, 255, 136, 0.3);
    border-radius: 6px 6px 0 0;
    font-weight: 500;
    transition: all 0.3s ease;
}

.stTabs [data-baseweb="tab"]:hover {
    box-shadow: 0 0 10px rgba(0,255,136,0.4);
}

.stTabs [aria-selected="true"] {
    background: linear-gradient(180deg, #00ff88 0%, #00cc70 100%);
    color: #081616;
    border: none;
    box-shadow: 0 0 15px rgba(0,255,136,0.6);
}

/* ===== DIVIDER ===== */
hr {
    border-color: rgba(0, 255, 136, 0.2);
}

/* ===== SELECT BOX ===== */
[data-baseweb="select"] {
    background-color: rgba(13, 38, 38, 0.6);
}

/* ===== ACTIVE STATUS PULSE ===== */
.status-active {
    color: #00ff88;
    font-weight: bold;
    animation: pulseGlow 1.8s infinite;
}

/* ===== HYBRID SECTION HEADER ===== */
.hyperloop_section_module,
.section-module {
    position: relative;
    display: flex;
    align-items: center;
    gap: 12px;
    background: linear-gradient(135deg, rgba(10,40,34,0.68), rgba(8,26,22,0.5));
    border: 1px solid var(--panel-border);
    padding: 14px 20px;
    margin-top: 45px;
    margin-bottom: 25px;
    border-radius: 10px;
    backdrop-filter: blur(6px);
    box-shadow: inset 0 0 12px rgba(0,255,136,0.07), 0 0 12px rgba(0,255,136,0.08);
}

.hyperloop_section_module::after,
.section-module::after {
    content: "";
    position: absolute;
    bottom: 0;
    left: 16px;
    right: 16px;
    height: 1px;
    background: linear-gradient(90deg, transparent, rgba(0,255,136,0.58), transparent);
}

.hyperloop_section_module_title,
.section-module-title {
    font-size: 1.35rem;
    font-weight: 700;
    color: var(--neon-primary);
    letter-spacing: 1.4px;
}

.hyperloop_section_module_dot,
.section-module-dot {
    width: 11px;
    height: 11px;
    background-color: var(--neon-primary);
    border-radius: 50%;
    box-shadow: 0 0 10px var(--neon-primary);
    animation: moduleDotPulse 1.8s ease-in-out infinite;
}

@keyframes moduleDotPulse {
    0% { transform: scale(0.85); opacity: 0.55; }
    50% { transform: scale(1.1); opacity: 1; }
    100% { transform: scale(0.85); opacity: 0.55; }
}

/* ============================= */
/*     COMPACT METRIC STYLE      */
/* ============================= */

.hyperloop_compact_metric [data-testid="stMetric"],
.compact-metric [data-testid="stMetric"] {
    padding: 18px 18px !important;
}

.hyperloop_compact_metric [data-testid="stMetricLabel"],
.compact-metric [data-testid="stMetricLabel"] {
    font-size: 12px !important;
    padding: 5px 12px !important;
    margin-bottom: 12px !important;
}

.hyperloop_compact_metric [data-testid="stMetricValue"],
.compact-metric [data-testid="stMetricValue"] {
    font-size: 34px !important;   /* smaller than global 48px */
    font-weight: 700 !important;
}

.hyperloop_section_divider,
.section-divider {
    border: none;
    height: 1px;
    margin-top: 6px;
    margin-bottom: 25px;

    background: linear-gradient(
        90deg,
        transparent,
        rgba(0,255,136,0.4),
        transparent
    );
}

/* ============================= */
/*   COMPARISON GLOWING LABEL   */
/* ============================= */

.hyperloop_compact_label,
.compact-label {
    display: inline-block;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 1.5px;
    text-transform: uppercase;
    color: #00ffcc;

    background: rgba(0, 255, 136, 0.15);
    padding: 6px 14px;
    border-radius: 8px;

    border: 1px solid rgba(0, 255, 136, 0.4);
    box-shadow: 0 0 10px rgba(0, 255, 136, 0.45);

    margin-bottom: 16px;
}

/* Prevent value breaking like "Operation al" */
.hyperloop_compact_value,
.compact-value {
    font-size: 32px;
    font-weight: 700;
    color: #e6fff5;

    white-space: nowrap;        /* prevents splitting */
}

/* Pod comparison cards: match standard panel resting style */
.hyperloop_comparison_card,
.comparison-card {
    background: rgba(13,38,38,0.6);
    border: 1px solid rgba(0,255,136,0.2);
    border-radius: 14px;
    padding: 25px 20px;
    text-align: center;
    backdrop-filter: blur(6px);
    box-shadow: none;
    transition: all 0.25s ease;
}

.hyperloop_comparison_card:hover,
.comparison-card:hover {
    border: 1px solid rgba(0,255,136,0.5);
    box-shadow: 0 0 20px rgba(0,255,136,0.25);
    transform: translateY(-4px);
}
            /* Multiselect background */
[data-baseweb="select"] > div {
    background-color: rgba(0,255,136,0.08) !important;
    border: 1px solid rgba(0,255,136,0.4) !important;
    border-radius: 8px !important;
}

/* Selected values inside multiselect */
[data-baseweb="tag"] {
    background-color: rgba(0,255,136,0.15) !important;
    color: #00ff88 !important;
    border: 1px solid rgba(0,255,136,0.4) !important;
}

/* ================= CLEAN NEON SLIDER ================= */

/* Main slider rail */
[data-baseweb="slider"] [role="presentation"] > div {
    background: rgba(255,255,255,0.15) !important;
    border-radius: 10px !important;
}

/* Active filled portion */
[data-baseweb="slider"] div[role="progressbar"] {
    height: 4px !important;
    background: linear-gradient(90deg, #00ff88 0%, #00e67a 100%) !important;
    border-radius: 10px !important;
}

/* Slider thumb (all states) */
[data-baseweb="slider"] div[role="slider"],
[data-baseweb="slider"] div[role="slider"]:hover,
[data-baseweb="slider"] div[role="slider"]:active,
[data-baseweb="slider"] div[role="slider"]:focus,
[data-baseweb="slider"] div[role="slider"]:focus-visible {
    width: 18px !important;
    height: 18px !important;
    background-color: #00ff88 !important;
    border: 1px solid #00ff88 !important;
    outline: none !important;
    box-shadow:
        0 0 0 2px rgba(0,255,136,0.25),
        0 0 14px rgba(0,255,136,0.7) !important;
    color: #00ff88 !important;
}

/* Prevent red/invalid coloring on slider's numeric inputs */
[data-baseweb="slider"] input,
[data-baseweb="slider"] input:focus,
[data-baseweb="slider"] input:active,
[data-baseweb="slider"] input:invalid,
[data-baseweb="slider"] input[aria-invalid="true"] {
    color: #00ff88 !important;
    border-color: rgba(0,255,136,0.45) !important;
    caret-color: #00ff88 !important;
    box-shadow: none !important;
}

/* Hard override Streamlit default red slider fill */
[data-testid="stSlider"] div[style*="rgb(255, 75, 75)"],
[data-testid="stSlider"] div[style*="rgb(255,75,75)"],
[data-testid="stSlider"] div[style*="#ff4b4b"],
[data-testid="stSlider"] div[style*="255, 75, 75"] {
    background-color: #00ff88 !important;
    background: linear-gradient(90deg, #00ff88 0%, #00e67a 100%) !important;
}

/* Theme token fallback in case slider uses theme variables */
:root,
[data-testid="stAppViewContainer"] {
    --primary-color: #00ff88 !important;
    --primary-color-rgb: 0, 255, 136 !important;
    --red-70: #00ff88 !important;
    --red-80: #00e67a !important;
}

/* Remove ugly number box highlight */
input[type="number"] {
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
}

/* ================= ADDITIONAL FEATURES REDESIGN ================= */
.hyperloop_feature_tab_active_wrap,
.feature-tab-active-wrap {
    width: 100%;
    padding-top: 4px;
    padding-bottom: 5px;
}

.hyperloop_feature_tab_active_text,
.feature-tab-active-text {
    text-align: center;
    font-size: 0.95rem;
    font-weight: 800;
    letter-spacing: 0.8px;
    color: #00ff88;
    transform: scale(1.05);
    text-shadow:
        0 0 8px rgba(0,255,136,0.55),
        0 0 16px rgba(0,255,136,0.28);
}

.hyperloop_feature_tab_active_line,
.feature-tab-active-line {
    width: 64%;
    height: 2px;
    margin: 8px auto 0 auto;
    border-radius: 999px;
    background: linear-gradient(90deg, #00b968 0%, #00ff88 50%, #00b968 100%);
    box-shadow: 0 0 12px rgba(0,255,136,0.65);
    animation: activeTabPulse 1.5s ease-in-out infinite alternate;
}

@keyframes activeTabPulse {
    0% { opacity: 0.55; transform: scaleX(0.92); }
    100% { opacity: 1; transform: scaleX(1); }
}

.hyperloop_feature_shell,
.feature-shell {
    background: linear-gradient(145deg, rgba(10,35,30,0.72), rgba(8,22,19,0.5));
    border: 1px solid rgba(0,255,136,0.28);
    border-radius: 14px;
    padding: 18px 18px 8px 18px;
    margin-top: 8px;
    box-shadow: inset 0 0 14px rgba(0,255,136,0.08), 0 0 16px rgba(0,255,136,0.08);
}

.hyperloop_feature_title,
.feature-title {
    font-size: 0.98rem;
    font-weight: 700;
    color: #00ff88;
    letter-spacing: 1.2px;
    margin-bottom: 14px;
    text-transform: uppercase;
}

.hyperloop_feature_alert,
.feature-alert {
    border-left: 4px solid #00ff88;
    background: rgba(0, 255, 136, 0.08);
    border-radius: 8px;
    padding: 10px 12px;
    margin: 8px 0;
}

.hyperloop_feature_alert.warn,
.feature-alert.warn {
    border-left-color: #ffd166;
    background: rgba(255, 209, 102, 0.10);
}

.hyperloop_feature_alert.bad,
.feature-alert.bad {
    border-left-color: #ff5f7a;
    background: rgba(255, 95, 122, 0.10);
}

.hyperloop_feature_fact,
.feature-fact {
    border: 1px solid rgba(0,255,136,0.25);
    border-radius: 10px;
    padding: 12px 14px;
    margin: 10px 0;
    background: linear-gradient(120deg, rgba(0,255,136,0.14), rgba(6,27,23,0.52));
    box-shadow: inset 0 0 10px rgba(0,255,136,0.07);
}

/* Additional Features nav buttons */
div.st-key-feature_nav_maint button,
div.st-key-feature_nav_facts button,
div.st-key-feature_nav_map button {
    text-transform: uppercase;
    letter-spacing: 1px !important;
    background: linear-gradient(130deg, #11352b 0%, #155543 100%) !important;
    border: 1px solid rgba(0,255,136,0.35) !important;
    color: #dffff1 !important;
}

div.st-key-feature_nav_maint button:hover,
div.st-key-feature_nav_facts button:hover,
div.st-key-feature_nav_map button:hover {
    background: linear-gradient(130deg, #18644e 0%, #1f8667 100%) !important;
    box-shadow: 0 0 16px rgba(0,255,136,0.34) !important;
}

.hyperloop_feature_map_card,
.feature-map-card {
    margin: 10px 0 14px 0;
    padding: 10px 12px;
    border: 1px solid rgba(0,255,136,0.24);
    border-radius: 10px;
    background: rgba(0,255,136,0.05);
}

.hyperloop_feature_map_top,
.feature-map-top {
    display: flex;
    justify-content: space-between;
    align-items: center;
    font-size: 0.93rem;
    margin-bottom: 8px;
}

.hyperloop_feature_track,
.feature-track {
    height: 8px;
    border-radius: 999px;
    background: rgba(255,255,255,0.13);
    overflow: hidden;
    border: 1px solid rgba(0,255,136,0.18);
}

.hyperloop_feature_track_fill,
.feature-track-fill {
    height: 100%;
    border-radius: 999px;
    background: linear-gradient(90deg, #00ff88 0%, #00d876 100%);
    box-shadow: 0 0 12px rgba(0,255,136,0.55);
}

.hyperloop_feature_map_meta,
.feature-map-meta {
    margin-top: 8px;
    font-size: 0.82rem;
    opacity: 0.92;
}

/* POD MAP legend */
.hyperloop_map_legend,
.map-legend {
    display: flex;
    flex-wrap: wrap;
    gap: 10px;
    margin: 8px 0 14px 0;
}

/* Refresh Button Styling */
div.st-key-refresh_fact_burst button {
    display: block;
    width: 100%;
    margin: 2px 0 14px 0;
    background: linear-gradient(130deg, rgba(9, 34, 29, 0.8) 0%, rgba(12, 45, 37, 0.8) 100%) !important;
    color: #ccebdd !important;
    border: 1px solid rgba(110, 220, 176, 0.22) !important;
    font-weight: 700;
    border-radius: 10px;
    text-shadow: none;
    box-shadow:
        0 0 0 1px rgba(0, 255, 136, 0.05) inset,
        0 0 4px rgba(0, 255, 136, 0.06);
    transition: all 0.25s ease-in-out;
}

div.st-key-refresh_fact_burst button:hover {
    transform: translateY(-1px);
    box-shadow:
        0 0 0 1px rgba(0, 255, 136, 0.07) inset,
        0 0 6px rgba(0, 255, 136, 0.09);
    border-color: rgba(142, 239, 201, 0.3) !important;
    background: linear-gradient(130deg, rgba(10, 41, 34, 0.84) 0%, rgba(14, 53, 43, 0.84) 100%) !important;
}

div.st-key-refresh_fact_burst button:focus,
div.st-key-refresh_fact_burst button:focus-visible {
    outline: none !important;
    box-shadow:
        0 0 0 2px rgba(161, 250, 213, 0.1),
        0 0 6px rgba(0, 255, 136, 0.1) !important;
}

/* Fun Fact Alert Style */
.hyperloop_feature_fact_alert,
.feature-fact-alert {
    padding: 18px 22px;
    border-radius: 14px;
    margin-bottom: 18px;
    font-size: 16px;
    background: linear-gradient(90deg, rgba(0,255,136,0.08), rgba(0,255,136,0.02));
    border-left: 5px solid #00ff88;
    color: #ccffee;
    font-weight: 500;
    transition: all 0.25s ease;
}

.hyperloop_feature_fact_alert:hover,
.feature-fact-alert:hover {
    transform: translateX(4px);
}
.hyperloop_map_legend_chip,
.map-legend-chip {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    padding: 8px 12px;
    border-radius: 999px;
    border: 1px solid rgba(0,255,136,0.24);
    background: rgba(0,255,136,0.08);
    font-size: 0.82rem;
}

.hyperloop_map_legend_dot,
.map-legend-dot {
    width: 9px;
    height: 9px;
    border-radius: 50%;
}

.dot-operational { background: #00ff88; box-shadow: 0 0 8px rgba(0,255,136,0.8); }
.dot-docked { background: #37beff; box-shadow: 0 0 8px rgba(55,190,255,0.8); }
.dot-maint { background: #ff7890; box-shadow: 0 0 8px rgba(255,120,144,0.8); }

/* ================= AUTH UI ================= */
.hyperloop_auth_shell,
.auth-shell {
    margin-top: 8vh;
    text-align: center;
}

.hyperloop_auth_title,
.auth-title {
    color: #00ff88;
    font-size: 2rem;
    font-weight: 800;
    letter-spacing: 2px;
    text-transform: uppercase;
    text-shadow: 0 0 10px rgba(0,255,136,0.55);
    margin-bottom: 6px;
}

.hyperloop_auth_subtitle,
.auth-subtitle {
    color: #9fd8c1;
    letter-spacing: 2px;
    margin-bottom: 18px;
}

div[data-testid="stForm"] {
    background: linear-gradient(140deg, rgba(8,34,29,0.78), rgba(5,22,18,0.66));
    border: 1px solid rgba(0,255,136,0.36);
    border-radius: 14px;
    padding: 16px 18px 10px 18px;
    box-shadow: inset 0 0 14px rgba(0,255,136,0.08), 0 0 14px rgba(0,255,136,0.12);
}

div.st-key-login_submit button {
    background: linear-gradient(130deg, #185441 0%, #238f6d 100%) !important;
    color: #f2fff9 !important;
    border: 1px solid rgba(0,255,136,0.65) !important;
    font-weight: 700 !important;
}

div.st-key-login_submit button:hover {
    box-shadow: 0 0 14px rgba(0,255,136,0.35) !important;
}

.hyperloop_role_badge,
.role-badge {
    display: inline-block;
    width: 100%;
    text-align: center;
    background: linear-gradient(130deg, rgba(0,255,136,0.16), rgba(4,24,20,0.72));
    border: 1px solid rgba(0,255,136,0.42);
    border-radius: 10px;
    padding: 8px 10px;
    color: #dffff1;
    font-weight: 700;
    box-shadow: 0 0 12px rgba(0,255,136,0.18);
    margin-bottom: 8px;
}

div.st-key-logout_btn button {
    background: linear-gradient(130deg, #3f2429 0%, #6d2f39 100%) !important;
    border: 1px solid rgba(255, 126, 142, 0.65) !important;
    color: #fff3f5 !important;
}

@keyframes pulseGlow {
    0% { text-shadow: 0 0 5px #00ff88; }
    50% { text-shadow: 0 0 20px #00ff88; }
    100% { text-shadow: 0 0 5px #00ff88; }
}

</style>
""", unsafe_allow_html=True) # just to make it understand its html and css, we toggle "unsafe_allow_html" to TRUE


inject_master_css()


# now that, that is done, lets go to the real stuff 

#---------------------------------------------------------------------------------------------------------------------------------------------
# SESSION_STATE =  from what i understand, every interaction with a "widget" (like a button, slider, etc) will RERUN the entire script

# so if we store  data in normal python variable in script, they will be reset on every interaction with the app

# streamlit has a special "memory Box" called session_state, it usually works outside the script flow, storing data in this, will help us keep track of data better

# Every Browser user has its own "session", "memory box", so we can store user specific data in session_state

#---------------------------------------------------------------------------------------------------------------------------------------------

USERS = {
    "admin": {"password": "1234", "role": "Admin"},
}

ROLE_LEVELS = {"Viewer": 1, "Controller": 2, "Operator": 3, "Admin": 999}


# the commenting from now on, is done when im towards the end, (unlike the prev ones which look like loaf and childish)


if 'pods' not in st.session_state:  # this statement is necessary for running the session the first time, else it will show error as  "pods" are not defined

    st.session_state.pods = [
        {'name': 'Avishkar-1', 'speed': 1050, 'battery': 89, 'status': 'Operational'},
        {'name': 'Avishkar-2', 'speed': 980, 'battery': 76, 'status': 'Operational'},
        {'name': 'Avishkar-3', 'speed': 0, 'battery': 100, 'status': 'Docked'},
        {'name': 'Avishkar-4', 'speed': 1120, 'battery': 92, 'status': 'Operational'},
        {'name': 'Avishkar-5', 'speed': 0, 'battery': 45, 'status': 'Maintenance'},
        {'name': 'Avishkar-6', 'speed': 900, 'battery': 99, 'status': 'Operational'},
        {'name': 'Avishkar-7', 'speed': 0, 'battery': 60, 'status': 'Docked'},
    ]

# adding basic weather data caching as it is more efficient than calling api everytime we click a button ( courtesy of streamlit rerun everytime talent)
if 'weather_cache' not in st.session_state:
    st.session_state.weather_cache = None
    st.session_state.weather_time = 0
if 'api_status' not in st.session_state:
    st.session_state.api_status = "Disconnected"
if 'feature_view' not in st.session_state:
    st.session_state.feature_view = "MAINTENANCE"
if 'feature_facts' not in st.session_state:
    st.session_state.feature_facts = []
if 'pod_wear' not in st.session_state:
    st.session_state.pod_wear = {pod['name']: 0.0 for pod in st.session_state.pods}
if 'session_logs' not in st.session_state:
    st.session_state.session_logs = []
if "export_approved" not in st.session_state:
    st.session_state.export_approved = False
if "export_requester_name" not in st.session_state:
    st.session_state.export_requester_name = ""
if "export_requester_username" not in st.session_state:
    st.session_state.export_requester_username = ""
if "export_download_b64" not in st.session_state:
    st.session_state.export_download_b64 = ""
if "export_download_name" not in st.session_state:
    st.session_state.export_download_name = ""
if "sidebar_notice" not in st.session_state:
    st.session_state.sidebar_notice = ""
if "authenticated" not in st.session_state:
    st.session_state.authenticated = False
if "username" not in st.session_state:
    st.session_state.username = ""
if "role" not in st.session_state:
    st.session_state.role = ""
if "login_error" not in st.session_state:
    st.session_state.login_error = ""


# i initially thought of showing different required sections of the app based on the role of the user, 
# but that would be a pain to maintain and also not very secure as the user can just change the url to access the section which is not meant for them,
# so i just put one user "admin" for now, maybe in future i can think of something 

def check_access(required_role):
    current_role = st.session_state.get("role", "")
    return ROLE_LEVELS.get(current_role, 0) >= ROLE_LEVELS.get(required_role, 99) # the get function here is simply to check if the role number 
                                                          # if the role is not found in the ROLE_LEVELS dict, it defaults to 99 which is higher than any defined role, effectively denying access
                                                        # we could simply compare role names, but numbers we can use to easily compare and incase a new role comes, we can add it easily
                                                        # some peak research i did to understand this :)


# ig this is self explanatory, basic logout func
# setting all necessary session variables to default and running script again
# we gotta set things to default  cuz rerunning wont start a "new session" apparently

def logout():
    st.session_state.authenticated = False
    st.session_state.username = ""
    st.session_state.role = ""
    st.session_state.login_error = ""
    st.session_state.export_approved = False
    st.session_state.export_requester_name = ""
    st.session_state.export_requester_username = ""
    st.session_state.export_download_b64 = ""
    st.session_state.export_download_name = ""
    st.session_state.sidebar_notice = ""
    st.rerun() # cool command, it basically runs the script again from begining


# this functionality thought came into my mind when i was thinking of security, debugging and export button enhancements
# this block keeps track of all the things a user interacts with in a session, its basic, but its soemthing
# it thought i could add this in the export function as well (just a feature enhancement)
# also if some russian hackers come messing we will have track of it ( heheheheh)
def _append_session_log(action, pod_name="ALL", **details):
    log_entry = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "action": action,
        "pod": pod_name,
    }
    log_entry.update(details)
    st.session_state.session_logs.append(log_entry)
    st.session_state.session_logs = st.session_state.session_logs[-200:] # the 200 bit is just the cap limit, as it lagged like hell when i didnt add it before

#on a thought i got later on, i made sure few sections like export and emergency stop, have an extra layer of auth ( u shall see later on)
# so that even if russian hackers attack it, they wont cause much damage ( i heard avishkar is alr low on budget :P)


# this bit is just validating credentials ( uk basic russian hackers, dont try to brute force it, you will just get blocked by streamlit's rate limit 0_0)
# also if auth rules evolve later, there is only one place to patch
def _credentials_valid(username, password):
    user = USERS.get(username.strip())
    return bool(user and password == user["password"])


# this bit i felt proud after upgrading, i initially thought of keeping static battery levels of pods,

# but then realistically battery drops, i was thinking to add that here
# then eventually pod wear and tear also came, so i added that as well
def _simulate_wear_and_update_pods():
    for pod in st.session_state.pods:
        pod_name = pod["name"]
        if pod_name not in st.session_state.pod_wear:
            st.session_state.pod_wear[pod_name] = 0.0

        wear_delta = random.uniform(0.1, 1.5) # oh yeah, i used random.uniform here instead of casual random to keep it natural
        st.session_state.pod_wear[pod_name] = min(
            100.0, st.session_state.pod_wear[pod_name] + wear_delta
        )

        battery_before = float(pod["battery"])
        battery_after = max(0.0, battery_before - (wear_delta * 0.2)) #again just random battery drop, i thought instead of using random func here, i would relate it with wear
        pod["battery"] = round(battery_after, 1)

        _append_session_log( #making sure to log these updates uk
            "pod_update",
            pod_name=pod_name,
            speed=pod["speed"],
            battery=pod["battery"],
            wear_pct=round(st.session_state.pod_wear[pod_name], 2),
            status=pod["status"],
        )


# this block prepares the export data in dataframe, using pandas, uk adding the hacker identity and emergency stop has been used or not etc

def _build_export_dataframe():
    df_export = pd.DataFrame(st.session_state.session_logs)
    if df_export.empty:
        df_export = pd.DataFrame(
            columns=[
                "timestamp", "action", "pod", "speed", "battery", "wear_pct",
                "status", "reason", "authorized_by"
            ]
        )

    emergency_used = bool(
        len(df_export[df_export["action"].isin(["emergency_stop", "emergency_stop_before", "emergency_stop_after"])]) # this bit tricky, but just checks (Did any emergency stop action occur? )
    ) if "action" in df_export.columns else False

    df_export["requested_by_name"] = st.session_state.export_requester_name
    df_export["requested_by_username"] = st.session_state.export_requester_username
    df_export["emergency_stop_used"] = "YES" if emergency_used else "NO"
    return df_export


# another sidethought "how do we check why needed to stop all the pods? was it a real emergency or just some hacker clicking buttons?"
# so i thought it would be wise to add "snapshots" of before and after
# # yes, this is extra bookkeeping, but it saves hours when things go sideways
def _execute_emergency_stop(auth_username, reason):
    before_snapshot = [dict(pod) for pod in st.session_state.pods]

    for pod in st.session_state.pods:
        pod["speed"] = 0

    after_snapshot = [dict(pod) for pod in st.session_state.pods]

    for pod in before_snapshot:
        _append_session_log( #logging part
            "emergency_stop_before",
            pod_name=pod["name"],
            speed=pod["speed"],
            battery=pod["battery"],
            wear_pct=round(st.session_state.pod_wear.get(pod["name"], 0.0), 2),
            status=pod["status"],
            reason=reason,
            authorized_by=auth_username,
        )

    for pod in after_snapshot:
        _append_session_log(
            "emergency_stop_after",
            pod_name=pod["name"],
            speed=pod["speed"],
            battery=pod["battery"],
            wear_pct=round(st.session_state.pod_wear.get(pod["name"], 0.0), 2),
            status=pod["status"],
            reason=reason,
            authorized_by=auth_username,
        )

    _append_session_log( #yea, when hacker clicks the emergency stop, we log that as well, with reason anol
        "emergency_stop",
        reason=reason,
        authorized_by=auth_username,
        speed=0,
    )


# this opens a seperate "dialogue box" to authorize the export asked, again i like keeping track of things ( although i need to come up with something which will send this data to a main guy)
# dialog-based auth keeps sensitive actions explicit without cluttering sidebar
# on approval we prep the file immediately and download it


def _open_export_auth_dialog():
    if hasattr(st, "dialog"): # this bit troubled me, i dint know streamlit 1.25 below dint support dialogs, basically it checks dialogue is allowed or not in the streamlit used
        @st.dialog("Export Authorization") #using decorator to create dialogue, its pretty neat, it keeps the code clean and focused
        def _dialog():
            with st.form("export_auth_form"):
                full_name = st.text_input("Name", key="export_name_input")
                username = st.text_input("Username", key="export_username_input")
                password = st.text_input("Password", type="password", key="export_password_input")
                submitted = st.form_submit_button("Authorize Export", use_container_width=True)

            if submitted:
                if not full_name.strip():
                    st.error("Name is required.")
                elif _credentials_valid(username, password): # checking validiity of credentials
                    st.session_state.export_approved = True
                    st.session_state.export_requester_name = full_name.strip()
                    st.session_state.export_requester_username = username.strip()
                    df_export = _build_export_dataframe() #getting that log data and preparing it in dataframe
                    csv = df_export.to_csv(index=False)
                    st.session_state.export_download_b64 = base64.b64encode(csv.encode("utf-8")).decode("utf-8")
                    st.session_state.export_download_name = (
                        f"avishkar_pods_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv" # lol this bit i did just so it looks like a real export file
                    )
                    st.session_state.sidebar_notice = "Export authorized. Download started."
                    _append_session_log("export_authorized", authorized_by=username.strip()) # yes logging is imp
                    st.rerun()
                else:
                    st.error("Invalid username or password.")

        _dialog()
    else:
        st.warning("Dialog not supported in this runtime.")


# similar to export auth, but now for emergency stop button, if clicked, to stop all pods, they need to give credentials and resason, 
def _open_emergency_stop_dialog():
    if hasattr(st, "dialog"):
        @st.dialog("Emergency Stop Authorization")
        def _dialog():
            with st.form("emergency_stop_auth_form"):
                username = st.text_input("Username", key="stop_username_input")
                password = st.text_input("Password", type="password", key="stop_password_input")
                reason = st.text_area("Reason for stopping", key="stop_reason_input", height=120)
                submitted = st.form_submit_button("Authorize Emergency Stop", use_container_width=True)

            if submitted:
                if not reason.strip():
                    st.error("Reason is required.")
                elif _credentials_valid(username, password):
                    _execute_emergency_stop(username.strip(), reason.strip())
                    st.session_state.sidebar_notice = "All pods halted."
                    st.rerun()
                else:
                    st.error("Invalid username or password.")

        _dialog()
    else:
        st.warning("Dialog not supported in this runtime.")


# this block is the actuall rendering of the login page, which one will se when they run the app, pretty basic
def render_login():
    st.markdown( # this bit is just the title and subtitle of the login page, nothing fancy, but i added some css classes to make it look better
        """
        <div class="auth-shell">
            <div class="auth-title">Secure Hyperloop Access</div>
            <div class="auth-subtitle">Authentication Required</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    left, center, right = st.columns([1.2, 1.1, 1.2]) # streamlit columns to center the login form, just for aesthetics, the actual form is in the center column

    with center: # when we say, with <something>, it means all the code inside this block will be rendered inside that "something", in this case, the center column
        with st.form("login_form", clear_on_submit=False):
            username = st.text_input("Username", key="login_username")
            password = st.text_input("Password", type="password", key="login_password")
            submitted = st.form_submit_button("LOGIN", key="login_submit", use_container_width=True)

        if submitted:
            uname = username.strip()
            user = USERS.get(uname)
            if user and password == user["password"]: # checking authentication
                st.session_state.authenticated = True
                st.session_state.username = uname
                st.session_state.role = user["role"]
                st.session_state.login_error = ""
                st.rerun()
            else:
                st.session_state.login_error = "Invalid username or password."

        if st.session_state.login_error:
            st.error(st.session_state.login_error)


def _resolve_openweather_key():
    try:
        secret_key = st.secrets.get("OPENWEATHER_API_KEY", "") # streamlit has this Peak "secrets" feature, where you can store sensitive data like API keys, passwords, etc,
        if secret_key:                                  # it is protected and not exposed in code ( i dont trust you )
            return str(secret_key).strip()
    except Exception:
        pass # cuz i couldnt figure out what to do when error comes

    return os.getenv("OPENWEATHER_API_KEY", "").strip() # if the secrets thing fails, we can fallback to environment variable, this is useful for local development, where we can set env vars without needing streamlit secrets (yea, thank you chatgpt)


# at starting of using api's i messed up real bad, and gpt helped me use open-metoe as backup
#i then had to understand how different api's have different formats, i realised we could change the format as well
# this bit converts into the format we need, yea i used chatgpt for this, but i tried my best in udnerstanding it 
def _to_openweather_shape_from_open_meteo(current):
    code = int(current.get("weather_code", 0))
    code_map = {
        0: ("Clear", "clear sky"),
        1: ("Clouds", "mainly clear"),
        2: ("Clouds", "partly cloudy"),
        3: ("Clouds", "overcast"),
        45: ("Mist", "fog"),
        48: ("Mist", "rime fog"),
        51: ("Drizzle", "light drizzle"),
        53: ("Drizzle", "moderate drizzle"),
        55: ("Drizzle", "dense drizzle"),
        61: ("Rain", "slight rain"),
        63: ("Rain", "moderate rain"),
        65: ("Rain", "heavy rain"),
        71: ("Snow", "light snow"),
        73: ("Snow", "moderate snow"),
        75: ("Snow", "heavy snow"),
        80: ("Rain", "rain showers"),
        81: ("Rain", "rain showers"),
        82: ("Rain", "violent rain showers"),
        95: ("Thunderstorm", "thunderstorm"),
        96: ("Thunderstorm", "thunderstorm with hail"),
        99: ("Thunderstorm", "severe thunderstorm with hail"),
    }
    main_condition, desc = code_map.get(code, ("Clouds", "mixed conditions"))

    # Open-Meteo wind_speed_10m is km/h; convert to m/s.
    wind_mps = float(current.get("wind_speed_10m", 0.0)) / 3.6

    return {
        "weather": [{"main": main_condition, "description": desc}],
        "main": {
            "temp": float(current.get("temperature_2m", 0.0)),
            "humidity": int(current.get("relative_humidity_2m", 0)),
        },
        "wind": {"speed": round(wind_mps, 2)},
    }

#this is the main function to get the weather data,
# i have used api's but for some reason they were slow and sometimes it dint work, so i put a backup api, and also chaching it to make it faster.,
def get_weather():
    current_time = datetime.now().timestamp() # gets current time in sec
    
    if st.session_state.weather_cache and (current_time - st.session_state.weather_time) < 600: # checks if we have cached it not older than 10 mins ( yes i feel smart doing this)
        return st.session_state.weather_cache
    
    try:
        api_key = _resolve_openweather_key() # gettting the api key from secrets or env variables
        if api_key:
            url = "https://api.openweathermap.org/data/2.5/weather"
            params = {
                'lat': 12.9915,  # iitm coordinates, can be changed to pod loaction later on
                'lon': 80.2337,
                'appid': api_key,
                'units': 'metric'
            }
            response = requests.get(url, params=params, timeout=6)
            if response.status_code == 200:
                data = response.json()
                st.session_state.weather_cache = data
                st.session_state.weather_time = current_time
                st.session_state.api_status = "Connected (OpenWeatherMap)"
                return data
    except Exception:
        pass

    # here is the backup plan, as discussed, i am using open-meteo, converting its format and then using it
    try:
        fallback_url = "https://api.open-meteo.com/v1/forecast"
        fallback_params = {
            "latitude": 12.9915,
            "longitude": 80.2337,
            "current": "temperature_2m,relative_humidity_2m,weather_code,wind_speed_10m",
        }
        fallback_response = requests.get(fallback_url, params=fallback_params, timeout=6)
        if fallback_response.status_code == 200:
            payload = fallback_response.json()
            current = payload.get("current", {})
            data = _to_openweather_shape_from_open_meteo(current) # reformatting to openweather format
            st.session_state.weather_cache = data
            st.session_state.weather_time = current_time
            st.session_state.api_status = "Connected (Open-Meteo fallback)"
            return data
    except Exception:
        pass

    st.session_state.api_status = "Disconnected"
    return None


# i thought of randomly displaying static facts, but then i saw the line "creative integration of api's" in the ps and then i was like sure why not

# but i practically found no api's which gives hyperloop related facts, so i just used wikipedia summarries

@st.cache_data(ttl=300) # caching the facts for every 5 mins
def get_live_fact(slot_id=0):
    topics = [ # peak gpt research to find relevant topics
        "Hyperloop",
        "Virgin_Hyperloop",
        "Transportation_technology",
        "Maglev",
        "Vacuum_train",
        "Linear_induction_motor",
        "TransPod",
        "Swissmetro",
    ]
    topic = topics[slot_id % len(topics)] # this bit makes the facts not completely random but, more of a rotation based ( u will understand the slot_id once u see it called)
    try:
        response = requests.get(
            f"https://en.wikipedia.org/api/rest_v1/page/summary/{topic}",
            timeout=5,
            headers={"User-Agent": "Avishkar-Hyperloop/1.0"},
        )
        response.raise_for_status() # more than 200 responses will raise an error which we catch and return none

        extract = response.json().get("extract", "").strip() # if there is nothing to show, we give empty string
        if not extract:
            return None
        sentence = extract.split(". ")[0].strip() # the UI i used has limited space, so i just show the first sentence of the summary extracted

        if sentence and not sentence.endswith("."): # grammar being grammar, ( i really dint know why i did this)
            sentence += "."
        return sentence if sentence else extract
    except Exception:
        return None

# later in the app, we will need fun facts, so to get that sorted, i used this function, 
# it basically gets 3 api backed facts
# i kept some fallback facts in case api fails ( god it does that often)

def get_fact_burst(fallback_facts):
    burst = []
    topic_slots = list(range(8)) # we have 8 topics in get_live_fact, this creates a list [0,..7], which we will use to get facts from different topics
    random.shuffle(topic_slots)
    for slot in topic_slots[:3]: # taking only 3
        live_fact = get_live_fact(slot)
        if live_fact and live_fact not in burst: # making sure it exists and is not duplicated
            burst.append(live_fact)

    if len(burst) < 3: # if we got less than 3, use the fallback ones
        remaining = [fact for fact in fallback_facts if fact not in burst]
        if remaining:
            burst.extend(random.sample(remaining, min(3 - len(burst), len(remaining)))) # how many we need to complete the 3 facts

    return burst[:3]

# this functions, givesspeed recommendation based on weather data we got before
def get_speed_recommendation(weather_data):
    if not weather_data:
        return 1200, "Weather data unavailable"
    
    try:
        condition = weather_data.get('weather', [{}])[0].get('main', 'Clear')
        
        speed_limits = { #random speed limits i assumed
            'Rain': 700,
            'Thunderstorm': 500,
            'Snow': 600,
            'Drizzle': 800,
            'Clear': 1200,
            'Clouds': 1000
        }
        
        speed = speed_limits.get(condition, 1000)

        # pretty self explanatory here
        if speed < 1000:
            return speed, f"WARNING: {condition} detected - Reduce to {speed} km/h"
        else:
            return speed, f"OK: {condition} conditions - Safe for operation"
    except:
        return 1200, "Using default speed limit"

# this is similar to the fun facts fetching but for energy optimization tips part

@st.cache_data(ttl=1800) # caching every 30 mins, 
def _fetch_energy_topic_summary(topic_slug):
    try:
        response = requests.get(
            f"https://en.wikipedia.org/api/rest_v1/page/summary/{topic_slug}", # again using the same wikipedia logic here
            timeout=6,
            headers={"User-Agent": "Avishkar-Hyperloop/1.0"},
        )
        response.raise_for_status()
        extract = response.json().get("extract", "").strip()
        if not extract:
            return None
        sentence = extract.split(". ")[0].strip()
        if sentence and not sentence.endswith("."):
            sentence += "."
        return sentence if sentence else None
    except Exception:
        return None


# this bit actually fetches the facts

@st.cache_data(ttl=900) # hourly refresh
def get_energy_tips():
    topic_catalog = [ # again, topics are a courtesy of gpt
        ("Regenerative braking", "Regenerative_brake"),
        ("Linear motor efficiency", "Linear_motor"),
        ("Aerodynamic drag", "Drag_(physics)"),
        ("Battery thermal control", "Battery_management_system"),
        ("Low-pressure tube benefits", "Vacuum_train"),
        ("Maglev energy profile", "Maglev"),
        ("Predictive maintenance", "Predictive_maintenance"),
        ("Route energy planning", "Eco-driving"),
    ]

    # Stable rotation (changes hourly) avoids noisy random shifts each rerun.
    hour_seed = datetime.now().strftime("%Y%m%d%H")
    rng = random.Random(hour_seed)
    selected = rng.sample(topic_catalog, 3)

    tips = []
    for label, slug in selected:
        summary = _fetch_energy_topic_summary(slug) # getting a simple summary
        if summary:
            tips.append(f"{label}: {summary}")

    fallback_tips = [ # backup tips incase api fails
        "Optimize acceleration ramps to reduce peak power draw and battery heating.",
        "Use regenerative braking windows during deceleration to recover traction energy.",
        "Maintain battery pack thermal balance to preserve efficiency and cycle life.",
    ]

    if len(tips) < 3: # same logic, if less than 3 from api get the rest from fallback
        remaining = [tip for tip in fallback_tips if tip not in tips]
        tips.extend(remaining[: 3 - len(tips)])

    return tips[:3]


# The actual Layout of the app starts from heree!

# loggin in the user
if not st.session_state.authenticated:
    render_login()
    st.stop()


# one simulation pass per rerun updates wear/battery and appends audit logs
# streamlit reruns often, so this acts like a lightweight heartbeat
_simulate_wear_and_update_pods()

# setting a title,
logo_html = "<div class='hero-logo-fallback'></div>"
try:
    with open("avilogo_background_removed.png", "rb") as logo_file: # yes this bit took a lot of help from chatgpt, but i hope u liked the position of the glowing logo, instead of a plain hyper "oo" p
        logo_b64 = base64.b64encode(logo_file.read()).decode("utf-8")
        logo_html = f"<img class='hero-logo' src='data:image/png;base64,{logo_b64}' alt='Avishkar logo'/>"
except Exception:
    pass

st.markdown( # some css for overall blending of the logo into the theme of the page
    f"""
    <div class="hero-header">
        <div class="hero-main">
            <div class="hero-kicker-line">
                <div class="hero-heading-text">AVISHKAR</div>
            </div>
            <div class="hero-loop-line">
                <div class="hero-heading-text">HYPERL</div>
                {logo_html}
                <div class="hero-heading-text">P</div>
            </div>
            <div class="hero-control-line">
                <div class="hero-heading-text">CONTROL CENTRE</div>
            </div>
        </div>
        <div class="hero-rail"></div>
        <div class="hero-subtitle">#LeapOnToTheLoop</div>
    </div>
    """,
    unsafe_allow_html=True,
)


st.write("") # these blocks are just to make sure the dashboard doesnt look suffocating 

#i could  use the divider element but it did not look nice here

# Preload weather once so sidebar API status reflects current connectivity.
_ = get_weather()

# SIDEBAR = it is a very important layout of the app

# as far as syntax goes, any element indented under "with st.sidebar" will be inside the sidebar

with st.sidebar:

    # SIDEBAR header rendering part
    st.markdown("""
        <div style="
            text-align:center;
            font-size:34px;
            font-weight:800;
            letter-spacing:3px;
            color:#00ff88;
            text-shadow:0 0 12px rgba(0,255,136,0.8);
            margin-bottom:20px;
        ">
            CONTROL PANEL
        </div>
    """, unsafe_allow_html=True) # pure css, i just want the app to look hyperloop worthy lol

    st.markdown('<hr class="section-divider">', unsafe_allow_html=True)


    # system stauts is just overall review of all pods, (it looked nice when i coined it, dont judge me on it)
    st.markdown("### SYSTEM STATUS")

    # getting data into variables for easy integration
    total = len(st.session_state.pods)
    operational = sum(p['status'] == "Operational" for p in st.session_state.pods)

    if operational == total:
        st.success("All Systems Operational")
    elif operational >= total // 2: # self explanatory
        st.warning("Partial System Degradation")
    else:
        st.error("Critical System State")

    st.markdown(f"""
        <div style="font-size:14px; line-height:1.8;">
        Power Usage: <b>{random.randint(70,95)}%</b><br>
        API Status: <b>{st.session_state.api_status}</b><br>
        Last Refresh: <b>{datetime.now().strftime('%H:%M:%S')}</b>
        </div>
    """, unsafe_allow_html=True) # added this cuz the side panel was looking bland, i wanted to fill it up with some relevant data like time, api connected status, random power usage

    st.markdown('<hr class="section-divider">', unsafe_allow_html=True) # again using css for visual aesthetics


    if st.button("EMERGENCY STOP ALL PODS", use_container_width=True): # the emergency stop button
        _open_emergency_stop_dialog()

    if st.session_state.sidebar_notice: # displayes a temporary sidebar message and kinda clears it on its own
        st.warning(st.session_state.sidebar_notice) # temp message include, export authorised, emergency stop auth, anol
        st.session_state.sidebar_notice = ""

    st.markdown('<hr class="section-divider">', unsafe_allow_html=True)


    # just random filler, to keep the side panel filled and occupied
    st.markdown("### LIVE FEED")

    events = [ # random static events, but they r still consistent with the pod data
        "Avishkar-2 reached 980 km/h",
        "Weather API updated",
        "Battery optimization triggered",
        "Maintenance scheduled for Avishkar-5"
    ]

    for event in random.sample(events, 3):
        st.caption(f"• {event}")

    st.markdown('<hr class="section-divider">', unsafe_allow_html=True)


    # this is the export button and its functionality, i kinda messed up the roles and heirarchy, but this will work proper for admin
    if check_access("Operator"):
        st.markdown("### 📥 EXPORT DATA") # it was looking better with emoji, dont think it was chatgpt'd lol

        # credentials are requested before export so file traces the hacker identity
        if st.button("⬇️ Download CSV", key="export_trigger_btn", use_container_width=True):
            _open_export_auth_dialog()

        # starts the browser download once the auth is valid and confirmed
        if st.session_state.export_download_b64 and st.session_state.export_download_name:
            st.components.v1.html(
                f"""
                <a id="auto-export-link"
                   href="data:text/csv;base64,{st.session_state.export_download_b64}"
                   download="{st.session_state.export_download_name}"></a>
                <script>
                  const link = document.getElementById("auto-export-link");
                  if (link) {{
                    link.click();
                  }}
                </script>
                """,
                height=0,
            )
            st.session_state.export_download_b64 = ""
            st.session_state.export_download_name = ""
        # yea took a while to understand how the export and download bits work but, i somewhat understood it
        st.markdown(
            f"<div class='role-badge'>Logged in as: {st.session_state.username}</div>",
            unsafe_allow_html=True,
        )
        if st.button("Logout", key="logout_btn", use_container_width=True):
            logout() # logout button ( somewhat of a filler?)

        st.markdown('<hr class="section-divider">', unsafe_allow_html=True)
# 
if check_access("Operator"):
    # overview is intentionally cheap: quick aggregates first, deep analysis later
    st.markdown(
        """
        <div class="section-module">
            <div class="section-module-dot"></div>
            <div class="section-module-title">OVERVIEW OF PODS</div> 
        </div>
        """,          


        unsafe_allow_html=True
    )
    st.divider() # aesthetic use of the streamlit's divider

    col1, col2, col3, col4 = st.columns(4)

    # bulk important data, just to give an overview in the beginning
    with col1:
        st.metric("TOTAL PODS", len(st.session_state.pods))

    with col2:
        operational = sum(1 for p in st.session_state.pods if p['status'] == 'Operational')
        st.metric("OPERATIONAL", operational)

    with col3:
        active_speeds = [p['speed'] for p in st.session_state.pods if p['speed'] > 0]
        avg_speed = sum(active_speeds) / len(active_speeds) if active_speeds else 0
        st.metric("AVG SPEED", f"{int(avg_speed)} km/h")

    with col4:
        avg_battery = sum(p['battery'] for p in st.session_state.pods) / len(st.session_state.pods)
        st.metric("AVG BATTERY", f"{int(avg_battery)}%")

    st.write("")


# POD TRACKER  part, we r gonna use the sample data we created earlied in session state as "pods"
st.markdown(
    """
    <div class="section-module">
        <div class="section-module-dot"></div>
        <div class="section-module-title">POD TRACKER</div> 
    </div>
    """,          


    unsafe_allow_html=True
)

#i tried st.divider() here it was spaced out too much vertically, so i tried adding a divider using css here, it somewhat looks better acc to me

st.markdown('<hr class="section-divider">', unsafe_allow_html=True)

filter_col1, filter_col2, filter_col3 = st.columns([3,2,2])

with filter_col1: # this part uses the multiselect element which helps in filtering out the status of the pods
    status_filter = st.multiselect(
        "Filter by Status:",
        ['Operational', 'Docked', 'Maintenance'],
        default=['Operational', 'Docked', 'Maintenance']
    )

with filter_col2: # filter for speed using the slide element in streamlit
    min_speed = st.slider(
        "Minimum Speed (km/h):",
        0, 1200, 0, 100
    )

with filter_col3: # same for battery
    min_battery = st.slider(
        "Minimum Battery (%):",
        0, 100, 0, 10
    )

# showing the filtered pods according to the filters
filtered_pods = [
    p for p in st.session_state.pods 
    if p['status'] in status_filter 
    and p['speed'] >= min_speed 
    and p['battery'] >= min_battery
]

# adding a Sort feature on speed and battery, using selectbox elemnt in streamlit
sort_option = st.selectbox(
    "Sort Pods By",
    [
        "None",
        "Speed (High → Low)",
        "Speed (Low → High)",
        "Battery (High → Low)",
        "Battery (Low → High)",
    ],
)

# keep sort post-filter so operators do not lose their current constraints
if sort_option == "Speed (High → Low)":
    filtered_pods = sorted(filtered_pods, key=lambda pod: pod["speed"], reverse=True)
elif sort_option == "Speed (Low → High)":
    filtered_pods = sorted(filtered_pods, key=lambda pod: pod["speed"])
elif sort_option == "Battery (High → Low)":
    filtered_pods = sorted(filtered_pods, key=lambda pod: pod["battery"], reverse=True)
elif sort_option == "Battery (Low → High)":
    filtered_pods = sorted(filtered_pods, key=lambda pod: pod["battery"])


# this code is to display the filtered pods
# i added this feature where the table the data is displayed in has some colour to it based on the data it holds
if filtered_pods:

    df = pd.DataFrame(filtered_pods)  #  uses filtered data

    df = df[['name', 'speed', 'battery', 'status']]
    df.columns = ['POD NAME', 'SPEED (km/h)', 'BATTERY (%)', 'STATUS']

    def highlight_status(val):
        if val == "Operational": # green for operational
            return "background-color: rgba(0,255,136,0.25); color: #00ff88; font-weight: 600;"
        elif val == "Docked": # yellow
            return "background-color: rgba(255,215,0,0.25); color: #ffd700; font-weight: 600;"
        elif val == "Maintenance": # red
            return "background-color: rgba(255,0,0,0.25); color: #ff4d4d; font-weight: 600;"
        return ""

    styled_df = (
        df.style.applymap(highlight_status, subset=["STATUS"])
        .format({"BATTERY (%)": "{:.1f}"})
    )

    st.markdown(
        f"<p style='color:#00ff88;'>Showing {len(filtered_pods)} of {len(st.session_state.pods)} pods</p>",
        unsafe_allow_html=True
    )

    st.dataframe(styled_df, use_container_width=True)

else:
    st.warning("No pods match the current filter criteria")
    st.write("")
st.divider()
st.write("")

# ROUTE MONITORING - Weather Section
# weather panel converts raw API output into actionable operating limits
st.markdown(
    """
    <div class="section-module">
        <div class="section-module-dot"></div>
        <div class="section-module-title">ROUTE MONITORING</div>
    </div>
    """,
    unsafe_allow_html=True
)
st.markdown('<hr class="section-divider">', unsafe_allow_html=True)

# the weather data displaying, along with the recommendation
weather = get_weather()
speed_limit, message = get_speed_recommendation(weather)

col1, col2 = st.columns([3, 2])

with col1:
    if weather:
        temp = weather.get('main', {}).get('temp', 'N/A')
        humidity = weather.get('main', {}).get('humidity', 'N/A')
        condition = weather.get('weather', [{}])[0].get('description', 'N/A')
        
        st.info(f"""
        **Current Conditions:**
        - Temperature: {temp}°C
        - Humidity: {humidity}%
        - Weather: {condition.title()}
        """)
    else:
        st.warning("Unable to fetch weather data") # basic error handling

with col2:
    if speed_limit < 1000:
        st.error(message)
    else:
        st.success(message)

st.divider()


# POD COMPARISON TOOL
# again the role and heirarchy bit is messed up, but it works for admin role
if check_access("Operator"):
    st.markdown(
        """
        <div class="section-module">
            <div class="section-module-dot"></div>
            <div class="section-module-title">POD COMPARISON</div>
        </div>
        """,
        unsafe_allow_html=True
    )
    st.markdown('<hr class="section-divider">', unsafe_allow_html=True)

    # Selectors
    # separate selectors let operators compare arbitrary pod pairs quickly
    select_col1, select_col2 = st.columns(2)

    with select_col1: # using selectbox to select
        pod1_name = st.selectbox(
            "Select First Pod:",
            [p['name'] for p in st.session_state.pods],
            key='pod1'
        )

    with select_col2: 
        pod2_name = st.selectbox(
            "Select Second Pod:",
            [p['name'] for p in st.session_state.pods],
            key='pod2'
        )

    # Get selected pods data
    pod1 = next(p for p in st.session_state.pods if p['name'] == pod1_name)
    pod2 = next(p for p in st.session_state.pods if p['name'] == pod2_name)

    st.markdown("<div style='height:20px;'></div>", unsafe_allow_html=True)

    def render_compact_card(label, value): # css styling block to help with presentation only, css is so painful, but helpful
        return f"""
        <div class="comparison-card">
            <div class="compact-label">{label}</div>
            <div class="compact-value">{value}</div>
        </div>
        """

    # the layout code for the 2 pods
    left, middle, right = st.columns([5, 1, 5])

    # LEFT POD
    with left:
        st.markdown(
            f"<div style='text-align:center; font-size:22px; font-weight:700; margin-bottom:20px;'>{pod1['name']}</div>",
            unsafe_allow_html=True
        )

        c1, c2, c3 = st.columns(3)

        with c1:
            st.markdown(render_compact_card("Speed", f"{pod1['speed']} km/h"), unsafe_allow_html=True) # rendering the data using the compact card
        with c2:
            st.markdown(render_compact_card("Battery", f"{pod1['battery']}%"), unsafe_allow_html=True)
        with c3:
            st.markdown(render_compact_card("Status", pod1['status']), unsafe_allow_html=True)

    # just a column containing VS, cuz it looks good
    with middle:
        st.markdown("""
            <div style="
                display:flex;
                justify-content:center;
                align-items:center;
                height:100%;
                font-size:42px;
                font-weight:800;
                color:#00ff88;
                text-shadow:0 0 10px rgba(0,255,136,0.4);
            ">
                VS
            </div>
        """, unsafe_allow_html=True)

    # RIGHT POD
    with right:
        st.markdown(
            f"<div style='text-align:center; font-size:22px; font-weight:700; margin-bottom:20px;'>{pod2['name']}</div>",
            unsafe_allow_html=True
        )

        c1, c2, c3 = st.columns(3)

        with c1:
            st.markdown(render_compact_card("Speed", f"{pod2['speed']} km/h"), unsafe_allow_html=True)
        with c2:
            st.markdown(render_compact_card("Battery", f"{pod2['battery']}%"), unsafe_allow_html=True)
        with c3:
            st.markdown(render_compact_card("Status", pod2['status']), unsafe_allow_html=True)

    st.markdown("<div style='height:40px;'></div>", unsafe_allow_html=True)
    # Clean spacing below
    st.markdown("<div style='height:30px;'></div>", unsafe_allow_html=True)
    st.divider()

    # Energy optimization section
    st.markdown(
        """
        <div class="section-module">
            <div class="section-module-dot"></div>
            <div class="section-module-title">ENERGY OPTIMIZATION</div>
        </div>
        """,
        unsafe_allow_html=True
    )
    st.markdown('<hr class="section-divider">', unsafe_allow_html=True)

    tips = get_energy_tips() # getting those tips

    col1, col2, col3 = st.columns(3)

    for col, tip in zip([col1, col2, col3], tips):
        with col:
            st.info(tip)

    st.divider()


# the extra features bit
def _render_maintenance_panel():
    low_battery = [pod for pod in st.session_state.pods if pod['battery'] < 50]
    maintenance_mode = [pod for pod in st.session_state.pods if pod['status'] == 'Maintenance']
    healthy = [
        pod for pod in st.session_state.pods # condn for healthy pods, dont judge my commenting i literally have 20 mins to submit
        if pod['battery'] > 90 and pod['status'] == 'Operational'
    ]
    predictive_alerts = []
    total_wear = 0.0

    for pod in st.session_state.pods:
        wear_pct = st.session_state.pod_wear.get(pod["name"], 0.0)
        health_score = max(0.0, 100.0 - wear_pct)
        total_wear += wear_pct
        # wear > 75 means asset is near end-of-comfort-zone. battery < 25 is operationally risky.
        if wear_pct > 75 or pod["battery"] < 25:
            predictive_alerts.append(
                {
                    "name": pod["name"],
                    "wear": wear_pct,
                    "health": health_score,
                    "battery": pod["battery"],
                }
            )
    # showing the data
    s1, s2, s3 = st.columns(3)
    with s1:
        st.metric("LOW BATTERY PODS", len(low_battery))
    with s2:
        st.metric("UNDER MAINTENANCE", len(maintenance_mode))
    with s3:
        st.metric("HEALTHY PODS", len(healthy))

    
    avg_wear = total_wear / len(st.session_state.pods) if st.session_state.pods else 0.0
    avg_health = max(0.0, 100.0 - avg_wear)
    w1, w2 = st.columns(2)
    with w1:
        st.metric("AVG WEAR (%)", f"{avg_wear:.1f}")
    with w2:
        st.metric("AVG HEALTH SCORE", f"{avg_health:.1f}")

    if low_battery:
        for pod in low_battery:
            st.markdown(
                f"<div class='feature-alert warn'>🪫 <b>{pod['name']}</b> battery at <b>{pod['battery']}%</b> - schedule service window.</div>",
                unsafe_allow_html=True,
            )

    if maintenance_mode:
        for pod in maintenance_mode:
            st.markdown(
                f"<div class='feature-alert bad'>🔧 <b>{pod['name']}</b> currently in maintenance state.</div>",
                unsafe_allow_html=True,
            )

    if healthy:
        for pod in healthy:
            st.markdown(
                f"<div class='feature-alert'>✅ <b>{pod['name']}</b> running in excellent condition.</div>",
                unsafe_allow_html=True,
            )

    if predictive_alerts:
        for alert in predictive_alerts:
            st.markdown(
                f"<div class='feature-alert bad'>⚠️ <b>{alert['name']}</b> predictive maintenance triggered "
                f"(wear: <b>{alert['wear']:.1f}%</b>, battery: <b>{alert['battery']:.1f}%</b>, "
                f"health score: <b>{alert['health']:.1f}</b>).</div>",
                unsafe_allow_html=True,
            )

    st.markdown('<div class="feature-title">POD WEAR TELEMETRY</div>', unsafe_allow_html=True)
    for pod in st.session_state.pods:
        wear_pct = st.session_state.pod_wear.get(pod["name"], 0.0)
        health_score = max(0.0, 100.0 - wear_pct)
        st.markdown(
            f"<div class='feature-alert'><b>{pod['name']}</b> • Wear: <b>{wear_pct:.1f}%</b> • "
            f"Health Score: <b>{health_score:.1f}</b></div>",
            unsafe_allow_html=True,
        )

# again please ignore the role heirrchy bit
if check_access("Controller"):
    st.markdown(
        """
        <div class="section-module">
            <div class="section-module-dot"></div>
            <div class="section-module-title">ADDITIONAL FEATURES</div>
        </div>
        """,
        unsafe_allow_html=True
    )
    st.markdown('<hr class="section-divider">', unsafe_allow_html=True)

    def _switch_feature_tab(target):
        # explicit rerun prevents "double-click to switch" behavior in streamlit tab-like UIs
        if st.session_state.feature_view != target:
            st.session_state.feature_view = target
            st.rerun()

    if check_access("Operator"):
        nav1, nav2, nav3 = st.columns(3)
        # creating seperate TABS to present data
        #just experimenting with different elements to keep the app looking more robust lol
        with nav1:
            if st.session_state.feature_view == "MAINTENANCE":
                st.markdown(
                    "<div class='feature-tab-active-wrap'><div class='feature-tab-active-text'>MAINTENANCE</div><div class='feature-tab-active-line'></div></div>",
                    unsafe_allow_html=True
                )
            else:
                if st.button("MAINTENANCE", key="feature_nav_maint", use_container_width=True):
                    _switch_feature_tab("MAINTENANCE")

        with nav2:
            if st.session_state.feature_view == "FUN FACTS":
                st.markdown(
                    "<div class='feature-tab-active-wrap'><div class='feature-tab-active-text'>FUN FACTS</div><div class='feature-tab-active-line'></div></div>",
                    unsafe_allow_html=True
                )
            else:
                if st.button("FUN FACTS", key="feature_nav_facts", use_container_width=True):
                    _switch_feature_tab("FUN FACTS")

        with nav3:
            if st.session_state.feature_view == "POD MAP":
                st.markdown(
                    "<div class='feature-tab-active-wrap'><div class='feature-tab-active-text'>POD MAP</div><div class='feature-tab-active-line'></div></div>",
                    unsafe_allow_html=True
                )
            else:
                if st.button("POD MAP", key="feature_nav_map", use_container_width=True):
                    _switch_feature_tab("POD MAP")
    else:
        st.session_state.feature_view = "MAINTENANCE"
        st.markdown(
            "<div class='feature-tab-active-wrap'><div class='feature-tab-active-text'>MAINTENANCE</div><div class='feature-tab-active-line'></div></div>",
            unsafe_allow_html=True
        )

    if st.session_state.feature_view == "MAINTENANCE":
        _render_maintenance_panel()

    elif check_access("Operator") and st.session_state.feature_view == "FUN FACTS":
        facts = [
            "Hyperloop pods can theoretically reach 1,200 km/h.",
            "Magnetic levitation eliminates friction for improved efficiency.",
            "Mumbai to Delhi could take under one hour in high-speed corridors.",
            "Hyperloop systems are designed for high energy efficiency and solar integration.",
            "Virgin Hyperloop completed its first passenger test in 2020.",
            "Real-time telemetry can predict maintenance issues before they cause downtime.",
        ]

        # Use live API source first and fall back to static list if unavailable.
        if not st.session_state.feature_facts:
            st.session_state.feature_facts = get_fact_burst(facts)

        if st.button("Refresh Fact Burst", key="refresh_fact_burst"):
            get_live_fact.clear()
            st.session_state.feature_facts = get_fact_burst(facts)

        st.caption("Live Fact API")

        for fact in st.session_state.feature_facts:
            st.markdown(
                f"<div class='feature-fact-alert'>💡 {fact}</div>",
                unsafe_allow_html=True
            )
    # okay this pod map bit is mostly chatgpt'd but i tried to understand the api,
    # i thought it would be nice to create a map, and show live locations with pod data visible


    # i took inspiration from the orientation meet, and put thaiyur campus coords, created a rought track and added some relevant features
    elif check_access("Operator") and st.session_state.feature_view == "POD MAP":
        st.markdown('<div class="feature-title">LIVE POD POSITION MONITOR</div>', unsafe_allow_html=True)
        st.caption("Reference layout: IITM Thaiyur campus corridor (approximate operational loop).")

        # Approximate loop around IITM Thaiyur campus corridor (lat/lon).
        thaiyur_track = [
            {"lat": 12.83190, "lon": 80.22990},
            {"lat": 12.83310, "lon": 80.23210},
            {"lat": 12.83270, "lon": 80.23480},
            {"lat": 12.83090, "lon": 80.23610},
            {"lat": 12.82920, "lon": 80.23540},
            {"lat": 12.82820, "lon": 80.23330},
            {"lat": 12.82840, "lon": 80.23070},
            {"lat": 12.82980, "lon": 80.22950},
        ]
        # yea, this bit took a while, but it computes a smooth interpolated position along the approx track using precentage of progress defined for the podd
        def interpolate_track_point(track, progress_pct):
            # interpolation keeps marker movement continuous without hard jumps between nodes
            clamped = max(0.0, min(100.0, float(progress_pct))) # progress between 0 and 100 precent

            closed = track + [track[0]] # makes track circular
            lengths = []
            total = 0.0

            for i in range(len(closed) - 1):
                a, b = closed[i], closed[i + 1]
                seg_len = ((b["lat"] - a["lat"]) ** 2 + (b["lon"] - a["lon"]) ** 2) ** 0.5 # computes the euclidean distance between nodes and stores each segment lenght
                lengths.append(seg_len)
                total += seg_len

            if total == 0:
                return track[0]["lat"], track[0]["lon"]

            target = (clamped / 100.0) * total
            walked = 0.0

            for i, seg_len in enumerate(lengths):
                if walked + seg_len >= target:
                    ratio = 0.0 if seg_len == 0 else (target - walked) / seg_len
                    a, b = closed[i], closed[i + 1]
                    lat = a["lat"] + ratio * (b["lat"] - a["lat"])
                    lon = a["lon"] + ratio * (b["lon"] - a["lon"])
                    return lat, lon
                walked += seg_len

            return track[-1]["lat"], track[-1]["lon"]

        # Dynamic track progress projection from speed/state.
        positions = {}
        for idx, pod in enumerate(st.session_state.pods):
            base = int(pod['speed'] / 12) if pod['speed'] > 0 else (10 + idx * 11)
            positions[pod['name']] = max(0, min(100, (base + random.randint(0, 8)) % 101))

        pod_rows = []
        for pod in st.session_state.pods:
            progress = positions[pod['name']]
            lat, lon = interpolate_track_point(thaiyur_track, progress)

            if pod['status'] == 'Operational':
                color = [0, 255, 136]
            elif pod['status'] == 'Docked':
                color = [55, 190, 255]
            else:
                color = [255, 120, 140]

            pod_rows.append({
                "pod_name": pod['name'],
                "status": pod['status'],
                "speed": pod['speed'],
                "battery": pod['battery'],
                "progress_pct": progress,
                "track_km": round(3.2 * (progress / 100.0), 2),
                "lat": lat,
                "lon": lon,
                "color": color,
            })

        map_df = pd.DataFrame(pod_rows)
        track_path = [[p["lon"], p["lat"]] for p in (thaiyur_track + [thaiyur_track[0]])]

        map_operational = int((map_df["status"] == "Operational").sum())
        map_docked = int((map_df["status"] == "Docked").sum())
        map_maint = int((map_df["status"] == "Maintenance").sum())

        st.markdown(
            f"""
            <div class="map-legend">
                <div class="map-legend-chip"><span class="map-legend-dot dot-operational"></span>Operational: <b>{map_operational}</b></div>
                <div class="map-legend-chip"><span class="map-legend-dot dot-docked"></span>Docked: <b>{map_docked}</b></div>
                <div class="map-legend-chip"><span class="map-legend-dot dot-maint"></span>Maintenance: <b>{map_maint}</b></div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        # yea, gpt suggested me with pydeck, it was fun to use and a lot more to explore
        if pdk is not None:
            # it gives layered control (path + pods + labels) in one coherent viewport
            track_layer = pdk.Layer(
                "PathLayer",
                data=[{"path": track_path}],
                get_path="path",
                get_color=[0, 255, 136],
                get_width=6,
                width_min_pixels=3,
                opacity=0.55,
            )

            pod_layer = pdk.Layer(
                "ScatterplotLayer",
                data=map_df,
                get_position='[lon, lat]',
                get_fill_color='color',
                get_line_color=[8, 22, 22],
                get_line_width=2,
                get_radius=28,
                radius_units="meters",
                pickable=True,
                auto_highlight=True,
            )

            label_layer = pdk.Layer(
                "TextLayer",
                data=map_df,
                get_position='[lon, lat]',
                get_text="pod_name",
                get_size=12,
                get_color=[220, 255, 242],
                get_alignment_baseline="'bottom'",
                get_pixel_offset=[0, -18],
            )

            center_lat = sum(p["lat"] for p in thaiyur_track) / len(thaiyur_track)
            center_lon = sum(p["lon"] for p in thaiyur_track) / len(thaiyur_track)

            deck = pdk.Deck(
                map_style="https://basemaps.cartocdn.com/gl/dark-matter-gl-style/style.json",
                initial_view_state=pdk.ViewState(
                    latitude=center_lat,
                    longitude=center_lon,
                    zoom=15.5,
                    pitch=42,
                ),
                layers=[track_layer, pod_layer, label_layer],
                tooltip={
                    "html": (
                        "<b>{pod_name}</b><br/>"
                        "Status: {status}<br/>"
                        "Speed: {speed} km/h<br/>"
                        "Battery: {battery}%<br/>"
                        "Track Progress: {progress_pct}%"
                    )
                },
            )

            st.pydeck_chart(deck, use_container_width=True)
        else:
            # fallback ensures map still renders in runtimes where pydeck is unavailable
            st.map(map_df[["lat", "lon"]], zoom=15)
            st.info("Detailed deck map unavailable in this runtime. Showing marker map fallback.")
        # extra features under the pod, to keep track of track progress and distance covered features
        st.dataframe(
            map_df[["pod_name", "status", "speed", "battery", "track_km", "progress_pct"]]
            .assign(battery=lambda frame: frame["battery"].round(1))
            .rename(
                columns={
                    "pod_name": "POD",
                    "status": "STATUS",
                    "speed": "SPEED (km/h)",
                    "battery": "BATTERY (%)",
                    "track_km": "TRACK KM",
                    "progress_pct": "PROGRESS (%)",
                }
            ),
            use_container_width=True,
            hide_index=True,
        )

st.write("")
st.write("")
st.divider()

# FOOTER, gpt suggested me this, it looked professional and cool so i put it
st.markdown("""
    <div style='text-align: center; padding: 30px;'>
        <p style='color: #00ff88; font-size: 1.1em; font-weight: 600;'>
            AVISHKAR HYPERLOOP CONTROL SYSTEM
        </p>
        <p style='color: #80ccaa; font-size: 0.9em;'>
            GUI Subsystem Application
        </p>
        <p style='color: #60aa8a; font-size: 0.85em; margin-top: 10px;'>
            Built by MS | #LeapOnToTheLoop 
        </p>
    </div>
""", unsafe_allow_html=True) # MS is for Mahith Sai me :)
    
# final thoughts and remarks

# yes i did an overboard on the app, but i enjoyed thinking imporvements, implementing them and failing them and reverting back to gpt, figuring out why it failed and understanding streamlit

# i could not spend time on the second question cuz i was stuckup on the line "quality over quantity"

# ik the app might look chatgpt'd, everything looks restructed to perfection, i assure you the base app i built was very different ( in structure of code alone)

# i made gpt to make the code look structed and professional

# i loved the experience overall

# i hope to get selected and learn more in my tenure :)