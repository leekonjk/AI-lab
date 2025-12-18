"""Prediction page for SmartEd Dashboard."""

import streamlit as st
from ui.navbar import render_navbar
from ui.footer import render_footer
from ui.questions import QUESTIONS, NUM_QUESTIONS, get_default_answers
from ui.prediction import load_model, predict_grade
from ui.ai_suggestions import check_ollama_status, get_ai_suggestions
from ui.pdf_report import generate_pdf_report
from ui.components import (
    render_result_card, render_progress_bar, render_question_card,
    render_ai_suggestions, render_tips, render_feature_importance
)


def render_prediction_page():
    """Prediction Tool Page (Form -> Result)."""
    
    if 'predict_state' not in st.session_state:
        st.session_state.predict_state = 'name'

    render_navbar()

    if st.session_state.predict_state == 'name':
        render_name_section()
    elif st.session_state.predict_state == 'quiz':
        render_quiz_section()
    elif st.session_state.predict_state == 'result':
        render_results_section()


def render_name_section():
    """Name input section."""
    col_left, col_right = st.columns([2, 1])
    
    with col_left:
        st.markdown("""
            <div style="padding: 20px 0;">
                <h2 style="font-size: 28px; font-weight: 700; margin-bottom: 8px;">Start Your Prediction</h2>
                <p style="color: #666; font-size: 16px; margin-bottom: 32px;">Enter your name to begin the assessment process.</p>
            </div>
        """, unsafe_allow_html=True)
        
        name = st.text_input("Full Name", value=st.session_state.student_name, placeholder="e.g. Alex Smith")
        if name != st.session_state.student_name:
            st.session_state.student_name = name
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        if st.button("PROCEED TO DATA ENTRY →", type="primary", use_container_width=True):
            if not name.strip():
                st.session_state.student_name = "Student"
            st.session_state.predict_state = 'quiz'
            st.session_state.quiz_step = 0
            st.rerun()
    
    with col_right:
        st.markdown("""
            <div style="background: #F4F6F6; padding: 24px; border-radius: 8px; margin-top: 20px;">
                <h4 style="font-size: 16px; font-weight: 600; margin-bottom: 16px;">📋 What to Expect</h4>
                <ul style="color: #555; font-size: 14px; line-height: 1.8; padding-left: 20px; margin: 0;">
                    <li>Answer questions about study habits</li>
                    <li>Provide demographic information</li>
                    <li>Get instant grade prediction</li>
                    <li>Receive AI-powered insights</li>
                </ul>
            </div>
        """, unsafe_allow_html=True)


def render_quiz_section():
    """Quiz questions section."""
    if st.session_state.predict_state != 'quiz':
        return
        
    q_step = st.session_state.quiz_step
    if q_step >= len(QUESTIONS):
        st.session_state.predict_state = 'result'
        st.rerun()
        return

    render_progress_bar(q_step, NUM_QUESTIONS)
    
    q = QUESTIONS[q_step]
    render_question_card(q)
    
    is_valid = False
    
    if q['type'] == 'number':
        current_val = st.session_state.answers.get(q['id'], q['default'])
        
        val = st.number_input(
            "Enter Value", 
            value=current_val,
            step=1,
            key=f"num_{q['id']}", 
            label_visibility="collapsed"
        )
        
        st.session_state.answers[q['id']] = val
        is_valid = True
            
    elif q['type'] == 'choice':
        cols = st.columns(len(q['opts']))
        for i, opt in enumerate(q['opts']):
            with cols[i]:
                selected = st.session_state.answers.get(q['id']) == opt['v']
                if st.button(f"{opt['e']} {opt['t']}", key=f"opt_{q['id']}_{i}",
                           use_container_width=True, type="primary" if selected else "secondary"):
                    st.session_state.answers[q['id']] = opt['v']
                    st.rerun()
        
        valid_values = [opt['v'] for opt in q['opts']]
        current_answer = st.session_state.answers.get(q['id'])
        if current_answer is not None and current_answer in valid_values:
            is_valid = True
        else:
            st.warning("⚠️ Please select an option to continue.")
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        if q_step > 0:
            if st.button("Previous", use_container_width=True):
                st.session_state.quiz_step -= 1
                st.rerun()
    
    with col2:
        if q_step < len(QUESTIONS) - 1:
            next_clicked = st.button("Next", use_container_width=True, type="primary", disabled=not is_valid)
            if next_clicked and is_valid:
                st.session_state.quiz_step += 1
                st.rerun()
        else:
            calc_clicked = st.button("Calculate Prediction", use_container_width=True, type="primary", disabled=not is_valid)
            if calc_clicked and is_valid:
                st.session_state.predict_state = 'result'
                st.rerun()


def render_results_section():
    """Results display section."""
    if st.session_state.predict_state != 'result':
        return
        
    model_bundle = load_model()
    st.markdown("<h2 style='font-family: Inter, sans-serif; border-bottom: 2px solid var(--neutral-200); padding-bottom: 10px; margin-bottom: 24px;'>Prediction Results</h2>", unsafe_allow_html=True)
    grade = predict_grade(model_bundle, st.session_state.answers)
    
    c1, c2 = st.columns([1, 3])
    with c1:
        render_result_card(grade)
        
        with st.expander("View Model Performance Data", expanded=True):
            st.image("visualizations/predictions_vs_actual_random_forest.png", use_container_width=True, caption="Predicted vs Actual Grades")
            st.markdown("<p style='font-size: 12px; color: var(--neutral-600);'>The scatter plot above demonstrates the model's accuracy on the test set. Points closer to the diagonal red line indicate higher accuracy.</p>", unsafe_allow_html=True)
        
        if st.button("Restart Assessment", use_container_width=True):
            st.session_state.predict_state = 'name'
            st.rerun()
            
    with c2:
        render_feature_importance(model_bundle)
        ollama_online, _ = check_ollama_status()
        if ollama_online:
             if not st.session_state.ai_suggestions:
                 with st.spinner("AI Tutor analyzing..."):
                    st.session_state.ai_suggestions = get_ai_suggestions(st.session_state.answers, grade)
             render_ai_suggestions(st.session_state.ai_suggestions)
             
             st.markdown("<br>", unsafe_allow_html=True)
             if st.session_state.ai_suggestions:
                 student_name_str = str(st.session_state.student_name) if st.session_state.student_name else 'student'
                 pdf_data = generate_pdf_report(st.session_state.answers, grade, student_name_str, st.session_state.ai_suggestions)
                 st.download_button(
                     label="📄 Download PDF Report",
                     data=pdf_data,
                     file_name=f"smarted_report_{student_name_str.replace(' ', '_')}.pdf",
                     mime="application/pdf",
                     type="primary",
                     use_container_width=True
                 )
        else:
             render_tips(st.session_state.answers, grade)
    
    render_footer()
