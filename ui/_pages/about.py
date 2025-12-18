"""About page for SmartEd Dashboard."""

import streamlit as st
from ui.navbar import render_navbar
from ui.footer import render_footer
from ui.prediction import load_model


def render_about_page():
    """About Us Page - Classic Contrast."""
    render_navbar()
    
    # Load model bundle to get actual model names
    model_bundle = load_model()
    reg_name = model_bundle.get('regression_model_name', 'Random Forest') if model_bundle else 'Random Forest'
    ctx_name = model_bundle.get('context_model_name', 'Random Forest') if model_bundle else 'Random Forest'
    clf_name = model_bundle.get('classification_model_name', 'XGBoost') if model_bundle else 'XGBoost'
    blend = model_bundle.get('blend', {}) if model_bundle else {}
    grade_weight = blend.get('grade_weight', 0.7)
    context_weight = blend.get('context_weight', 0.3)
    
    st.markdown('<div style="max-width: 800px; margin: 0 auto; padding-top: 40px;"><div style="border-bottom: 4px solid #1C2833; margin-bottom: 40px; padding-bottom: 16px;"><h1 style="margin: 0; font-family: Inter, sans-serif; font-size: 42px; font-weight: 700;">About SmartEd</h1><p style="margin: 8px 0 0 0; color: #A3893D; font-weight: 700; text-transform: uppercase; letter-spacing: 0.1em;">Transparency & Methodology</p></div></div>', unsafe_allow_html=True)
    
    st.markdown("### Our Mission")
    st.write("SmartEd is dedicated to democratizing educational data science. We provide educators and administrators with authoritative tools to understand the factors influencing academic performance, enabling data-driven decisions.")
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("#### Data Source")
        st.write("**UCI Student Performance Data Set**")
        st.write("Secondary education data from two Portuguese schools. Attributes include student grades, demographic, social and school related features.")
        st.markdown("[View Documentation →](https://archive.ics.uci.edu/ml/datasets/Student+Performance)")
    
    with col2:
        st.markdown("#### Algorithm")
        st.write(f"**Blended Ensemble: {reg_name} + {ctx_name}**")
        st.write(f"We use a blended approach: Grade Model ({grade_weight:.0%}) for accuracy + Context Model ({context_weight:.0%}) for lifestyle factor influence. Classification uses {clf_name}.")
    
    render_footer()
