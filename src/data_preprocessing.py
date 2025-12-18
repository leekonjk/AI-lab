import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.model_selection import train_test_split

class DataPreprocessor:
    def __init__(self, data_path):
        self.data_path = data_path
        self.label_encoders = {}
        self.scaler = StandardScaler()
        
    def load_data(self):
        self.df = pd.read_csv(self.data_path, sep=';')
        print(f"Dataset loaded: {self.df.shape[0]} rows, {self.df.shape[1]} columns")
        return self.df
    
    def explore_data(self):
        print("\n=== Data Info ===")
        print(self.df.info())
        print("\n=== Statistical Summary ===")
        print(self.df.describe())
        print("\n=== Missing Values ===")
        print(self.df.isnull().sum())
        print("\n=== Target Distribution (G3) ===")
        print(self.df['G3'].value_counts().sort_index())
        
    def clean_data(self):
        print("\n=== Cleaning Data ===")
        initial_rows = len(self.df)
        self.df = self.df.dropna()
        print(f"Removed {initial_rows - len(self.df)} rows with missing values")
        
        self.df = self.df[self.df['G3'] >= 0]
        print(f"Final dataset: {len(self.df)} rows")
        
    def encode_categorical(self):
        print("\n=== Encoding Categorical Variables ===")
        categorical_cols = self.df.select_dtypes(include=['object']).columns
        
        for col in categorical_cols:
            le = LabelEncoder()
            self.df[col] = le.fit_transform(self.df[col])
            self.label_encoders[col] = le
            print(f"Encoded {col}: {len(le.classes_)} categories")
    
    def create_performance_category(self):
        print("\n=== Creating Performance Categories ===")
        def categorize_performance(grade):
            if grade >= 15:
                return 2
            elif grade >= 10:
                return 1
            else:
                return 0
        
        self.df['performance_category'] = self.df['G3'].apply(categorize_performance)
        print("Categories: 0=Low (0-9), 1=Medium (10-14), 2=High (15-20)")
        print(self.df['performance_category'].value_counts().sort_index())
        
    def prepare_features(self, task='regression'):
        print(f"\n=== Preparing Features for {task.upper()} ===")
        
        if task == 'regression':
            X = self.df.drop(['G3', 'performance_category'], axis=1, errors='ignore')
            y = self.df['G3']
        else:
            X = self.df.drop(['G3', 'performance_category'], axis=1, errors='ignore')
            y = self.df['performance_category']
        
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42, stratify=y if task=='classification' else None
        )
        
        X_train_scaled = self.scaler.fit_transform(X_train)
        X_test_scaled = self.scaler.transform(X_test)
        
        X_train_scaled = pd.DataFrame(X_train_scaled, columns=X.columns)
        X_test_scaled = pd.DataFrame(X_test_scaled, columns=X.columns)
        
        print(f"Training set: {X_train_scaled.shape}")
        print(f"Test set: {X_test_scaled.shape}")
        
        return X_train_scaled, X_test_scaled, y_train, y_test, X.columns
    
    def preprocess_pipeline(self, task='regression'):
        self.load_data()
        self.explore_data()
        self.clean_data()
        self.encode_categorical()
        self.create_performance_category()
        return self.prepare_features(task)
