import joblib
import os

try:
    results = joblib.load('models/results_regression.pkl')
    print("Keys:", results.keys())
    if 'XGBoost' in results:
        print("XGBoost metrics:", results['XGBoost'])
    elif 'Random Forest' in results:
        print("Random Forest metrics:", results['Random Forest'])
except Exception as e:
    print("Error loading results:", e)
