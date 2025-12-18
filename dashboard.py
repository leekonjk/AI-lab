"""
SmartEd Dashboard - Main Entry Point
=====================================
AI-Powered Student Performance Predictor

This is the main entry point for the Streamlit dashboard.
All UI components are organized in the 'ui/' folder.

Project Structure:
├── dashboard.py          # This file (entry point)
├── ui/
│   ├── __init__.py      # Package exports
│   ├── styles.py        # CSS styles and animations
│   ├── questions.py     # Quiz questions data
│   ├── prediction.py    # ML model and prediction
│   ├── ai_suggestions.py # Ollama AI integration
│   ├── pdf_report.py    # PDF report generation
│   ├── components.py    # Reusable UI components
│   └── app.py           # Main application logic

Usage:
    streamlit run dashboard.py

Authors: COMSATS University AI Project Team
"""

import streamlit as st
import sys
import os

# Add project root to path for imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# ==============================================================================
# PAGE CONFIGURATION
# Must be called before any other Streamlit commands
# ==============================================================================
st.set_page_config(
    page_title="SmartEd - Student Performance Predictor",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ==============================================================================
# IMPORT AND RUN THE APPLICATION
# ==============================================================================
from ui.app import main

if __name__ == "__main__":
    main()
