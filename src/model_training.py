import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.ensemble import RandomForestRegressor, RandomForestClassifier
try:
    from xgboost import XGBRegressor, XGBClassifier
    XGBOOST_AVAILABLE = True
except ImportError:
    XGBOOST_AVAILABLE = False
    print("Warning: XGBoost not installed. Skipping XGBoost models.")
try:
    from lightgbm import LGBMRegressor, LGBMClassifier
    LIGHTGBM_AVAILABLE = True
except ImportError:
    LIGHTGBM_AVAILABLE = False
    print("Warning: LightGBM not installed. Skipping LightGBM models.")
from sklearn.metrics import (mean_absolute_error, mean_squared_error, r2_score,
                             accuracy_score, f1_score, classification_report, 
                             confusion_matrix)
import joblib
import os

class ModelTrainer:
    def __init__(self, task='regression'):
        self.task = task
        self.models = {}
        self.results = {}
        
    def initialize_models(self):
        if self.task == 'regression':
            self.models = {
                'Linear Regression': LinearRegression(),
                'Random Forest': RandomForestRegressor(n_estimators=100, random_state=42, max_depth=10)
            }
            if XGBOOST_AVAILABLE:
                self.models['XGBoost'] = XGBRegressor(n_estimators=100, random_state=42, max_depth=5, learning_rate=0.1)
            if LIGHTGBM_AVAILABLE:
                self.models['LightGBM'] = LGBMRegressor(n_estimators=100, random_state=42, max_depth=5, learning_rate=0.1, verbose=-1)
        else:
            self.models = {
                'Logistic Regression': LogisticRegression(max_iter=1000, random_state=42),
                'Random Forest': RandomForestClassifier(n_estimators=100, random_state=42, max_depth=10)
            }
            if XGBOOST_AVAILABLE:
                self.models['XGBoost'] = XGBClassifier(n_estimators=100, random_state=42, max_depth=5, learning_rate=0.1, eval_metric='mlogloss')
            if LIGHTGBM_AVAILABLE:
                self.models['LightGBM'] = LGBMClassifier(n_estimators=100, random_state=42, max_depth=5, learning_rate=0.1, verbose=-1)
    
    def train_models(self, X_train, y_train):
        print(f"\n=== Training {self.task.upper()} Models ===")
        self.initialize_models()
        
        for name, model in self.models.items():
            print(f"\nTraining {name}...")
            model.fit(X_train, y_train)
            print(f"{name} trained successfully!")
    
    def evaluate_regression(self, model_name, model, X_test, y_test):
        y_pred = model.predict(X_test)
        
        mae = mean_absolute_error(y_test, y_pred)
        rmse = np.sqrt(mean_squared_error(y_test, y_pred))
        r2 = r2_score(y_test, y_pred)
        
        self.results[model_name] = {
            'MAE': mae,
            'RMSE': rmse,
            'R2': r2,
            'predictions': y_pred
        }
        
        print(f"\n{model_name} Results:")
        print(f"  MAE:  {mae:.4f}")
        print(f"  RMSE: {rmse:.4f}")
        print(f"  R²:   {r2:.4f}")
        
        return y_pred
    
    def evaluate_classification(self, model_name, model, X_test, y_test):
        y_pred = model.predict(X_test)
        
        accuracy = accuracy_score(y_test, y_pred)
        f1 = f1_score(y_test, y_pred, average='weighted')
        
        self.results[model_name] = {
            'Accuracy': accuracy,
            'F1-Score': f1,
            'predictions': y_pred,
            'confusion_matrix': confusion_matrix(y_test, y_pred)
        }
        
        print(f"\n{model_name} Results:")
        print(f"  Accuracy: {accuracy:.4f}")
        print(f"  F1-Score: {f1:.4f}")
        print("\nClassification Report:")
        print(classification_report(y_test, y_pred, target_names=['Low', 'Medium', 'High']))
        print("\nConfusion Matrix:")
        print(confusion_matrix(y_test, y_pred))
        
        return y_pred
    
    def evaluate_models(self, X_test, y_test):
        print(f"\n=== Evaluating {self.task.upper()} Models ===")
        
        for name, model in self.models.items():
            if self.task == 'regression':
                self.evaluate_regression(name, model, X_test, y_test)
            else:
                self.evaluate_classification(name, model, X_test, y_test)
    
    def get_best_model(self):
        if self.task == 'regression':
            best_model_name = min(self.results, key=lambda x: self.results[x]['RMSE'])
            metric = 'RMSE'
            value = self.results[best_model_name]['RMSE']
        else:
            best_model_name = max(self.results, key=lambda x: self.results[x]['Accuracy'])
            metric = 'Accuracy'
            value = self.results[best_model_name]['Accuracy']
        
        print(f"\n=== Best Model ===")
        print(f"Model: {best_model_name}")
        print(f"{metric}: {value:.4f}")
        
        return best_model_name, self.models[best_model_name]
    
    def save_models(self, output_dir='../models'):
        os.makedirs(output_dir, exist_ok=True)
        
        for name, model in self.models.items():
            filename = f"{output_dir}/{name.replace(' ', '_').lower()}_{self.task}.pkl"
            joblib.dump(model, filename)
            print(f"Saved {name} to {filename}")
        
        results_filename = f"{output_dir}/results_{self.task}.pkl"
        joblib.dump(self.results, results_filename)
        print(f"Saved results to {results_filename}")
