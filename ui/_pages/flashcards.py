"""Flashcards page for SmartEd Dashboard."""

import streamlit as st
from ui.navbar import render_navbar
from ui.footer import render_footer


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
        st.session_state.mascot_state = 'idle'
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
    if st.session_state.mascot_state == 'success':
        mascot_icon = "bi-check-circle-fill"
        mascot_color = "var(--success)"
        mascot_msg = "Correct"
    elif st.session_state.mascot_state == 'error':
        mascot_icon = "bi-x-circle-fill"
        mascot_color = "var(--danger)"
        mascot_msg = "Incorrect"
    else:
        mascot_icon = "bi-shield-check"
        mascot_color = "var(--primary)"
        mascot_msg = "Ready"
    
    # Layout: Mascot | Card (1/3 width) | Stats
    c1, c2, c3 = st.columns([1, 2, 1])
    
    with c1:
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
        is_flipped = st.session_state.flashcard_flipped
        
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
                border: 4px solid {card_border};
                border-radius: 4px;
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
