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
    # Always use model_bundle.pkl which contains all models, scalers, and metadata
    model_path = 'models/model_bundle.pkl'
    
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
        scaler = model_bundle.get('scaler')
        features = model_bundle.get('feature_names', [])
        context_model = model_bundle.get('context_regression_model')
        context_scaler = model_bundle.get('context_scaler')
        context_features = model_bundle.get('context_feature_names', [])
        label_encoders = model_bundle.get('label_encoders', {})
        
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
        if label_encoders:
            for col, le in label_encoders.items():
                if col in data and isinstance(data[col], str):
                    try:
                        if data[col] in le.classes_:
                            data[col] = int(le.transform([data[col]])[0])
                        else:
                            data[col] = 0
                    except Exception:
                        data[col] = 0
        else:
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

        numeric_ranges = {
            'age': (15, 22),
            'absences': (0, 93),
            'G1': (0, 20),
            'G2': (0, 20),
            'studytime': (1, 4),
            'traveltime': (1, 4),
            'failures': (0, 3),
            'famrel': (1, 5),
            'freetime': (1, 5),
            'goout': (1, 5),
            'Dalc': (1, 5),
            'Walc': (1, 5),
            'health': (1, 5),
            'Medu': (0, 4),
            'Fedu': (0, 4),
        }

        for col, (mn, mx) in numeric_ranges.items():
            if col in full_data:
                try:
                    val = float(full_data[col])
                    full_data[col] = float(np.clip(val, mn, mx))
                except Exception:
                    full_data[col] = float(mn)

        base_df = pd.DataFrame([full_data])

        def _predict(_model, _scaler, _features):
            df = base_df
            if _features:
                df = df[_features]
            if _scaler is not None:
                X_scaled = _scaler.transform(df)
                X = pd.DataFrame(X_scaled, columns=df.columns)
            else:
                X = df
            return float(_model.predict(X)[0])

        pred_grade = _predict(model, scaler, features)

        pred = pred_grade
        if context_model is not None and context_features:
            try:
                pred_context = _predict(context_model, context_scaler, context_features)
                blend = model_bundle.get('blend', {})
                w_grade = float(blend.get('grade_weight', 0.7))
                w_ctx = float(blend.get('context_weight', 0.3))
                w_sum = (w_grade + w_ctx) if (w_grade + w_ctx) != 0 else 1.0
                w_grade /= w_sum
                w_ctx /= w_sum
                pred = (w_grade * pred_grade) + (w_ctx * pred_context)
            except Exception:
                pred = pred_grade

        return float(np.clip(pred, 0, 20))
        
    except Exception as e:
        # Fallback: average of G1 and G2
        return (answers.get('G1', 10) + answers.get('G2', 10)) / 2
