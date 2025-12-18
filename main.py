import sys
import os
sys.path.append('src')

from data_preprocessing import DataPreprocessor
from model_training import ModelTrainer
from feature_analysis import FeatureAnalyzer
from visualizations import Visualizer
import warnings
warnings.filterwarnings('ignore')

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
