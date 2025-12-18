"""
SmartEd Footer Component
========================
"""

import streamlit as st


def render_footer():
    """Render professional footer with links and copyright."""
    
    st.markdown("""
        <div style="background: #1C2833; color: white; padding: 48px 32px 0 32px; margin-top: 40px; margin-bottom: 0;">
            <div style="display: grid; grid-template-columns: 2fr 1fr 1fr 1fr; gap: 48px; margin-bottom: 40px;">
                <div>
                    <h3 style="color: #A3893D; font-size: 20px; margin-bottom: 16px;">🎓 SmartEd</h3>
                    <p style="color: #AAA; font-size: 14px; line-height: 1.6; margin-bottom: 16px;">Predict student performance with machine learning. Fast, accurate, and insightful predictions powered by UCI dataset.</p>
                    <div style="display: flex; gap: 12px;">
                        <a href="#" style="color: #A3893D; text-decoration: none; font-size: 20px;">📧</a>
                        <a href="#" style="color: #A3893D; text-decoration: none; font-size: 20px;">🔗</a>
                        <a href="#" style="color: #A3893D; text-decoration: none; font-size: 20px;">📱</a>
                    </div>
                </div>
                <div>
                    <h4 style="color: white; font-size: 14px; text-transform: uppercase; letter-spacing: 0.1em; margin-bottom: 16px;">Product</h4>
                    <div style="display: flex; flex-direction: column; gap: 8px;">
                        <a href="#" style="color: #AAA; text-decoration: none; font-size: 14px;">Features</a>
                        <a href="#" style="color: #AAA; text-decoration: none; font-size: 14px;">Pricing</a>
                        <a href="#" style="color: #AAA; text-decoration: none; font-size: 14px;">API</a>
                        <a href="#" style="color: #AAA; text-decoration: none; font-size: 14px;">Documentation</a>
                    </div>
                </div>
                <div>
                    <h4 style="color: white; font-size: 14px; text-transform: uppercase; letter-spacing: 0.1em; margin-bottom: 16px;">Company</h4>
                    <div style="display: flex; flex-direction: column; gap: 8px;">
                        <a href="#" style="color: #AAA; text-decoration: none; font-size: 14px;">About</a>
                        <a href="#" style="color: #AAA; text-decoration: none; font-size: 14px;">Blog</a>
                        <a href="#" style="color: #AAA; text-decoration: none; font-size: 14px;">Careers</a>
                        <a href="#" style="color: #AAA; text-decoration: none; font-size: 14px;">Contact</a>
                    </div>
                </div>
                <div>
                    <h4 style="color: white; font-size: 14px; text-transform: uppercase; letter-spacing: 0.1em; margin-bottom: 16px;">Legal</h4>
                    <div style="display: flex; flex-direction: column; gap: 8px;">
                        <a href="#" style="color: #AAA; text-decoration: none; font-size: 14px;">Privacy</a>
                        <a href="#" style="color: #AAA; text-decoration: none; font-size: 14px;">Terms</a>
                        <a href="#" style="color: #AAA; text-decoration: none; font-size: 14px;">Security</a>
                        <a href="#" style="color: #AAA; text-decoration: none; font-size: 14px;">Cookies</a>
                    </div>
                </div>
            </div>
            <div style="border-top: 1px solid rgba(255,255,255,0.1); padding-top: 24px; display: flex; justify-content: space-between; align-items: center;">
                <p style="color: #888; font-size: 13px; margin: 0;">© 2025 SmartEd. All rights reserved. Built with UCI Student Performance Dataset.</p>
                <p style="color: #888; font-size: 13px; margin: 0;">Powered by ML Ensemble • Ollama AI</p>
            </div>
        </div>
    """, unsafe_allow_html=True)
