"""Model insights page for SmartEd Dashboard."""

import streamlit as st
from ui.navbar import render_navbar
from ui.footer import render_footer
from ui.prediction import load_model
from ui.ai_suggestions import check_ollama_status


def render_model_page():
    """Model Insights Page."""
    render_navbar()
    st.markdown("<h1 style='font-family: Inter, sans-serif; border-bottom: 4px solid var(--primary); padding-bottom: 16px; margin-bottom: 40px;'>AI Model Insights</h1>", unsafe_allow_html=True)
    
    # Load model bundle to get actual model names and blend weights
    model_bundle = load_model()
    reg_name = model_bundle.get('regression_model_name', 'Random Forest') if model_bundle else 'Random Forest'
    ctx_name = model_bundle.get('context_model_name', 'Random Forest') if model_bundle else 'Random Forest'
    clf_name = model_bundle.get('classification_model_name', 'XGBoost') if model_bundle else 'XGBoost'
    blend = model_bundle.get('blend', {}) if model_bundle else {}
    grade_weight = blend.get('grade_weight', 0.7)
    context_weight = blend.get('context_weight', 0.3)
    metrics = model_bundle.get('metrics', {}) if model_bundle else {}
    
    c1, c2 = st.columns([2, 1])
    
    with c1:
        st.markdown(f"### Algorithm: Blended Ensemble")
        st.write(f"We use a **blended ensemble** of two models for accurate and balanced predictions:")
        st.markdown(f"""
- **Grade Model ({reg_name}):** Uses all features including G1/G2 grades — weight: **{grade_weight:.0%}**
- **Context Model ({ctx_name}):** Excludes G1/G2 to emphasize lifestyle/study factors — weight: **{context_weight:.0%}**
- **Classification ({clf_name}):** Categorizes students as High/Medium/Low performers
""")

        st.markdown("""
### Factors Considered
- **Attendance** (absences)
- **Quiz scores and assignment grades** (G1, G2)
- **Study habits** (studytime, failures)
- **Family support** (famsup, Medu, Fedu)
- **Previous academic performance** (failures)
- **Lifestyle factors** (goout, Dalc, Walc, health, freetime)
        """)
        
        # Show metrics if available
        if metrics:
            reg_metrics = metrics.get('regression', {})
            clf_metrics = metrics.get('classification', {})
            st.markdown("### Model Performance")
            col_a, col_b = st.columns(2)
            with col_a:
                st.metric("Regression RMSE", f"{reg_metrics.get('RMSE', 0):.3f}")
                st.metric("Regression R²", f"{reg_metrics.get('R2', 0):.3f}")
            with col_b:
                st.metric("Classification Accuracy", f"{clf_metrics.get('Accuracy', 0):.1%}")
                st.metric("Classification F1", f"{clf_metrics.get('F1-Score', 0):.3f}")
        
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
                            {'role': 'system', 'content': f'You are an AI assistant explaining a blended ML ensemble trained on UCI Student Performance dataset. The system uses {reg_name} (grade model, {grade_weight:.0%} weight) and {ctx_name} (context model, {context_weight:.0%} weight) for regression, plus {clf_name} for classification. The model considers attendance, study habits, family support, lifestyle factors, and previous grades. Be concise and technical.'},
                            {'role': 'user', 'content': user_q}
                        ])
                        ai_answer = response['message']['content']
                        st.session_state.model_qa_history.append({'q': user_q, 'a': ai_answer})
                    except Exception as e:
                        st.error(f"AI Error: {str(e)}")
            else:
                ai_answer = f"SmartEd uses a blended ensemble: {reg_name} (grade model, {grade_weight:.0%}) + {ctx_name} (context model, {context_weight:.0%}). The context model excludes G1/G2 so lifestyle factors like studytime, absences, and family support have meaningful influence. Classification uses {clf_name} to categorize students as High/Medium/Low performers."
                st.session_state.model_qa_history.append({'q': user_q, 'a': ai_answer})
        
        for qa in reversed(st.session_state.model_qa_history[-3:]):
            st.markdown(f"**Q:** {qa['q']}")
            st.markdown(f"**AI:** {qa['a']}")
            st.markdown("---")
    
    render_footer()
