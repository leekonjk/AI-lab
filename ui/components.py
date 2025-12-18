"""
SmartEd UI Components
=====================
This module contains reusable UI components for the dashboard.

Components:
- render_header: Main header with logo
- render_result_card: Grade result display
- render_progress_bar: Quiz progress indicator
- render_question_card: Individual question display
- render_tips: Fallback improvement tips
"""

import streamlit as st
import pandas as pd
import altair as alt

# Strict Palette Matching styles.py (Classic Contrast)
PALETTE = {
    "primary": "#1C2833", # Navy
    "secondary": "#A3893D", # Ochre
    "success": "#145A32", # Deep Green
    "warning": "#A3893D", # Aligned with Ochre
    "danger": "#922B21", # Deep Red
    "neutral_900": "#000000",
    "neutral_600": "#333333",
    "neutral_200": "#E5E5E5",
}

def render_header(role_emoji="🎓", role_text=""):
    """
    Render the main header with logo and role indicator.
    """
    subtitle = f"{role_emoji} {role_text}" if role_text else "AI-Powered Student Performance Predictor"
    
    st.markdown(f"""
        <div class="header">
            <h1 style="font-family: 'Inter', sans-serif;">🎓 SmartEd</h1>
            <p style="font-size: 14px; color: var(--neutral-600); border-bottom: 2px solid var(--secondary); display: inline-block; padding-bottom: 4px;">{subtitle}</p>
        </div>
    """, unsafe_allow_html=True)


def render_gauge_chart(value, max_value=20):
    """
    Render a CSS-based circular gauge chart with strict system colors.
    """
    percentage = (value / max_value) * 100
    stroke_dashoffset = 283 - (283 * percentage / 100)
    
    # Semantic Colors - High Contrast
    if value >= 15: color = PALETTE["success"]
    elif value >= 12: color = PALETTE["primary"]
    elif value >= 10: color = PALETTE["warning"]
    else: color = PALETTE["danger"]
    
    st.markdown(f"""
        <div class="gauge-container">
            <div class="gauge-outer">
                <div class="gauge-inner">
                    <div class="gauge-value" style="color: {color};">{value:.1f}</div>
                    <div class="gauge-label">Score / {max_value}</div>
                </div>
                <svg xmlns="http://www.w3.org/2000/svg" version="1.1" width="140px" height="140px">
                    <circle cx="70" cy="70" r="60" stroke-linecap="round" stroke="var(--neutral-200)" stroke-width="10" fill="none" />
                </svg>
                <svg xmlns="http://www.w3.org/2000/svg" version="1.1" width="140px" height="140px" style="position: absolute; top: 0; left: 0;">
                    <circle cx="70" cy="70" r="60" stroke-linecap="round" 
                            style="stroke: {color}; stroke-dashoffset: {stroke_dashoffset}; stroke-dasharray: 377; stroke-width: 10; fill: none; transform: rotate(-90deg); transform-origin: 50% 50%;" />
                </svg>
            </div>
        </div>
        
        <style>
            .gauge-container {{
                display: flex;
                justify-content: center;
                align-items: center;
                padding: 16px;
                background: var(--white);
                border-radius: 4px;
                border: 1px solid var(--neutral-200);
                margin-bottom: 16px;
            }}
            .gauge-outer {{
                width: 140px;
                height: 140px;
                position: relative;
            }}
            .gauge-inner {{
                position: absolute;
                top: 50%;
                left: 50%;
                transform: translate(-50%, -50%);
                text-align: center;
                z-index: 2;
            }}
            .gauge-value {{
                font-size: 36px;
                font-weight: 700;
                line-height: 1;
                margin-bottom: 2px;
                color: var(--neutral-900);
                letter-spacing: -0.03em;
                font-family: 'Inter', sans-serif;
            }}
            .gauge-label {{
                font-size: 11px;
                color: var(--neutral-600);
                font-weight: 600;
                text-transform: uppercase;
                letter-spacing: 0.05em;
            }}
            circle {{
                transition: stroke-dashoffset 1.5s cubic-bezier(0.4, 0, 0.2, 1);
            }}
        </style>
    """, unsafe_allow_html=True)


def render_feature_importance(model_bundle):
    """
    Render feature importance chart using consistent styling.
    """
    if not model_bundle:
        return

    try:
        model = model_bundle.get('regression_model')
        feature_names = model_bundle.get('feature_names', [])
        
        if not hasattr(model, 'feature_importances_'):
            return

        importances = model.feature_importances_
        df = pd.DataFrame({
            'Feature': feature_names,
            'Importance': importances
        }).sort_values('Importance', ascending=False).head(8)
        
        df['Feature'] = df['Feature'].apply(lambda x: x.replace('_', ' ').title())

        st.markdown(f"""
            <div style="margin-bottom: 12px;">
                <h3 style="font-size: 16px; margin-bottom: 4px; font-family: 'Inter', sans-serif;">Influence Factors</h3>
                <p style="font-size: 13px; color: var(--neutral-600);">Key data points affecting this prediction.</p>
            </div>
        """, unsafe_allow_html=True)
        
        # Simple, clean bar chart matching the system
        chart = alt.Chart(df).mark_bar(
            cornerRadiusEnd=2,
            height=24,
            color=PALETTE["primary"]
        ).encode(
            x=alt.X('Importance', axis=None),
            y=alt.Y('Feature', sort='-x', axis=alt.Axis(
                labelLimit=200, 
                labelFontSize=13, 
                labelFont="Inter", 
                labelColor=PALETTE["neutral_900"],
                title=None,
                domain=False,
                ticks=False
            )),
            tooltip=['Feature', alt.Tooltip('Importance', format='.1%')]
        ).properties(
            height=300
        ).configure_view(
            strokeWidth=0
        )
        
        st.altair_chart(chart, use_container_width=True)
        
    except Exception as e:
        st.error(f"Visualization error: {e}")


def render_result_card(grade):
    """
    Render the grade result card with strict layout and high contrast.
    """
    if grade >= 15:
        status = "Excellent"
        color = PALETTE["success"]
        icon = "🌟"
        msg = "Performance is in the top tier."
    elif grade >= 12:
        status = "Good"
        color = PALETTE["primary"]
        icon = "✨"
        msg = "Solid performance with potential."
    elif grade >= 10:
        status = "Passing"
        color = PALETTE["warning"]
        icon = "✅"
        msg = "Meeting minimum requirements."
    else:
        status = "At Risk"
        color = PALETTE["danger"]
        icon = "⚠️"
        msg = "Immediate intervention recommended."
    
    st.markdown(f"""
        <div style="
            background: var(--white); 
            border: 2px solid {color};
            border-left: 4px solid {color};
            padding: 12px 16px; 
            border-radius: 4px;
            margin-bottom: 12px;
            display: flex;
            align-items: center;
            gap: 12px;
        ">
            <div style="font-size: 24px; line-height: 1;">{icon}</div>
            <div>
                <h3 style="color: {color}; margin: 0 0 2px 0; font-size: 16px; font-weight: 700; font-family: 'Inter', sans-serif;">{status}</h3>
                <p style="margin: 0; color: var(--neutral-600); font-size: 13px; line-height: 1.3;">{msg}</p>
            </div>
        </div>
    """, unsafe_allow_html=True)
    
    render_gauge_chart(grade)
    return status, color


def render_progress_bar(current_step, total_steps):
    """
    Render the quiz progress bar.
    """
    progress = ((current_step + 1) / total_steps) * 100
    
    st.markdown(f"""
        <div style="margin-bottom: 32px;">
            <div style="display: flex; justify-content: space-between; margin-bottom: 8px;">
                <span style="font-size: 13px; font-weight: 700; color: var(--neutral-900);">QUESTION {current_step + 1}</span>
                <span style="font-size: 13px; color: var(--neutral-600);">{total_steps} TOTAL</span>
            </div>
            <div style="height: 8px; background: var(--neutral-200); border-radius: 4px; overflow: hidden; border: 1px solid var(--neutral-300);">
                <div style="width:{progress}%; height: 100%; background: var(--secondary); border-radius: 4px; transition: width 0.3s ease;"></div>
            </div>
        </div>
    """, unsafe_allow_html=True)


def render_question_card(question):
    """
    Render a question card using system typography.
    """
    st.markdown(f"""
        <div style="margin-bottom: 24px;">
            <div style="
                font-size: 12px; 
                text-transform: uppercase; 
                letter-spacing: 0.1em; 
                color: var(--secondary); 
                font-weight: 700; 
                margin-bottom: 12px;
            ">
                Data Point
            </div>
            <div style="
                font-size: 22px; 
                font-weight: 700; 
                color: var(--neutral-900); 
                margin-bottom: 8px;
                letter-spacing: -0.01em;
                font-family: 'Inter', sans-serif;
            ">
                {question['q']}
            </div>
            <div style="
                font-size: 16px; 
                color: var(--neutral-600);
                font-style: italic;
            ">
                {question['hint']}
            </div>
        </div>
    """, unsafe_allow_html=True)


def render_ai_status(is_online, status_text):
    """
    Render the AI status indicator.
    """
    color = PALETTE["success"] if is_online else PALETTE["danger"]
    
    st.markdown(f"""
        <div style="
            display: flex; 
            justify-content: space-between; 
            align-items: center; 
            margin-top: 40px; 
            padding-bottom: 16px; 
            border-bottom: 1px solid var(--neutral-300);
        ">
            <h3 style="margin: 0; font-size: 16px; font-family: 'Inter', sans-serif; font-weight: 700;">AI Analysis</h3>
            <span style="
                color: {color}; 
                padding: 4px 10px; 
                font-size: 12px; 
                font-weight: 700;
                text-transform: uppercase;
                letter-spacing: 0.05em;
                border: 1px solid {color};
                border-radius: 2px;
            ">
                {status_text}
            </span>
        </div>
    """, unsafe_allow_html=True)


def render_ai_suggestions(suggestions):
    """
    Render AI-generated suggestions as a structured insights card.
    """
    st.markdown(f"""
        <div style="margin-top: 24px;">
            <div style="
                background: var(--white); 
                padding: 24px; 
                border: 1px solid var(--neutral-900);
                border-radius: 4px;
                box-shadow: 4px 4px 0px rgba(0,0,0,0.1);
            ">
                <div style="display: flex; gap: 12px; margin-bottom: 16px; border-bottom: 1px solid var(--neutral-200); padding-bottom: 12px;">
                    <div style="
                        width: 32px; height: 32px; 
                        background: var(--neutral-900); 
                        color: white; 
                        border-radius: 2px; 
                        display: flex; 
                        align-items: center; 
                        justify-content: center; 
                        font-size: 16px;
                    ">🤖</div>
                    <div>
                        <div style="font-weight: 700; font-size: 14px; color: var(--neutral-900); text-transform: uppercase;">SmartEd Assistant</div>
                        <div style="font-size: 12px; color: var(--neutral-600);">Generated Analysis</div>
                    </div>
                </div>
                <div style="
                    font-size: 15px; 
                    line-height: 1.6; 
                    color: var(--neutral-900); 
                    white-space: pre-wrap;
                ">
                    {suggestions}
                </div>
            </div>
        </div>
    """, unsafe_allow_html=True)


def render_tips(answers, grade):
    """
    Render fallback tips.
    """
    tips = []
    if answers.get('studytime', 2) <= 2:
        tips.append("📚 Increase weekly study time to 5+ hours.")
    if answers.get('absences', 0) > 5:
        tips.append("🏫 Prioritize attendance to improve consistency.")
    if answers.get('failures', 0) > 0:
        tips.append("🎯 Focus on core concept mastery.")
    
    if not tips:
        tips = ["🌟 Maintain current study habits."]
    
    for tip in tips:
        st.markdown(f"""
            <div style="
                background: var(--white); 
                border: 1px solid var(--warning); 
                border-left: 4px solid var(--warning);
                color: var(--neutral-900); 
                padding: 12px 16px; 
                border-radius: 2px; 
                font-size: 14px; 
                font-weight: 600; 
                margin-bottom: 12px;
            ">
                {tip}
            </div>
        """, unsafe_allow_html=True)


def render_model_accuracy(model_bundle):
    """
    Render model accuracy metrics in a compact grid.
    """
    if model_bundle and 'metrics' in model_bundle:
        metrics = model_bundle['metrics']
        reg = metrics.get('regression', {})
        
        st.markdown("### Model Metrics")
        col1, col2, col3 = st.columns(3)
        col1.metric("R² Score", f"{reg.get('R2', 0)*100:.1f}%")
        col2.metric("MAE", f"{reg.get('MAE', 0):.2f}")
        col3.metric("RMSE", f"{reg.get('RMSE', 0):.2f}")
