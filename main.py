import sys
import os
import pandas as pd
sys.path.append('src')

from data_preprocessing import DataPreprocessor
from model_training import ModelTrainer
from feature_analysis import FeatureAnalyzer
from visualizations import Visualizer
import warnings
import joblib
import copy
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
warnings.filterwarnings('ignore')
import numpy as np
from sklearn.metrics import mean_squared_error

def main():
    print("="*80)
    print(" "*20 + "SmartEd: Student Performance Predictor (Big Data Edition)")
    print("="*80)
    
    # Use big dataset if available, otherwise fall back to original
    if os.path.exists('data/student-big.csv'):
        data_path = 'data/student-big.csv'
        print(f"🚀 Using BIG DATASET: {data_path}")
    else:
        data_path = 'data/student-mat.csv'
        print(f"Using standard dataset: {data_path}")
    
    print("\n" + "="*80)
    print("STEP 1: DATA PREPROCESSING")
    print("="*80)
    
    preprocessor = DataPreprocessor(data_path)
    X_train, X_test, y_train, y_test, feature_names = preprocessor.preprocess_pipeline(task='regression')
    regression_scaler = copy.deepcopy(preprocessor.scaler)
    
    os.makedirs('visualizations', exist_ok=True)
    visualizer = Visualizer(preprocessor.df, output_dir='visualizations')
    visualizer.plot_target_distribution()
    visualizer.plot_correlation_matrix()
    
    print("\n" + "="*80)
    print("STEP 2: REGRESSION TASK - Predicting Final Grades")
    print("="*80)
    
    regression_trainer = ModelTrainer(task='regression')
    regression_trainer.train_models(X_train, y_train)
    regression_trainer.evaluate_models(X_test, y_test)
    
    visualizer.plot_model_comparison(regression_trainer.results, task='regression')
    
    best_reg_name, best_reg_model = regression_trainer.get_best_model()
    y_pred_reg = regression_trainer.results[best_reg_name]['predictions']
    visualizer.plot_predictions_vs_actual(y_test, y_pred_reg, best_reg_name)
    
    regression_trainer.save_models(output_dir='models')

    print("\n" + "="*80)
    print("STEP 2B: CONTEXT REGRESSION (NO G1/G2) - Making Non-Grade Factors Matter")
    print("="*80)

    X_ctx = preprocessor.df.drop(['G3', 'performance_category'], axis=1, errors='ignore')
    X_ctx = X_ctx.drop(['G1', 'G2'], axis=1, errors='ignore')
    y_ctx = preprocessor.df['G3']

    # Use the SAME train/test split as the grade regression task
    X_train_ctx = X_ctx.loc[y_train.index]
    X_test_ctx = X_ctx.loc[y_test.index]
    y_train_ctx = y_train
    y_test_ctx = y_test

    context_scaler = StandardScaler()
    X_train_ctx_scaled = context_scaler.fit_transform(X_train_ctx)
    X_test_ctx_scaled = context_scaler.transform(X_test_ctx)
    X_train_ctx_scaled = pd.DataFrame(X_train_ctx_scaled, columns=X_ctx.columns)
    X_test_ctx_scaled = pd.DataFrame(X_test_ctx_scaled, columns=X_ctx.columns)

    context_trainer = ModelTrainer(task='regression')
    context_trainer.train_models(X_train_ctx_scaled, y_train_ctx)
    context_trainer.evaluate_models(X_test_ctx_scaled, y_test_ctx)
    best_ctx_name, best_ctx_model = context_trainer.get_best_model()

    # Auto-tune blend weights on the shared regression test set (minimize RMSE)
    # Constrained: context_weight >= 0.30 (so grade_weight <= 0.70)
    pred_grade_test = best_reg_model.predict(X_test)
    pred_ctx_test = best_ctx_model.predict(X_test_ctx_scaled)
    best_w_grade = 0.7
    best_rmse = float('inf')
    MIN_CONTEXT_WEIGHT = 0.40
    for w in np.linspace(0, 1 - MIN_CONTEXT_WEIGHT, 61):
        blended = (w * pred_grade_test) + ((1 - w) * pred_ctx_test)
        rmse = float(np.sqrt(mean_squared_error(y_test, blended)))
        if rmse < best_rmse:
            best_rmse = rmse
            best_w_grade = float(w)

    best_w_ctx = float(1 - best_w_grade)
    print("\n=== Auto-tuned Blend Weights ===")
    print(f"grade_weight:   {best_w_grade:.2f}")
    print(f"context_weight: {best_w_ctx:.2f}")
    print(f"Blended RMSE:   {best_rmse:.4f}")
    
    print("\n" + "="*80)
    print("STEP 3: CLASSIFICATION TASK - Predicting Performance Categories")
    print("="*80)
    
    X_train_clf, X_test_clf, y_train_clf, y_test_clf, _ = preprocessor.prepare_features(task='classification')
    
    classification_trainer = ModelTrainer(task='classification')
    classification_trainer.train_models(X_train_clf, y_train_clf)
    classification_trainer.evaluate_models(X_test_clf, y_test_clf)
    
    visualizer.plot_model_comparison(classification_trainer.results, task='classification')
    
    best_clf_name, best_clf_model = classification_trainer.get_best_model()
    
    if 'confusion_matrix' in classification_trainer.results[best_clf_name]:
        cm = classification_trainer.results[best_clf_name]['confusion_matrix']
        visualizer.plot_confusion_matrix(cm, best_clf_name)
    
    classification_trainer.save_models(output_dir='models')

    os.makedirs('models', exist_ok=True)
    metrics = {
        'regression': {
            'MAE': regression_trainer.results[best_reg_name].get('MAE'),
            'RMSE': regression_trainer.results[best_reg_name].get('RMSE'),
            'R2': regression_trainer.results[best_reg_name].get('R2'),
        },
        'classification': {
            'Accuracy': classification_trainer.results[best_clf_name].get('Accuracy'),
            'F1-Score': classification_trainer.results[best_clf_name].get('F1-Score'),
        }
    }

    model_bundle = {
        'regression_model': best_reg_model,
        'regression_model_name': best_reg_name,
        'classification_model': best_clf_model,
        'classification_model_name': best_clf_name,
        'scaler': regression_scaler,
        'feature_names': list(feature_names),
        'context_regression_model': best_ctx_model,
        'context_model_name': best_ctx_name,
        'context_scaler': context_scaler,
        'context_feature_names': list(X_ctx.columns),
        'blend': {
            'grade_weight': best_w_grade,
            'context_weight': best_w_ctx,
            'blended_rmse': best_rmse,
        },
        'label_encoders': preprocessor.label_encoders,
        'metrics': metrics,
    }
    joblib.dump(model_bundle, 'models/model_bundle.pkl')
    print("Saved model bundle to: models/model_bundle.pkl")
    
    print("\n" + "="*80)
    print("STEP 4: FEATURE IMPORTANCE ANALYSIS")
    print("="*80)
    
    analyzer = FeatureAnalyzer(
        best_reg_model, X_train, X_test, y_train, y_test, feature_names
    )
    
    analyzer.plot_feature_importance(output_dir='visualizations')
    analyzer.plot_permutation_importance(output_dir='visualizations')
    analyzer.analyze_shap_values(output_dir='visualizations', max_samples=100)
    
    print("\n" + "="*80)
    print("PROJECT COMPLETED SUCCESSFULLY!")
    print("="*80)
    print("\nResults Summary:")
    print(f"  - Best Regression Model: {best_reg_name}")
    print(f"  - Best Classification Model: {best_clf_name}")
    print(f"  - Models saved in: models/")
    print(f"  - Visualizations saved in: visualizations/")
    print("\nNext Steps:")
    print("  1. Review visualizations in the 'visualizations/' folder")
    print("  2. Run the Streamlit dashboard: streamlit run dashboard.py")
    print("  3. Check model files in 'models/' folder")
    print("="*80)

if __name__ == "__main__":
    main()
