"""
SmartEd Prediction Module
=========================
This module handles ML model loading and grade prediction.

Functions:
- load_model: Load the trained model bundle from disk
- predict_grade: Make a prediction using the loaded model
"""

import os
import joblib
import pandas as pd
import numpy as np
import streamlit as st


@st.cache_resource
def load_model():
    """
    Load the trained model bundle from disk.
    Uses Streamlit caching for performance.
    
    Returns:
        dict or None: Model bundle containing:
            - regression_model: Trained XGBoost model
            - scaler: StandardScaler for feature normalization
            - feature_names: List of feature column names
            - label_encoders: Dict of label encoders for categorical vars
            - metrics: Dict with model performance metrics
    """
    # Try XGBoost first, fallback to model_bundle
    xgboost_path = 'models/xgboost_regression.pkl'
    model_path = 'models/model_bundle.pkl'
    
    if os.path.exists(xgboost_path):
        bundle = joblib.load(xgboost_path)
        # Handle different bundle formats
        if isinstance(bundle, dict):
            if 'regression_model' not in bundle:
                return {'regression_model': bundle.get('model', bundle), 'scaler': bundle.get('scaler'), 'feature_names': bundle.get('feature_names', [])}
            return bundle
        else:
            # It's a raw model object, load model_bundle for scaler/features
            if os.path.exists(model_path):
                main_bundle = joblib.load(model_path)
                main_bundle['regression_model'] = bundle
                return main_bundle
            return {'regression_model': bundle, 'scaler': None, 'feature_names': []}
    if os.path.exists(model_path):
        return joblib.load(model_path)
    return None


def predict_grade(model_bundle, answers):
    """
    Predict the final grade (G3) based on student answers.
    
    Args:
        model_bundle (dict): Loaded model bundle
        answers (dict): Student's answers from the quiz
        
    Returns:
        float: Predicted grade (0-20 scale)
        
    Process:
    1. Convert categorical variables to numeric
    2. Fill in default values for missing features
    3. Scale features using the trained scaler
    4. Make prediction using the model
    5. Clip result to valid range (0-20)
    """
    # Fallback if no model
    if model_bundle is None:
        return (answers.get('G1', 10) + answers.get('G2', 10)) / 2
    
    try:
        # Extract model components
        model = model_bundle['regression_model']
        scaler = model_bundle['scaler']
        features = model_bundle['feature_names']
        
        # Categorical to numeric mappings
        # These match the encoding used during training
        cat_mappings = {
            'school': {'GP': 0, 'MS': 1},
            'sex': {'F': 0, 'M': 1},
            'address': {'R': 0, 'U': 1},
            'famsize': {'GT3': 0, 'LE3': 1},
            'Pstatus': {'A': 0, 'T': 1},
            'Mjob': {'at_home': 0, 'health': 1, 'other': 2, 'services': 3, 'teacher': 4},
            'Fjob': {'at_home': 0, 'health': 1, 'other': 2, 'services': 3, 'teacher': 4},
            'reason': {'course': 0, 'home': 1, 'other': 2, 'reputation': 3},
            'guardian': {'father': 0, 'mother': 1, 'other': 2},
            'schoolsup': {'no': 0, 'yes': 1},
            'famsup': {'no': 0, 'yes': 1},
            'paid': {'no': 0, 'yes': 1},
            'activities': {'no': 0, 'yes': 1},
            'nursery': {'no': 0, 'yes': 1},
            'higher': {'no': 0, 'yes': 1},
            'internet': {'no': 0, 'yes': 1},
            'romantic': {'no': 0, 'yes': 1}
        }
        
        # Convert answers
        data = answers.copy()
        for col, mapping in cat_mappings.items():
            if col in data and isinstance(data[col], str):
                data[col] = mapping.get(data[col], 0)
        
        # Default values for all features
        # Used when a feature is not in the answers
        full_data = {
            'school': 0, 'sex': 1, 'age': 17, 'address': 1, 'famsize': 0, 'Pstatus': 1,
            'Medu': 2, 'Fedu': 2, 'Mjob': 2, 'Fjob': 2, 'reason': 0, 'guardian': 1,
            'traveltime': 2, 'studytime': 2, 'failures': 0, 'schoolsup': 0, 'famsup': 1,
            'paid': 0, 'activities': 1, 'nursery': 1, 'higher': 1, 'internet': 1,
            'romantic': 0, 'famrel': 4, 'freetime': 3, 'goout': 3, 'Dalc': 1, 'Walc': 1,
            'health': 3, 'absences': 5, 'G1': 12, 'G2': 12
        }
        
        # Update with user answers
        for k, v in data.items():
            if k in full_data:
                full_data[k] = v
        
        # Create DataFrame and scale
        input_df = pd.DataFrame([full_data])[features]
        input_scaled = scaler.transform(input_df)
        
        # Predict and clip to valid range
        pred = model.predict(input_scaled)[0]
        return float(np.clip(pred, 0, 20))
        
    except Exception as e:
        # Fallback: average of G1 and G2
        return (answers.get('G1', 10) + answers.get('G2', 10)) / 2
