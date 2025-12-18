"""
SmartEd UI Styles - Consistent Theme
=====================================
"""

import streamlit as st


def apply_styles():
    """Apply all CSS styles to the Streamlit app."""
    
    st.markdown("""
<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/css/bootstrap.min.css" rel="stylesheet">
<link href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.3/font/bootstrap-icons.css" rel="stylesheet">
<style>
    /* === CLASSIC CONTRAST THEME === */
    :root {
        /* Brand Colors */
        --primary: #1C2833; /* Deep Navy/Midnight Blue */
        --primary-dark: #17202A;
        --primary-light: #F4F6F6; /* Very Light Gray (High Contrast Backgrounds) */
        --secondary: #A3893D; /* Classic Ochre/Gold */
        
        /* Neutrals (High Contrast System) */
        --neutral-900: #000000; /* True Black */
        --neutral-800: #111111;
        --neutral-600: #333333; /* Dark Gray for optimal readability */
        --neutral-400: #555555;
        --neutral-300: #D0D0D0; /* Borders */
        --neutral-200: #E5E5E5; /* Light Borders */
        --neutral-100: #FAFAFA; /* Backgrounds */
        --white: #FFFFFF;
        
        /* Semantic (WCAG Compliant) */
        --success: #145A32; /* Deep Green */
        --warning: #A3893D; /* Ochre (aligned with secondary) */
        --danger: #922B21; /* Deep Red */
        
        /* Dimensions */
        --radius-sm: 2px;
        --radius-md: 4px;
        --radius-lg: 4px; /* Sharper corners for authority */
    }

    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
    
    /* Typography: Clean Sans-Serif for Professional Look */
    h1, h2, h3, h4, h5, h6 {
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif !important;
        color: var(--neutral-900);
        font-weight: 700;
        letter-spacing: -0.02em;
        line-height: 1.15;
    }
    
    body, p, li, span, div, button, input, label {
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif !important;
    }
    
    /* Force Light Mode Background */
    .stApp, [data-testid="stAppViewContainer"], .main {
        background-color: #FFFFFF !important;
        min-height: 100vh !important;
    }
    
    /* Ensure footer sticks to bottom */
    .main {
        display: flex !important;
        flex-direction: column !important;
    }
    
    .main > div:last-child {
        margin-top: auto !important;
    }
    
    /* Main Container Padding - Full width, no top gap, no bottom gap */
    .block-container {
        background-color: #FFFFFF !important;
        padding: 0 2rem 0 2rem !important;
        padding-top: 0 !important;
        padding-bottom: 0 !important;
        max-width: 100% !important;
        margin: 0 !important;
    }
    
    /* Remove ALL bottom gaps and margins */
    .stApp > div:last-child,
    [data-testid="stAppViewContainer"] > div:last-child,
    .main > div:last-child,
    [data-testid="stVerticalBlock"] > div:last-child {
        padding-bottom: 0 !important;
        margin-bottom: 0 !important;
    }
    
    /* Force footer to bottom edge */
    .stApp {
        margin-bottom: 0 !important;
        padding-bottom: 0 !important;
    }
    
    iframe[title="streamlit_app"] {
        margin-bottom: 0 !important;
    }
    
    /* Remove Streamlit default top padding */
    .stApp > header {
        display: none !important;
    }
    
    [data-testid="stHeader"] {
        display: none !important;
    }
    
    .main > div:first-child {
        padding-top: 0 !important;
    }
    
    /* Reduce spacing between sections */
    [data-testid="stVerticalBlock"] > div {
        margin-bottom: 0.5rem;
    }
    
    /* Column gaps - proper spacing */
    [data-testid="column"] {
        padding: 0 1rem !important;
    }
    
    /* Add gap between column items */
    [data-testid="column"] > div {
        margin-bottom: 1.5rem;
    }
    
    /* Remove default streamlit margins */
    .element-container {
        margin: 0 !important;
    }
    
    [data-testid="stSidebar"] {
        background-color: #F4F6F6 !important;
    }
    
    h1 { font-size: 2.75rem !important; }
    h2 { font-size: 2rem !important; }
    h3 { font-size: 1.375rem !important; }
    h4 { font-size: 1.125rem !important; }
    
    p, li, span, div {
        color: var(--neutral-600);
        line-height: 1.5;
    }
    
    .text-muted { color: var(--neutral-400) !important; }
    .text-primary { color: var(--primary) !important; }

    /* === COMPONENT: CARDS === */
    .card, .stCard {
        background: var(--white);
        border: 1px solid var(--neutral-200);
        border-radius: var(--radius-lg);
        box-shadow: none; /* Flat, clean look for authority */
        padding: 24px;
        transition: all 0.2s ease-in-out;
        height: 100%;
        display: flex;
        flex-direction: column;
    }
    
    .card:hover {
        border-color: var(--primary); /* Sharp focus state */
        transform: translateY(-1px);
        box-shadow: 0 4px 12px rgba(0,0,0,0.05);
    }

    /* === COMPONENT: BUTTONS === */
    /* EXCLUDE navbar buttons (in first horizontal block) from heavy styling */
    .stButton > button {
        border-radius: var(--radius-md) !important;
        font-weight: 700 !important;
        padding: 12px 20px !important;
        min-height: 48px !important;
        border: 1px solid transparent !important;
        transition: all 0.15s ease-in-out !important;
        font-size: 13px !important;
        letter-spacing: 0.05em !important;
        text-transform: uppercase !important;
        white-space: nowrap !important;
        display: flex !important;
        align-items: center !important;
        justify-content: center !important;
    }
    
    .stButton > button[kind="primary"] {
        background: var(--secondary) !important;
        color: var(--neutral-900) !important;
        border: 1px solid var(--neutral-900) !important;
    }
    
    .stButton > button[kind="secondary"] {
        background: var(--white) !important;
        color: var(--primary) !important;
        border: 2px solid var(--primary) !important;
    }

    .stButton > button:hover {
        transform: translateY(-1px);
        box-shadow: 0 4px 8px rgba(0,0,0,0.1) !important;
    }
    
    .stButton > button:active {
        transform: translateY(0);
    }
    
    /* ===== NAVBAR RADIO STYLING ===== */
    /* Style radio buttons in navbar as text links */
    [data-testid="stRadio"][aria-label="Navigation"] > div,
    div[data-testid="stHorizontalBlock"]:first-of-type [data-testid="stRadio"] > div {
        flex-direction: row !important;
        gap: 12px !important;
        background: transparent !important;
        justify-content: flex-end !important;
        width: 100% !important;
        flex-wrap: nowrap !important;
    }
    
    /* Hide the radio circles */
    [data-testid="stRadio"] label[data-baseweb="radio"] > div:first-child {
        display: none !important;
    }
    
    /* Style radio options as nav links */
    [data-testid="stRadio"] label[data-baseweb="radio"] {
        padding: 8px 16px !important;
        margin: 0 !important;
        font-size: 14px !important;
        font-weight: 500 !important;
        color: #6B7280 !important;
        cursor: pointer !important;
        border-radius: 6px !important;
        transition: all 0.15s ease !important;
        background: transparent !important;
    }
    
    [data-testid="stRadio"] label[data-baseweb="radio"]:hover {
        background: #F3F4F6 !important;
        color: #111827 !important;
    }
    
    /* Selected radio option */
    [data-testid="stRadio"] label[data-baseweb="radio"][aria-checked="true"] {
        color: #111827 !important;
        font-weight: 600 !important;
        background: transparent !important;
        border-bottom: 2px solid #A3893D !important;
        border-radius: 0 !important;
    }
    
    /* === COMPONENT: DOWNLOAD BUTTON === */
    .stDownloadButton > button {
        background: var(--secondary) !important; /* Ochre for Action */
        color: var(--neutral-900) !important; /* Black Text for Max Contrast */
        border: 1px solid var(--neutral-900) !important; /* Sharp Definition */
        border-radius: var(--radius-md) !important;
        font-weight: 700 !important;
        padding: 12px 20px !important;
        min-height: 48px !important;
        transition: all 0.15s ease-in-out !important;
        font-size: 13px !important;
        letter-spacing: 0.05em !important;
        text-transform: uppercase !important;
    }
    
    .stDownloadButton > button:hover {
        transform: translateY(-1px);
        box-shadow: 0 4px 8px rgba(0,0,0,0.1) !important;
    }

    /* === COMPONENT: INPUTS === */
    .stTextInput input, .stNumberInput input, .stSelectbox div[data-baseweb="select"] > div {
        border-radius: var(--radius-md) !important;
        border: 1px solid var(--neutral-400) !important; /* Darker border for contrast */
        padding: 10px 14px !important;
        color: var(--neutral-900) !important;
        background: var(--white) !important;
        font-size: 14px !important;
        transition: all 0.15s ease;
    }
    
    .stTextInput input:focus, .stNumberInput input:focus, .stSelectbox div[data-baseweb="select"] > div:focus-within {
        border-color: var(--secondary) !important; /* Ochre focus */
        box-shadow: 0 0 0 1px var(--secondary) !important;
        outline: none !important;
    }
    
    /* Labels */
    .stTextInput label, .stNumberInput label, .stSelectbox label {
        font-size: 14px !important;
        font-weight: 500 !important;
        color: var(--neutral-800) !important;
        margin-bottom: 6px !important;
    }

    /* === ANIMATIONS === */
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(5px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    @keyframes bounce {
        0%, 100% { transform: translateY(0); }
        50% { transform: translateY(-10px); }
    }
    
    @keyframes flipIn {
        from { transform: perspective(400px) rotateY(90deg); opacity: 0; }
        to { transform: perspective(400px) rotateY(0deg); opacity: 1; }
    }
    
    .animate-enter {
        animation: fadeIn 0.3s ease-out forwards;
    }
    
    .animate-flip {
        animation: flipIn 0.6s cubic-bezier(0.4, 0, 0.2, 1) forwards;
    }
    
    .mascot-bounce {
        animation: bounce 2s infinite ease-in-out;
    }
    
    /* ===== MODERN SAAS NAVBAR ===== */
    
    /* Navbar container - targets first horizontal block */
    [data-testid="stVerticalBlock"] > div:first-child > [data-testid="stHorizontalBlock"] {
        background: rgba(255, 255, 255, 0.98) !important;
        border-bottom: 1px solid #E5E7EB !important;
        padding: 12px 0 !important;
        margin: 0 -2rem 20px -2rem !important;
        padding-left: 2rem !important;
        padding-right: 2rem !important;
        position: sticky !important;
        top: 0 !important;
        z-index: 999 !important;
        backdrop-filter: blur(10px) !important;
    }
    
    /* Clean nav button styling - override default button styles for navbar */
    [data-testid="stVerticalBlock"] > div:first-child > [data-testid="stHorizontalBlock"] .stButton > button {
        background: transparent !important;
        border: none !important;
        box-shadow: none !important;
        color: #6B7280 !important;
        font-size: 14px !important;
        font-weight: 500 !important;
        padding: 8px 16px !important;
        min-height: 40px !important;
        text-transform: none !important;
        letter-spacing: 0 !important;
        border-radius: 6px !important;
        transition: all 0.15s ease !important;
    }
    
    [data-testid="stVerticalBlock"] > div:first-child > [data-testid="stHorizontalBlock"] .stButton > button:hover {
        background: #F3F4F6 !important;
        color: #111827 !important;
        transform: none !important;
        box-shadow: none !important;
    }
    
    /* Active nav button */
    [data-testid="stVerticalBlock"] > div:first-child > [data-testid="stHorizontalBlock"] .stButton > button[kind="primary"],
    [data-testid="stVerticalBlock"] > div:first-child > [data-testid="stHorizontalBlock"] [data-testid="baseButton-primary"] {
        background: transparent !important;
        color: #111827 !important;
        font-weight: 600 !important;
        border: none !important;
        border-bottom: 2px solid #A3893D !important;
        border-radius: 0 !important;
    }
    
    /* Logo in navbar - first column */
    [data-testid="stVerticalBlock"] > div:first-child > [data-testid="stHorizontalBlock"] > div:first-child {
        display: flex !important;
        align-items: center !important;
    }
    
    /* Status badge styling */
    .nav-status-badge {
        display: inline-flex;
        align-items: center;
        gap: 8px;
        padding: 6px 14px;
        border-radius: 50px;
        font-size: 12px;
        font-weight: 600;
        font-family: 'Inter', -apple-system, sans-serif;
    }
    
    .nav-status-badge.online {
        background: #ECFDF5;
        color: #10B981;
    }
    
    .nav-status-badge.offline {
        background: #FEF2F2;
        color: #EF4444;
    }
    
    .nav-status-dot {
        width: 8px;
        height: 8px;
        border-radius: 50%;
    }
    
    .nav-status-dot.online {
        background: #10B981;
        animation: nav-dot-pulse 2s infinite;
    }
    
    .nav-status-dot.offline {
        background: #EF4444;
    }
    
    @keyframes nav-dot-pulse {
        0%, 100% { opacity: 1; }
        50% { opacity: 0.4; }
    }
    
    /* Navbar logo styling */
    .nav-logo {
        font-size: 20px;
        font-weight: 700;
        color: #1C2833;
        display: flex;
        align-items: center;
        gap: 8px;
        height: 40px;
    }
    
    .nav-logo-text {
        background: linear-gradient(135deg, #A3893D 0%, #C4A855 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }
</style>
""", unsafe_allow_html=True)
