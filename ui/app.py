"""SmartEd Dashboard - Professional Website with Navbar

This is the main entry point for the Streamlit application.
Page modules are organized in ui/pages/ for better maintainability.
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import streamlit as st

from ui.styles import apply_styles
from ui.questions import get_default_answers
from ui._pages import (
    render_home_page,
    render_prediction_page,
    render_model_page,
    render_about_page,
)


def init_session_state():
    """Initialize all session state variables with defaults."""
    defaults = {
        'page': 'home',
        'student_name': '',
        'answers': get_default_answers(),
        'quiz_step': 0,
        'ai_suggestions': None,
        'predict_state': 'name',
    }
    for key, val in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = val


def main():
    """Main application entry point."""
    apply_styles()
    init_session_state()
    
    # Route to appropriate page
    page = st.session_state.page
    
    if page == 'home':
        render_home_page()
    elif page == 'predict':
        render_prediction_page()
    elif page == 'model':
        render_model_page()
    elif page == 'about':
        render_about_page()
    else:
        render_home_page()


if __name__ == "__main__":
    main()
else:
    main()
