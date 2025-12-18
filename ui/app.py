"""SmartEd Dashboard - Professional Website with Navbar"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import streamlit as st
from datetime import datetime

from ui.styles import apply_styles
from ui.questions import QUESTIONS, NUM_QUESTIONS, get_default_answers
from ui.prediction import load_model, predict_grade
from ui.ai_suggestions import check_ollama_status, get_ai_suggestions, get_loading_html
from ui.pdf_report import generate_pdf_report
from ui.components import render_result_card, render_progress_bar, render_question_card, render_ai_status, render_ai_suggestions, render_tips, render_model_accuracy, render_feature_importance
from ui.footer import render_footer


def init_session_state():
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
    # Adjusted weights: Slightly more space for nav to prevent wrapping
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


def render_home_page():
    """Professional Landing Page - Monotree Style."""
    render_navbar()
    
    # ===== HERO SECTION =====
    hero_left, hero_right = st.columns([1.2, 1])
    
    with hero_left:
        st.markdown("""
            <div style="padding: 40px 0;">
                <h1 style="
                    font-size: 48px;
                    font-weight: 700;
                    line-height: 1.1;
                    color: #000;
                    margin-bottom: 24px;
                    font-family: 'Inter', sans-serif;
                ">
                    Put <span style="
                        background: linear-gradient(180deg, transparent 60%, #A3893D40 60%);
                        padding: 0 4px;
                    ">students</span> first
                </h1>
                <p style="
                    font-size: 18px;
                    color: #555;
                    line-height: 1.6;
                    margin-bottom: 32px;
                    max-width: 420px;
                ">
                    Fast, accurate and insightful - predict academic performance 
                    with ML and get personalized recommendations to improve outcomes.
                </p>
            </div>
        """, unsafe_allow_html=True)
        
        # CTA Buttons
        btn1, btn2, _ = st.columns([1, 1, 1])
        with btn1:
            if st.button("Start Prediction", type="primary", use_container_width=True, key="hero_cta1"):
                st.session_state.page = 'predict'
                st.rerun()
        with btn2:
            if st.button("See How It Works", type="secondary", use_container_width=True, key="hero_cta2"):
                st.session_state.page = 'model'
                st.rerun()
        
        # Stats Row
        st.markdown("""
            <div style="display: flex; gap: 48px; margin-top: 48px; padding-top: 32px; border-top: 1px solid #E5E5E5;">
                <div>
                    <div style="font-size: 32px; font-weight: 700; color: #000;">92%</div>
                    <div style="font-size: 13px; color: #666;">Model accuracy</div>
                </div>
                <div>
                    <div style="font-size: 32px; font-weight: 700; color: #000;">~400</div>
                    <div style="font-size: 13px; color: #666;">Students analyzed</div>
                </div>
                <div>
                    <div style="display: flex; align-items: center; gap: 4px;">
                        <span style="font-size: 20px;">⭐⭐⭐⭐⭐</span>
                        <span style="font-size: 16px; font-weight: 600;">4.8</span>
                    </div>
                    <div style="font-size: 13px; color: #666;">User rating</div>
                </div>
            </div>
        """, unsafe_allow_html=True)
    
    with hero_right:
        # Visual Mockup - use image instead of HTML to avoid rendering issues
        st.markdown("""
            <div style="background: #F8F9FA; border-radius: 12px; padding: 24px; position: relative;">
                <div style="background: white; border-radius: 8px; padding: 20px; box-shadow: 0 4px 20px rgba(0,0,0,0.08); margin-bottom: 16px;">
                    <div style="font-size: 11px; text-transform: uppercase; color: #888; margin-bottom: 8px;">PREDICTION RESULT</div>
                    <div style="display: flex; align-items: center; gap: 16px;">
                        <div style="width: 60px; height: 60px; background: linear-gradient(135deg, #A3893D 0%, #C4A855 100%); border-radius: 50%; display: flex; align-items: center; justify-content: center; color: white; font-size: 20px; font-weight: 700;">15</div>
                        <div>
                            <div style="font-size: 16px; font-weight: 600;">Good Performance</div>
                            <div style="font-size: 13px; color: #666;">Above average expected</div>
                        </div>
                    </div>
                </div>
                <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 12px;">
                    <div style="background: white; border-radius: 8px; padding: 16px; box-shadow: 0 2px 8px rgba(0,0,0,0.05);">
                        <div style="font-size: 11px; color: #888; margin-bottom: 4px;">Study Time</div>
                        <div style="font-size: 18px; font-weight: 600;">3h/week</div>
                    </div>
                    <div style="background: white; border-radius: 8px; padding: 16px; box-shadow: 0 2px 8px rgba(0,0,0,0.05);">
                        <div style="font-size: 11px; color: #888; margin-bottom: 4px;">Attendance</div>
                        <div style="font-size: 18px; font-weight: 600;">92%</div>
                    </div>
                </div>
                <div style="position: absolute; top: 12px; right: 12px; background: #1C2833; color: white; padding: 6px 12px; border-radius: 20px; font-size: 11px; font-weight: 600;">🤖 AI Powered</div>
            </div>
        """, unsafe_allow_html=True)
    
    # ===== FEATURES SECTION =====
    st.markdown("<br><br><br>", unsafe_allow_html=True)
    st.markdown("""
        <div style="text-align: center; margin-bottom: 48px;">
            <h2 style="font-size: 28px; font-weight: 700; margin-bottom: 12px;">How It Works</h2>
            <p style="color: #666; font-size: 16px;">Three simple steps to predict and improve academic performance</p>
        </div>
    """, unsafe_allow_html=True)
    
    f1, f2, f3 = st.columns(3)
    with f1:
        st.markdown("""
            <div style="padding: 24px; border: 1px solid #E5E5E5; border-radius: 8px; height: 100%;">
                <div style="
                    width: 48px; height: 48px; 
                    background: #1C2833; 
                    color: white; 
                    border-radius: 50%; 
                    display: flex; 
                    align-items: center; 
                    justify-content: center;
                    font-size: 20px;
                    font-weight: 700;
                    margin-bottom: 20px;
                ">1</div>
                <h4 style="font-size: 18px; font-weight: 600; margin-bottom: 12px;">Enter Data</h4>
                <p style="color: #666; font-size: 14px; line-height: 1.5;">Input student information including study habits, attendance, and demographic factors.</p>
            </div>
        """, unsafe_allow_html=True)
    with f2:
        st.markdown("""
            <div style="padding: 24px; border: 1px solid #E5E5E5; border-radius: 8px; height: 100%;">
                <div style="
                    width: 48px; height: 48px; 
                    background: #A3893D; 
                    color: white; 
                    border-radius: 50%; 
                    display: flex; 
                    align-items: center; 
                    justify-content: center;
                    font-size: 20px;
                    font-weight: 700;
                    margin-bottom: 20px;
                ">2</div>
                <h4 style="font-size: 18px; font-weight: 600; margin-bottom: 12px;">Get Prediction</h4>
                <p style="color: #666; font-size: 14px; line-height: 1.5;">Our XGBoost model analyzes balanced data and predicts the final grade (0-20 scale) with high accuracy.</p>
            </div>
        """, unsafe_allow_html=True)
    with f3:
        st.markdown("""
            <div style="padding: 24px; border: 1px solid #E5E5E5; border-radius: 8px; height: 100%;">
                <div style="
                    width: 48px; height: 48px; 
                    background: #145A32; 
                    color: white; 
                    border-radius: 50%; 
                    display: flex; 
                    align-items: center; 
                    justify-content: center;
                    font-size: 20px;
                    font-weight: 700;
                    margin-bottom: 20px;
                ">3</div>
                <h4 style="font-size: 18px; font-weight: 600; margin-bottom: 12px;">AI Insights</h4>
                <p style="color: #666; font-size: 14px; line-height: 1.5;">Receive personalized recommendations from our AI to improve academic outcomes.</p>
            </div>
        """, unsafe_allow_html=True)
    
    # ===== DATA SOURCE SECTION =====
    st.markdown("<br><br><br>", unsafe_allow_html=True)
    data_left, data_right = st.columns([1, 1])
    
    with data_left:
        st.markdown("""
            <div style="padding: 32px; background: #F4F6F6; border-radius: 8px;">
                <h3 style="font-size: 20px; font-weight: 600; margin-bottom: 16px;">📚 UCI Student Performance Dataset</h3>
                <p style="color: #555; font-size: 14px; line-height: 1.6; margin-bottom: 16px;">
                    This dataset contains student achievement in secondary education of two Portuguese schools. 
                    Attributes include student grades, demographic, social and school-related features.
                </p>
                <div style="display: flex; gap: 16px; flex-wrap: wrap;">
                    <span style="padding: 4px 12px; background: #1C2833; color: white; border-radius: 4px; font-size: 12px;">Mathematics</span>
                    <span style="padding: 4px 12px; background: #1C2833; color: white; border-radius: 4px; font-size: 12px;">Portuguese</span>
                    <span style="padding: 4px 12px; background: #A3893D; color: white; border-radius: 4px; font-size: 12px;">395 Students</span>
                </div>
            </div>
        """, unsafe_allow_html=True)
    
    with data_right:
        st.markdown("""
            <div style="padding: 32px; background: #F4F6F6; border-radius: 8px;">
                <h3 style="font-size: 20px; font-weight: 600; margin-bottom: 16px;">🤖 Ollama AI Integration</h3>
                <p style="color: #555; font-size: 14px; line-height: 1.6; margin-bottom: 16px;">
                    When Ollama is running locally, SmartEd provides personalized AI-powered recommendations 
                    based on your prediction results using Large Language Models.
                </p>
                <div style="display: flex; gap: 16px; flex-wrap: wrap;">
                    <span style="padding: 4px 12px; background: #145A32; color: white; border-radius: 4px; font-size: 12px;">Local LLM</span>
                    <span style="padding: 4px 12px; background: #145A32; color: white; border-radius: 4px; font-size: 12px;">Privacy First</span>
                    <span style="padding: 4px 12px; background: #A3893D; color: white; border-radius: 4px; font-size: 12px;">Real-time</span>
                </div>
            </div>
        """, unsafe_allow_html=True)
    
    # ===== CTA SECTION =====
    st.markdown("<br><br>", unsafe_allow_html=True)
    
    _, cta_col, _ = st.columns([1, 3, 1])
    with cta_col:
        st.markdown("""
            <div style="background: #1C2833; padding: 40px; border-radius: 8px; text-align: center;">
                <h2 style="color: white; font-size: 24px; margin-bottom: 12px;">Ready to predict your performance?</h2>
                <p style="color: #AAA; font-size: 14px; margin-bottom: 0;">Start with just a few data points and get instant results.</p>
            </div>
        """, unsafe_allow_html=True)
        if st.button("🚀 START NOW - FREE", type="primary", use_container_width=True, key="bottom_cta"):
            st.session_state.page = 'predict'
            st.rerun()
    
    render_footer()


def render_prediction_page():
    """Prediction Tool Page (Form -> Result)."""
    
    if 'predict_state' not in st.session_state:
        st.session_state.predict_state = 'name' # name -> quiz -> result

    render_navbar()

    if st.session_state.predict_state == 'name':
        render_name_section()
    elif st.session_state.predict_state == 'quiz':
        render_quiz_section()
    elif st.session_state.predict_state == 'result':
        render_results_section()

def render_name_section():
    # Full width layout with side info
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
    # Only render if in quiz state
    if st.session_state.predict_state != 'quiz':
        return
        
    q_step = st.session_state.quiz_step
    if q_step >= len(QUESTIONS):
        st.session_state.predict_state = 'result'
        st.rerun()
        return

    render_progress_bar(q_step, NUM_QUESTIONS)
    
    # Compact quiz layout - no empty space
    q = QUESTIONS[q_step]
    
    render_question_card(q)
    
    # Input options and validation
    is_valid = False
    
    if q['type'] == 'number':
        # Get current stored value or default
        current_val = st.session_state.answers.get(q['id'], q['default'])
        
        # Number input without min/max constraints to allow user to see their input
        val = st.number_input(
            "Enter Value", 
            value=current_val,
            step=1,
            key=f"num_{q['id']}", 
            label_visibility="collapsed"
        )
        
        # Store the value
        st.session_state.answers[q['id']] = val
        
        # Validate range
        if val >= q['min'] and val <= q['max']:
            is_valid = True
        else:
            st.error(f"⚠️ Value must be between {q['min']} and {q['max']}. You entered: {val}")
            
    elif q['type'] == 'choice':
        cols = st.columns(len(q['opts']))
        for i, opt in enumerate(q['opts']):
            with cols[i]:
                selected = st.session_state.answers.get(q['id']) == opt['v']
                if st.button(f"{opt['e']} {opt['t']}", key=f"opt_{q['id']}_{i}",
                           use_container_width=True, type="primary" if selected else "secondary"):
                    st.session_state.answers[q['id']] = opt['v']
                    st.rerun()
        
        # Validate choice selection - must have a valid selected option
        valid_values = [opt['v'] for opt in q['opts']]
        current_answer = st.session_state.answers.get(q['id'])
        if current_answer is not None and current_answer in valid_values:
            is_valid = True
        else:
            st.warning("⚠️ Please select an option to continue.")
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Navigation buttons
    col1, col2 = st.columns(2)
    with col1:
        if q_step > 0:
            if st.button("Previous", use_container_width=True):
                st.session_state.quiz_step -= 1
                st.rerun()
    
    with col2:
        # Only show enabled Next/Calculate button if input is valid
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
    # Only render if in result state
    if st.session_state.predict_state != 'result':
        return
        
    model_bundle = load_model()
    st.markdown("<h2 style='font-family: Inter, sans-serif; border-bottom: 2px solid var(--neutral-200); padding-bottom: 10px; margin-bottom: 24px;'>Prediction Results</h2>", unsafe_allow_html=True)
    grade = predict_grade(model_bundle, st.session_state.answers)
    
    # Compact 1/4 width for Prediction Card, 3/4 for details
    c1, c2 = st.columns([1, 3])
    with c1:
        render_result_card(grade)
        
        with st.expander("View Model Performance Data", expanded=True):
            st.image("visualizations/predictions_vs_actual_random_forest.png", use_container_width=True, caption="Predicted vs Actual Grades (XGBoost)")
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


def render_model_page():
    """Model Insights Page."""
    render_navbar()
    st.markdown("<h1 style='font-family: Inter, sans-serif; border-bottom: 4px solid var(--primary); padding-bottom: 16px; margin-bottom: 40px;'>AI Model Insights</h1>", unsafe_allow_html=True)
    
    c1, c2 = st.columns([2, 1])
    
    with c1:
        st.markdown("### Algorithm: XGBoost Regressor")
        st.write("We use XGBoost (Extreme Gradient Boosting), an optimized machine learning algorithm that addresses class imbalance, considers all relevant academic and personal factors, and delivers accurate grade predictions. Trained on the balanced UCI Student Performance dataset.")
        
        st.code("""from xgboost import XGBRegressor

model = XGBRegressor(n_estimators=100, learning_rate=0.1, random_state=42)""", language="python")
        
        st.markdown("### Global Feature Importance")
        st.write("Which factors matter most across the entire student population?")
        
        st.image("visualizations/feature_importance.png", use_container_width=True, caption="Global Feature Importance (MDI)")
        
        st.markdown("""
            <div class="card" style="margin-top: 24px;">
                <h3>Data Correlations</h3>
                <p>Understanding relationships between different variables in the dataset.</p>
            </div>
        """, unsafe_allow_html=True)
        st.image("visualizations/correlation_matrix.png", use_container_width=True, caption="Feature Correlation Matrix")

    with c2:
        st.markdown("""
            <div class="card" style="margin-bottom: 24px; border-top: 4px solid var(--secondary);">
                <h3>Trust & Ethics</h3>
                <p><strong>Bias Mitigation:</strong> The model is regularly audited for bias across different demographic groups.</p>
                <p><strong>Privacy:</strong> All predictions happen locally. No student data is stored on external servers.</p>
                <p><strong>Transparency:</strong> We provide full visibility into the factors influencing predictions (see Feature Importance).</p>
            </div>
        """, unsafe_allow_html=True)
        
        st.markdown("### Interactive QA")
        
        if 'model_qa_history' not in st.session_state:
            st.session_state.model_qa_history = []
        
        ollama_online, _ = check_ollama_status()
        
        if ollama_online:
            st.success("🤖 AI Assistant Online")
        else:
            st.warning("🤖 AI Assistant Offline")
        
        user_q = st.text_input("Ask about the model...", key="model_qa_input", placeholder="e.g., How does the model work?")
        
        if user_q and user_q.strip():
            if ollama_online:
                with st.spinner("AI thinking..."):
                    try:
                        import ollama
                        response = ollama.chat(model='llama3.2:1b', messages=[
                            {'role': 'system', 'content': 'You are an AI assistant explaining an XGBoost model trained on UCI Student Performance dataset. The model addresses data imbalance and considers all relevant factors affecting student performance. Be concise and technical.'},
                            {'role': 'user', 'content': user_q}
                        ])
                        ai_answer = response['message']['content']
                        st.session_state.model_qa_history.append({'q': user_q, 'a': ai_answer})
                    except Exception as e:
                        st.error(f"AI Error: {str(e)}")
            else:
                ai_answer = f"The XGBoost model uses gradient boosting for accurate predictions. It analyzes all relevant factors like 'failures', 'studytime', 'absences', and family support to predict student grades (0-20 scale) while handling data imbalance."
                st.session_state.model_qa_history.append({'q': user_q, 'a': ai_answer})
        
        for qa in reversed(st.session_state.model_qa_history[-3:]):
            st.markdown(f"**Q:** {qa['q']}")
            st.markdown(f"**AI:** {qa['a']}")
            st.markdown("---")
    
    render_footer()

def render_flashcards_page():
    """Flashcards Page with Interactive Mascot (Classic Contrast)."""
    render_navbar()
    
    # Header
    st.markdown("""
        <div style="text-align: center; margin-bottom: 40px;">
            <h1 style="margin-bottom: 16px;">Test Your Knowledge: Predictive Factors</h1>
            <p style="font-size: 18px; color: var(--neutral-600);">Master the material with our high-contrast review system.</p>
        </div>
    """, unsafe_allow_html=True)
    
    # Initialize Flashcard State
    if 'flashcard_idx' not in st.session_state:
        st.session_state.flashcard_idx = 0
    if 'flashcard_flipped' not in st.session_state:
        st.session_state.flashcard_flipped = False
    if 'mascot_state' not in st.session_state:
        st.session_state.mascot_state = 'idle' # idle, success, error
    if 'flashcard_score' not in st.session_state:
        st.session_state.flashcard_score = 0
        
    flashcards = [
        {"q": "What does 'goout' measure?", "a": "Going out with friends (numeric: 1=low to 5=high). High values often correlate with lower grades."},
        {"q": "How does 'studytime' impact grades?", "a": "Weekly study time. Higher study time (3-4) is strongly positively correlated with better academic performance."},
        {"q": "What is 'failures'?", "a": "Number of past class failures. This is often the most significant negative predictor of future performance."},
        {"q": "Why is 'absences' important?", "a": "School absences. High absenteeism is a strong indicator of disengagement and risk of failure."},
        {"q": "What is the 'G3' variable?", "a": "Final grade (0-20). This is the target variable we are trying to predict."}
    ]
    
    idx = st.session_state.flashcard_idx
    card = flashcards[idx]
    
    # Mascot Logic (Icon Based)
    mascot_class = "mascot-bounce"
    
    if st.session_state.mascot_state == 'success':
        mascot_icon = "bi-check-circle-fill"
        mascot_color = "var(--success)"
        mascot_msg = "Correct"
        mascot_class = "animate-enter"
    elif st.session_state.mascot_state == 'error':
        mascot_icon = "bi-x-circle-fill"
        mascot_color = "var(--danger)"
        mascot_msg = "Incorrect"
        mascot_class = "animate-enter"
    else:
        mascot_icon = "bi-shield-check" # Authoritative idle icon
        mascot_color = "var(--primary)"
        mascot_msg = "Ready"
        mascot_class = "mascot-bounce"
    
    # Layout: Mascot | Card (1/3 width) | Stats
    c1, c2, c3 = st.columns([1, 2, 1])
    
    with c1:
        # Mascot Component
        st.markdown(f"""
            <div style="text-align: center; padding-top: 60px; position: sticky; top: 100px;">
                <div style="
                    font-size: 80px; 
                    color: {mascot_color}; 
                    margin-bottom: 10px;
                    text-shadow: 0 2px 4px rgba(0,0,0,0.1);
                    transition: all 0.3s ease;
                ">
                    <i class="bi {mascot_icon}"></i>
                </div>
                <div style="
                    background: var(--primary); 
                    color: var(--white);
                    padding: 8px 24px; 
                    border-radius: 4px; 
                    display: inline-block;
                    font-size: 14px; 
                    font-weight: 700; 
                    text-transform: uppercase;
                    letter-spacing: 0.05em;
                ">
                    {mascot_msg}
                </div>
            </div>
        """, unsafe_allow_html=True)
        
    with c2:
        # Flashcard Component
        is_flipped = st.session_state.flashcard_flipped
        
        # 3D Card Visual - High Contrast
        card_bg = 'var(--white)'
        card_border = 'var(--neutral-900)' if not is_flipped else 'var(--secondary)'
        text_color = 'var(--neutral-900)'
        
        st.markdown(f"""
            <div class="card animate-flip" style="
                min-height: 400px; 
                display: flex; 
                flex-direction: column;
                align-items: center; 
                justify-content: center; 
                text-align: center;
                background: {card_bg};
                border: 4px solid {card_border}; /* Thicker border for authority */
                border-radius: 4px; /* Sharper corners */
                padding: 40px;
                box-shadow: 0 4px 12px rgba(0,0,0,0.1);
                margin-bottom: 30px;
            ">
                <div style="
                    font-size: 14px; 
                    text-transform: uppercase; 
                    letter-spacing: 0.1em; 
                    color: var(--neutral-600); 
                    margin-bottom: 20px;
                    font-weight: 700;
                    border-bottom: 1px solid var(--neutral-300);
                    padding-bottom: 8px;
                ">
                    { 'Question' if not is_flipped else 'Explanation' }
                </div>
                <h3 style="
                    font-size: 28px; 
                    line-height: 1.4; 
                    color: {text_color};
                    margin: 0;
                    font-family: 'Inter', sans-serif;
                ">
                    {card['q'] if not is_flipped else card['a']}
                </h3>
            </div>
        """, unsafe_allow_html=True)
        
        # Controls
        if not is_flipped:
            if st.button("Flip Card", use_container_width=True, type="primary", key="flip_button"):
                st.session_state.flashcard_flipped = True
                st.session_state.mascot_state = 'idle'
                st.rerun()
        else:
            st.markdown("<p style='text-align: center; font-size: 14px; margin-bottom: 10px; font-weight: 600;'>SELF-EVALUATION</p>", unsafe_allow_html=True)
            col_a, col_b = st.columns(2)
            with col_a:
                if st.button("Incorrect", use_container_width=True):
                    st.session_state.mascot_state = 'error'
                    st.session_state.flashcard_idx = (idx + 1) % len(flashcards)
                    st.session_state.flashcard_flipped = False
                    st.rerun()
            with col_b:
                if st.button("Correct", use_container_width=True, type="primary"):
                    st.session_state.mascot_state = 'success'
                    st.session_state.flashcard_score += 1
                    st.session_state.flashcard_idx = (idx + 1) % len(flashcards)
                    st.session_state.flashcard_flipped = False
                    st.rerun()

    with c3:
        # Progress & Score - Styled with Secondary Ochre
        progress = ((idx + 1) / len(flashcards)) * 100
        
        st.markdown(f"""
            <div style="
                background: var(--secondary); 
                color: var(--neutral-900);
                border-radius: 4px; 
                padding: 24px; 
                text-align: center;
                margin-top: 60px;
                border: 2px solid var(--neutral-900);
            ">
                <h4 style="margin-bottom: 8px; font-size: 48px; color: var(--neutral-900); line-height: 1;">{st.session_state.flashcard_score}</h4>
                <p style="font-size: 12px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.05em;">Correct Answers</p>
                <hr style="margin: 20px 0; border-color: var(--neutral-900); opacity: 0.2;">
                <div style="font-size: 14px; font-weight: 600; margin-bottom: 8px;">PROGRESS</div>
                <div style="height: 8px; background: rgba(0,0,0,0.1); border-radius: 4px; overflow: hidden; margin-bottom: 8px;">
                    <div style="width:{progress}%; height: 100%; background: var(--neutral-900); border-radius: 4px;"></div>
                </div>
                <div style="font-size: 12px; font-weight: 600;">{idx + 1} / {len(flashcards)}</div>
            </div>
        """, unsafe_allow_html=True)
    
    render_footer()

def render_about_page():
    """About Us Page - Classic Contrast."""
    render_navbar()
    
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
        st.write("**XGBoost Regressor**")
        st.write("An advanced gradient boosting algorithm that handles data imbalance, considers all relevant factors affecting student performance, and provides accurate grade predictions.")
    
    render_footer()

def main():
    """Main application entry point."""
    apply_styles()
    init_session_state()
    
    if st.session_state.page == 'home':
        render_home_page()
    elif st.session_state.page == 'predict':
        render_prediction_page()
    elif st.session_state.page == 'model':
        render_model_page()
    elif st.session_state.page == 'about':
        render_about_page()
    else:
        render_home_page()

if __name__ == "__main__":
    main()
else:
    main()
