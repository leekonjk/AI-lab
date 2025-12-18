# SmartEd Code Walkthrough
## Key Files and Their Functions

---

## 1. main.py - Training Pipeline

**Location:** `/smarted_project/main.py`

**Purpose:** Orchestrates the entire ML pipeline.

### Key Steps:
```python
def main():
    # STEP 1: Load and preprocess data
    preprocessor = DataPreprocessor(data_path)
    X_train, X_test, y_train, y_test = preprocessor.preprocess_pipeline(task='regression')
    
    # STEP 2A: Train regression models (with G1, G2)
    regression_trainer = ModelTrainer(task='regression')
    regression_trainer.train_models(X_train, y_train)
    regression_trainer.evaluate_models(X_test, y_test)
    best_reg_name, best_reg_model = regression_trainer.get_best_model()
    
    # STEP 2B: Train context model (without G1, G2)
    X_ctx = data.drop(['G1', 'G2'], axis=1)
    context_trainer = ModelTrainer(task='regression')
    context_trainer.train_models(X_train_ctx, y_train)
    best_ctx_name, best_ctx_model = context_trainer.get_best_model()
    
    # STEP 2C: Auto-tune blend weights
    for w in range(0, 0.60):
        blended = w * grade_pred + (1-w) * context_pred
        if rmse < best_rmse:
            best_weight = w
    
    # STEP 3: Train classification models
    classification_trainer = ModelTrainer(task='classification')
    classification_trainer.train_models(X_train, y_train_cat)
    
    # STEP 4: Save model bundle
    model_bundle = {
        'regression_model': best_reg_model,
        'context_regression_model': best_ctx_model,
        'classification_model': best_clf_model,
        'scaler': scaler,
        'label_encoders': encoders,
        'blend': {'grade_weight': 0.60, 'context_weight': 0.40}
    }
    joblib.dump(model_bundle, 'models/model_bundle.pkl')
```

---

## 2. src/data_preprocessing.py

**Purpose:** Clean and prepare data for training.

### Key Class: DataPreprocessor
```python
class DataPreprocessor:
    def __init__(self, data_path):
        self.df = pd.read_csv(data_path, delimiter=';')
        self.label_encoders = {}
        self.scaler = StandardScaler()
    
    def encode_categoricals(self):
        """Convert text to numbers using LabelEncoder"""
        for col in categorical_columns:
            le = LabelEncoder()
            self.df[col] = le.fit_transform(self.df[col])
            self.label_encoders[col] = le
    
    def create_performance_category(self):
        """Create Low/Medium/High from G3"""
        self.df['performance_category'] = self.df['G3'].apply(
            lambda x: 'Low' if x < 10 else ('Medium' if x < 14 else 'High')
        )
    
    def preprocess_pipeline(self, task='regression'):
        """Full preprocessing: encode → split → scale"""
        self.encode_categoricals()
        self.create_performance_category()
        
        X = self.df.drop(['G3', 'performance_category'], axis=1)
        y = self.df['G3'] if task == 'regression' else self.df['performance_category']
        
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)
        
        X_train = self.scaler.fit_transform(X_train)
        X_test = self.scaler.transform(X_test)
        
        return X_train, X_test, y_train, y_test
```

---

## 3. src/model_training.py

**Purpose:** Train and evaluate ML models.

### Key Class: ModelTrainer
```python
class ModelTrainer:
    def __init__(self, task='regression'):
        self.task = task
        self.models = {}
        self.results = {}
    
    def initialize_models(self):
        if self.task == 'regression':
            self.models = {
                'Linear Regression': LinearRegression(),
                'Random Forest': RandomForestRegressor(n_estimators=100),
                'XGBoost': XGBRegressor(n_estimators=100),
                'LightGBM': LGBMRegressor(n_estimators=100)
            }
        else:  # classification
            self.models = {
                'Logistic Regression': LogisticRegression(),
                'Random Forest': RandomForestClassifier(n_estimators=100),
                'XGBoost': XGBClassifier(n_estimators=100),
                'LightGBM': LGBMClassifier(n_estimators=100)
            }
    
    def train_models(self, X_train, y_train):
        for name, model in self.models.items():
            model.fit(X_train, y_train)
    
    def evaluate_models(self, X_test, y_test):
        for name, model in self.models.items():
            y_pred = model.predict(X_test)
            if self.task == 'regression':
                self.results[name] = {
                    'RMSE': np.sqrt(mean_squared_error(y_test, y_pred)),
                    'MAE': mean_absolute_error(y_test, y_pred),
                    'R2': r2_score(y_test, y_pred)
                }
            else:
                self.results[name] = {
                    'Accuracy': accuracy_score(y_test, y_pred),
                    'F1-Score': f1_score(y_test, y_pred, average='weighted')
                }
    
    def get_best_model(self):
        if self.task == 'regression':
            best = min(self.results, key=lambda x: self.results[x]['RMSE'])
        else:
            best = max(self.results, key=lambda x: self.results[x]['Accuracy'])
        return best, self.models[best]
```

---

## 4. ui/prediction.py

**Purpose:** Load model and make predictions in the app.

### Key Functions:
```python
@st.cache_resource
def load_model():
    """Load saved model bundle (cached for performance)"""
    return joblib.load('models/model_bundle.pkl')

def predict_grade(model_bundle, answers):
    """Predict final grade from user answers"""
    
    # 1. Convert categorical answers using saved encoders
    for col, encoder in model_bundle['label_encoders'].items():
        if col in answers:
            answers[col] = encoder.transform([answers[col]])[0]
    
    # 2. Clamp numeric values to valid ranges
    answers['age'] = np.clip(answers['age'], 15, 22)
    answers['absences'] = np.clip(answers['absences'], 0, 93)
    
    # 3. Create feature dataframe
    df = pd.DataFrame([answers])
    
    # 4. Scale features
    df_scaled = model_bundle['scaler'].transform(df)
    
    # 5. Get predictions from both models
    grade_pred = model_bundle['regression_model'].predict(df_scaled)
    
    df_ctx = df.drop(['G1', 'G2'], axis=1)
    df_ctx_scaled = model_bundle['context_scaler'].transform(df_ctx)
    context_pred = model_bundle['context_regression_model'].predict(df_ctx_scaled)
    
    # 6. Blend predictions
    w_grade = model_bundle['blend']['grade_weight']  # 0.60
    w_ctx = model_bundle['blend']['context_weight']  # 0.40
    
    final = (w_grade * grade_pred) + (w_ctx * context_pred)
    
    # 7. Clip to valid range
    return np.clip(final, 0, 20)[0]
```

---

## 5. ui/app.py

**Purpose:** Main Streamlit application router.

```python
def init_session_state():
    """Initialize session variables"""
    defaults = {
        'page': 'home',
        'student_name': '',
        'answers': get_default_answers(),
        'quiz_step': 0,
    }
    for key, val in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = val

def main():
    """Route to appropriate page"""
    apply_styles()
    init_session_state()
    
    if st.session_state.page == 'home':
        render_home_page()
    elif st.session_state.page == 'predict':
        render_prediction_page()
    elif st.session_state.page == 'model':
        render_model_page()
    elif st.session_state.page == 'about':
        render_about_page()
```

---

## 6. ui/questions.py

**Purpose:** Define all quiz questions.

```python
QUESTIONS = [
    {
        "id": "age",
        "q": "What is your age?",
        "type": "number",
        "min": 15,
        "max": 22,
        "default": 17
    },
    {
        "id": "sex",
        "q": "What is your gender?",
        "type": "choice",
        "opts": [
            {"e": "👩", "t": "Female", "v": "F"},
            {"e": "👨", "t": "Male", "v": "M"}
        ]
    },
    # ... 32 questions total
]

def get_default_answers():
    """Return dictionary of default values for all questions"""
    return {q['id']: q.get('default', q['opts'][0]['v']) for q in QUESTIONS}
```

---

## 7. File Flow Summary

```
User opens app
       ↓
ui/app.py → init_session_state()
       ↓
User clicks "Predict"
       ↓
ui/_pages/predict.py → render_quiz_section()
       ↓
User answers 32 questions from ui/questions.py
       ↓
ui/prediction.py → load_model() → predict_grade()
       ↓
Result displayed + AI suggestions
       ↓
ui/pdf_report.py → generate_pdf_report() (optional)
```

---

## Important Design Patterns

### 1. Caching
```python
@st.cache_resource  # Streamlit decorator
def load_model():
    return joblib.load('models/model_bundle.pkl')
```
Model loads once, reused across requests.

### 2. Model Bundle
Single file contains everything needed for inference:
- Models, scalers, encoders, feature names, blend weights

### 3. Separation of Concerns
- `src/` = ML logic (training, preprocessing)
- `ui/` = Web interface (pages, components)
- `models/` = Saved artifacts
- `visualizations/` = Charts
