"""
SmartEd AI Suggestions Module
=============================
This module handles AI-powered improvement suggestions using Ollama.

Ollama runs LOCALLY on your GPU - no internet required!
Model: Llama 3.2 (1B parameters)

Functions:
- check_ollama_status: Check if Ollama is running
- get_ai_suggestions: Generate personalized tips
"""


def check_ollama_status():
    """
    Check if Ollama is running locally.
    
    Returns:
        tuple: (is_online: bool, status_text: str)
        
    Status indicators:
    - 🟢 LOCAL (GPU): Ollama is running on your GPU
    - 🔴 OFFLINE: Ollama is not available
    """
    try:
        import ollama
        ollama.list()  # Try to list models
        return True, "🟢 LOCAL (GPU)"
    except:
        return False, "🔴 OFFLINE"


def get_ai_suggestions(answers, predicted_grade):
    """
    Generate personalized improvement suggestions using Llama 3.2.
    
    Args:
        answers (dict): Student's quiz answers
        predicted_grade (float): Predicted final grade
        
    Returns:
        str or None: AI-generated suggestions, or None if unavailable
        
    Process:
    1. Build comprehensive prompt with student profile
    2. Send to Ollama (Llama 3.2 1B model)
    3. Return generated suggestions
    """
    try:
        import ollama
        
        study_map = {1: 'less than 2 hours', 2: '2-5 hours', 3: '5-10 hours', 4: 'more than 10 hours'}
        
        # Identify weak areas
        weak_areas = []
        if answers.get('studytime', 2) <= 2:
            weak_areas.append("low study time")
        if answers.get('absences', 0) > 5:
            weak_areas.append("high absences")
        if answers.get('failures', 0) > 0:
            weak_areas.append("past failures")
        if answers.get('internet') == 'no':
            weak_areas.append("no internet access")
        if answers.get('famsup') == 'no':
            weak_areas.append("limited family support")
        
        weak_str = ", ".join(weak_areas) if weak_areas else "none identified"
        
        prompt = f"""You are a friendly educational advisor helping a student improve their grades.

STUDENT SUMMARY:
- Name: {answers.get('student_name', 'Student')}
- Current grades: Period 1 = {answers.get('G1', 12)}/20, Period 2 = {answers.get('G2', 12)}/20
- Predicted final grade: {predicted_grade:.1f}/20
- Weekly study time: {study_map.get(answers.get('studytime', 2), '2-5 hours')}
- School absences: {answers.get('absences', 0)} days
- Past class failures: {answers.get('failures', 0)}
- Has internet: {'Yes' if answers.get('internet') == 'yes' else 'No'}
- Family helps with studies: {'Yes' if answers.get('famsup') == 'yes' else 'No'}
- Wants to go to university: {'Yes' if answers.get('higher') == 'yes' else 'No'}

AREAS TO IMPROVE: {weak_str}

Based on this profile, write 3 SPECIFIC suggestions on WHERE and HOW to improve. Format as:

1. [AREA]: [Specific action to take]
2. [AREA]: [Specific action to take]  
3. [AREA]: [Specific action to take]

Be encouraging, practical, and specific. Focus on actionable steps the student can take TODAY."""

        response = ollama.chat(model='llama3.2:1b', messages=[
            {'role': 'user', 'content': prompt}
        ])
        return response['message']['content']
    except Exception as e:
        return None


def get_loading_html():
    """
    Get HTML for the AI loading animation.
    
    Returns:
        str: HTML with animated loading indicator
    """
    return """
        <div class="ai-box" style="text-align: center;">
            <div style="font-size: 40px; animation: pulse 1s infinite;">🧠</div>
            <div style="margin-top: 15px; font-size: 16px;">
                <strong>AI is thinking...</strong><br>
                <span style="opacity: 0.7;">Analyzing student profile with Llama 3.2 (1B) on your GPU</span>
            </div>
            <div style="margin-top: 15px;">
                <div style="width: 200px; height: 4px; background: rgba(255,255,255,0.2); border-radius: 2px; margin: 0 auto; overflow: hidden;">
                    <div style="width: 100%; height: 100%; background: linear-gradient(90deg, transparent, #fff, transparent); animation: shimmer 1.5s infinite;"></div>
                </div>
            </div>
        </div>
        <style>
            @keyframes shimmer {
                0% { transform: translateX(-100%); }
                100% { transform: translateX(100%); }
            }
            @keyframes pulse {
                0%, 100% { transform: scale(1); }
                50% { transform: scale(1.1); }
            }
        </style>
    """
