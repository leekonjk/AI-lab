import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
try:
    import shap
    SHAP_AVAILABLE = True
except ImportError:
    SHAP_AVAILABLE = False
    print("Warning: SHAP not installed. Skipping SHAP analysis.")
from sklearn.inspection import permutation_importance

class FeatureAnalyzer:
    def __init__(self, model, X_train, X_test, y_train, y_test, feature_names):
        self.model = model
        self.X_train = X_train
        self.X_test = X_test
        self.y_train = y_train
        self.y_test = y_test
        self.feature_names = feature_names
        
    def plot_feature_importance(self, output_dir='../visualizations'):
        print("\n=== Analyzing Feature Importance ===")
        
        if hasattr(self.model, 'feature_importances_'):
            importances = self.model.feature_importances_
            indices = np.argsort(importances)[::-1]
            
            plt.figure(figsize=(12, 8))
            plt.title('Feature Importance (Tree-based Model)', fontsize=16, fontweight='bold')
            plt.bar(range(len(importances)), importances[indices])
            plt.xticks(range(len(importances)), [self.feature_names[i] for i in indices], rotation=90)
            plt.xlabel('Features', fontsize=12)
            plt.ylabel('Importance', fontsize=12)
            plt.tight_layout()
            plt.savefig(f'{output_dir}/feature_importance.png', dpi=300, bbox_inches='tight')
            plt.close()
            
            top_features = pd.DataFrame({
                'Feature': [self.feature_names[i] for i in indices[:10]],
                'Importance': importances[indices[:10]]
            })
            print("\nTop 10 Most Important Features:")
            print(top_features.to_string(index=False))
            
            return top_features
        else:
            print("Model does not have feature_importances_ attribute")
            return None
    
    def analyze_shap_values(self, output_dir='../visualizations', max_samples=100):
        if not SHAP_AVAILABLE:
            print("\n=== SHAP Not Available ===")
            print("Install SHAP with: ./venv/bin/pip install shap")
            return
            
        print("\n=== Analyzing SHAP Values ===")
        
        try:
            X_sample = self.X_test.head(max_samples)
            
            if hasattr(self.model, 'predict_proba'):
                explainer = shap.TreeExplainer(self.model)
            else:
                explainer = shap.Explainer(self.model.predict, X_sample)
            
            shap_values = explainer(X_sample)
            
            plt.figure(figsize=(12, 8))
            shap.summary_plot(shap_values, X_sample, feature_names=self.feature_names, show=False)
            plt.title('SHAP Summary Plot', fontsize=16, fontweight='bold')
            plt.tight_layout()
            plt.savefig(f'{output_dir}/shap_summary.png', dpi=300, bbox_inches='tight')
            plt.close()
            
            plt.figure(figsize=(12, 8))
            shap.summary_plot(shap_values, X_sample, feature_names=self.feature_names, plot_type='bar', show=False)
            plt.title('SHAP Feature Importance', fontsize=16, fontweight='bold')
            plt.tight_layout()
            plt.savefig(f'{output_dir}/shap_importance.png', dpi=300, bbox_inches='tight')
            plt.close()
            
            print("SHAP analysis completed and saved!")
            
        except Exception as e:
            print(f"SHAP analysis failed: {e}")
            print("Continuing without SHAP analysis...")
    
    def plot_permutation_importance(self, output_dir='../visualizations'):
        print("\n=== Calculating Permutation Importance ===")
        
        perm_importance = permutation_importance(
            self.model, self.X_test, self.y_test, 
            n_repeats=10, random_state=42, n_jobs=-1
        )
        
        indices = np.argsort(perm_importance.importances_mean)[::-1]
        
        plt.figure(figsize=(12, 8))
        plt.title('Permutation Feature Importance', fontsize=16, fontweight='bold')
        plt.bar(range(len(perm_importance.importances_mean)), 
                perm_importance.importances_mean[indices],
                yerr=perm_importance.importances_std[indices])
        plt.xticks(range(len(perm_importance.importances_mean)), 
                   [self.feature_names[i] for i in indices], rotation=90)
        plt.xlabel('Features', fontsize=12)
        plt.ylabel('Importance', fontsize=12)
        plt.tight_layout()
        plt.savefig(f'{output_dir}/permutation_importance.png', dpi=300, bbox_inches='tight')
        plt.close()
        
        print("Permutation importance calculated and saved!")
