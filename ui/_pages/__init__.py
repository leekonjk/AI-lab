"""Page modules for SmartEd Dashboard."""

from ui._pages.home import render_home_page
from ui._pages.predict import render_prediction_page
from ui._pages.model import render_model_page
from ui._pages.about import render_about_page
from ui._pages.flashcards import render_flashcards_page

__all__ = [
    'render_home_page',
    'render_prediction_page', 
    'render_model_page',
    'render_about_page',
    'render_flashcards_page',
]
