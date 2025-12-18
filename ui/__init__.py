"""
SmartEd UI Components
=====================
This package contains all UI components for the SmartEd dashboard.

Components:
- styles.py: CSS styles and animations
- questions.py: Quiz questions data
- prediction.py: ML model loading and prediction
- ai_suggestions.py: Ollama AI integration
- pdf_report.py: PDF report generation
- components.py: Reusable UI components
"""

from .styles import apply_styles
from .questions import QUESTIONS, NUM_QUESTIONS
from .prediction import load_model, predict_grade
from .ai_suggestions import check_ollama_status, get_ai_suggestions
from .pdf_report import generate_pdf_report
from .components import render_header, render_result_card, render_progress_bar
