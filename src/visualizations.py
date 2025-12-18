import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np

class Visualizer:
    def __init__(self, df, output_dir='../visualizations'):
        self.df = df
        self.output_dir = output_dir
        sns.set_style('whitegrid')
        
    def plot_target_distribution(self):
        fig, axes = plt.subplots(1, 2, figsize=(15, 5))
        
        axes[0].hist(self.df['G3'], bins=20, color='skyblue', edgecolor='black')
        axes[0].set_xlabel('Final Grade (G3)', fontsize=12)
        axes[0].set_ylabel('Frequency', fontsize=12)
        axes[0].set_title('Distribution of Final Grades', fontsize=14, fontweight='bold')
        axes[0].grid(True, alpha=0.3)
        
        if 'performance_category' in self.df.columns:
            category_counts = self.df['performance_category'].value_counts().sort_index()
            axes[1].bar(['Low (0-9)', 'Medium (10-14)', 'High (15-20)'], 
                       category_counts.values, color=['#ff6b6b', '#ffd93d', '#6bcf7f'])
            axes[1].set_xlabel('Performance Category', fontsize=12)
            axes[1].set_ylabel('Count', fontsize=12)
            axes[1].set_title('Performance Category Distribution', fontsize=14, fontweight='bold')
            axes[1].grid(True, alpha=0.3, axis='y')
        
        plt.tight_layout()
        plt.savefig(f'{self.output_dir}/target_distribution.png', dpi=300, bbox_inches='tight')
        plt.close()
        print("Target distribution plot saved!")
    
    def plot_correlation_matrix(self):
        numeric_cols = self.df.select_dtypes(include=[np.number]).columns
        corr_matrix = self.df[numeric_cols].corr()
        
        plt.figure(figsize=(16, 14))
        sns.heatmap(corr_matrix, annot=False, cmap='coolwarm', center=0, 
                   square=True, linewidths=0.5, cbar_kws={"shrink": 0.8})
        plt.title('Feature Correlation Matrix', fontsize=16, fontweight='bold', pad=20)
        plt.tight_layout()
        plt.savefig(f'{self.output_dir}/correlation_matrix.png', dpi=300, bbox_inches='tight')
        plt.close()
        print("Correlation matrix saved!")
        
        target_corr = corr_matrix['G3'].sort_values(ascending=False)
        print("\nTop 10 Features Correlated with Final Grade:")
        print(target_corr.head(11)[1:])
    
    def plot_model_comparison(self, results, task='regression'):
        fig, axes = plt.subplots(1, 2 if task == 'regression' else 2, figsize=(15, 5))
        
        model_names = list(results.keys())
        
        if task == 'regression':
            mae_values = [results[m]['MAE'] for m in model_names]
            rmse_values = [results[m]['RMSE'] for m in model_names]
            
            axes[0].bar(model_names, mae_values, color='steelblue')
            axes[0].set_ylabel('MAE', fontsize=12)
            axes[0].set_title('Mean Absolute Error Comparison', fontsize=14, fontweight='bold')
            axes[0].tick_params(axis='x', rotation=45)
            axes[0].grid(True, alpha=0.3, axis='y')
            
            axes[1].bar(model_names, rmse_values, color='coral')
            axes[1].set_ylabel('RMSE', fontsize=12)
            axes[1].set_title('Root Mean Squared Error Comparison', fontsize=14, fontweight='bold')
            axes[1].tick_params(axis='x', rotation=45)
            axes[1].grid(True, alpha=0.3, axis='y')
        else:
            accuracy_values = [results[m]['Accuracy'] for m in model_names]
            f1_values = [results[m]['F1-Score'] for m in model_names]
            
            axes[0].bar(model_names, accuracy_values, color='mediumseagreen')
            axes[0].set_ylabel('Accuracy', fontsize=12)
            axes[0].set_title('Accuracy Comparison', fontsize=14, fontweight='bold')
            axes[0].tick_params(axis='x', rotation=45)
            axes[0].set_ylim([0, 1])
            axes[0].grid(True, alpha=0.3, axis='y')
            
            axes[1].bar(model_names, f1_values, color='mediumpurple')
            axes[1].set_ylabel('F1-Score', fontsize=12)
            axes[1].set_title('F1-Score Comparison', fontsize=14, fontweight='bold')
            axes[1].tick_params(axis='x', rotation=45)
            axes[1].set_ylim([0, 1])
            axes[1].grid(True, alpha=0.3, axis='y')
        
        plt.tight_layout()
        plt.savefig(f'{self.output_dir}/model_comparison_{task}.png', dpi=300, bbox_inches='tight')
        plt.close()
        print(f"Model comparison plot saved for {task}!")
    
    def plot_predictions_vs_actual(self, y_test, y_pred, model_name):
        plt.figure(figsize=(10, 8))
        plt.scatter(y_test, y_pred, alpha=0.6, color='steelblue', edgecolors='black', s=50)
        
        min_val = min(y_test.min(), y_pred.min())
        max_val = max(y_test.max(), y_pred.max())
        plt.plot([min_val, max_val], [min_val, max_val], 'r--', lw=2, label='Perfect Prediction')
        
        plt.xlabel('Actual Grades', fontsize=12)
        plt.ylabel('Predicted Grades', fontsize=12)
        plt.title(f'Predictions vs Actual - {model_name}', fontsize=14, fontweight='bold')
        plt.legend(fontsize=10)
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.savefig(f'{self.output_dir}/predictions_vs_actual_{model_name.replace(" ", "_").lower()}.png', 
                   dpi=300, bbox_inches='tight')
        plt.close()
        print(f"Predictions vs actual plot saved for {model_name}!")
    
    def plot_confusion_matrix(self, cm, model_name):
        plt.figure(figsize=(8, 6))
        sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', 
                   xticklabels=['Low', 'Medium', 'High'],
                   yticklabels=['Low', 'Medium', 'High'],
                   cbar_kws={'label': 'Count'})
        plt.xlabel('Predicted', fontsize=12)
        plt.ylabel('Actual', fontsize=12)
        plt.title(f'Confusion Matrix - {model_name}', fontsize=14, fontweight='bold')
        plt.tight_layout()
        plt.savefig(f'{self.output_dir}/confusion_matrix_{model_name.replace(" ", "_").lower()}.png', 
                   dpi=300, bbox_inches='tight')
        plt.close()
        print(f"Confusion matrix saved for {model_name}!")
