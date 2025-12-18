"""Home page for SmartEd Dashboard."""

import streamlit as st
from ui.navbar import render_navbar
from ui.footer import render_footer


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
                <p style="color: #666; font-size: 14px; line-height: 1.5;">Input student information including attendance, quiz/assignment scores, study habits, family support, previous academic performance, and lifestyle factors.</p>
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
                <p style="color: #666; font-size: 14px; line-height: 1.5;">Our ML ensemble analyzes balanced data and predicts the final grade (0-20 scale) with high accuracy.</p>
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
