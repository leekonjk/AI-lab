"""Navigation bar component for SmartEd Dashboard."""

import streamlit as st
from ui.ai_suggestions import check_ollama_status


def render_navbar():
    """Modern SaaS-style navbar - clean horizontal layout like Stripe, Notion, Linear."""
    
    # Check Ollama status
    ollama_online, _ = check_ollama_status()
    status_class = "online" if ollama_online else "offline"
    status_text = "AI Online" if ollama_online else "AI Offline"
    
    current_page = st.session_state.get('page', 'home')
    
    # Sync radio state with page state (for button navigation)
    page_to_label = {'home': 'Home', 'predict': 'Predict', 'model': 'Model', 'about': 'About'}
    current_label = page_to_label.get(current_page, 'Home')
    
    # Force sync radio widget state with page state
    if 'navbar_radio' not in st.session_state:
        st.session_state.navbar_radio = current_label
    elif st.session_state.navbar_radio != current_label:
        st.session_state.navbar_radio = current_label
    
    # Navbar CSS
    st.markdown(f"""
        <style>
            /* ===== MODERN SAAS NAVBAR ===== */
            
            /* Radio group container - ensure items are right-aligned and don't wrap */
            div[data-testid="stHorizontalBlock"]:first-of-type [data-testid="stRadio"] > div {{
                flex-direction: row !important;
                gap: 12px !important;
                justify-content: flex-end !important;
                width: 100% !important;
                flex-wrap: nowrap !important;
            }}
            
            /* Navbar container */
            .navbar-container {{
                display: flex;
                align-items: center;
                justify-content: space-between;
                padding: 16px 0;
                border-bottom: 1px solid #E5E7EB;
                margin-bottom: 32px;
            }}
            
            /* Logo */
            .navbar-logo {{
                font-size: 20px;
                font-weight: 700;
                display: flex;
                align-items: center;
                gap: 8px;
            }}
            .navbar-logo-text {{
                background: linear-gradient(135deg, #A3893D, #C4A855);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
            }}
            
            /* Status badge */
            .navbar-badge {{
                display: inline-flex;
                align-items: center;
                gap: 8px;
                padding: 6px 14px;
                border-radius: 50px;
                font-size: 12px;
                font-weight: 600;
                white-space: nowrap;
            }}
            .navbar-badge.online {{ background: #ECFDF5; color: #10B981; }}
            .navbar-badge.offline {{ background: #FEF2F2; color: #EF4444; }}
            .navbar-badge-dot {{ width: 8px; height: 8px; border-radius: 50%; }}
            .navbar-badge-dot.online {{ background: #10B981; animation: badge-pulse 2s infinite; }}
            .navbar-badge-dot.offline {{ background: #EF4444; }}
            @keyframes badge-pulse {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.4; }} }}
        </style>
    """, unsafe_allow_html=True)
    
    # SaaS-style layout: Logo (left) | Spacer (flexible) | Nav (right-aligned) | Status (far right)
    col_logo, col_spacer, col_nav, col_status = st.columns([1.5, 6, 3, 1.5])
    
    with col_logo:
        st.markdown('<div class="navbar-logo">🎓 <span class="navbar-logo-text">SMARTED</span></div>', unsafe_allow_html=True)
    
    with col_nav:
        def on_nav_change():
            selected = st.session_state.navbar_radio
            st.session_state.page = selected.lower()
        
        selected = st.radio(
            "Navigation",
            options=["Home", "Predict", "Model", "About"],
            horizontal=True,
            label_visibility="collapsed",
            key="navbar_radio",
            on_change=on_nav_change
        )
    
    with col_status:
        st.markdown(f'''
            <div style="display: flex; justify-content: flex-end; align-items: center; height: 40px;">
                <div class="navbar-badge {status_class}">
                    <div class="navbar-badge-dot {status_class}"></div>
                    {status_text}
                </div>
            </div>
        ''', unsafe_allow_html=True)
    
    # Divider
    st.markdown('<hr style="margin: 0 0 24px 0; border: none; border-top: 1px solid #E5E7EB;">', unsafe_allow_html=True)
