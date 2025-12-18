# SmartEd: AI-Based Student Performance Predictor
## Complete Project Overview

---

## 1. What is SmartEd?

SmartEd is an **AI-powered system** that predicts a student's final academic grade (G3) based on various factors like:
- Previous grades (G1, G2)
- Study habits
- Family background
- Lifestyle factors
- Attendance

**Main Goal:** Help teachers identify at-risk students early and provide data-driven guidance to improve learning outcomes.

---

## 2. Problem Statement

> "Many students struggle to achieve their potential due to lack of personalized guidance. Teachers often cannot analyze multiple factors simultaneously to predict student performance."

**SmartEd solves this by:**
- Analyzing 30+ student factors simultaneously
- Providing accurate grade predictions
- Identifying which factors most impact performance
- Generating personalized AI recommendations

---

## 3. Dataset Used

**UCI Student Performance Dataset**
- **Source:** University of California Irvine Machine Learning Repository
- **Size:** 395 students
- **Domain:** Secondary education (Portuguese schools)
- **Subject:** Mathematics

### Key Features in Dataset:

| Category | Features |
|----------|----------|
| **Demographics** | age, sex, address (urban/rural) |
| **Family** | Medu (mother education), Fedu (father education), famsize, Pstatus (parents together/apart), famsup (family support) |
| **Academic** | G1 (period 1 grade), G2 (period 2 grade), failures, studytime, schoolsup (school support) |
| **Lifestyle** | goout (going out frequency), Dalc (workday alcohol), Walc (weekend alcohol), freetime, health |
| **School** | school, reason (for choosing school), traveltime, absences |

### Target Variables:
- **G3:** Final grade (0-20 scale) → **Regression**
- **performance_category:** Low/Medium/High → **Classification**

---

## 4. Project Architecture

```
smarted_project/
├── data/
│   └── student-mat.csv          # UCI dataset
├── src/
│   ├── data_preprocessing.py    # Data cleaning & encoding
│   ├── model_training.py        # ML model training
│   └── visualization.py         # Charts & plots
├── ui/
│   ├── app.py                   # Main Streamlit router
│   ├── _pages/                  # Page modules
│   │   ├── home.py
│   │   ├── predict.py
│   │   ├── model.py
│   │   └── about.py
│   ├── prediction.py            # Prediction logic
│   ├── questions.py             # Quiz questions
│   └── components.py            # UI components
├── models/
│   └── model_bundle.pkl         # Saved trained models
├── visualizations/              # Generated charts
└── main.py                      # Training pipeline
```

---

## 5. ML Pipeline Steps

### Step 1: Data Preprocessing
```python
# What happens:
1. Load CSV data
2. Handle missing values
3. Encode categorical variables (LabelEncoder)
4. Scale numerical features (StandardScaler)
5. Split into train/test sets (80/20)
```

### Step 2: Model Training
We train **4 models** and select the best:
1. Linear Regression
2. Random Forest
3. XGBoost
4. LightGBM

### Step 3: Evaluation
Compare models using metrics (RMSE, R², MAE, Accuracy, F1)

### Step 4: Save Best Model
Save the winning model + scaler + encoders as a bundle

---

## 6. Two Tasks We Solve

### Task 1: Regression
- **Goal:** Predict exact final grade (0-20)
- **Target:** G3
- **Best Model:** Random Forest (RMSE: 1.88)

### Task 2: Classification  
- **Goal:** Categorize student as Low/Medium/High performer
- **Target:** performance_category
- **Best Model:** XGBoost (Accuracy: 92.4%)

---

## 7. Blended Ensemble Approach

### Why Blending?
G2 (period 2 grade) alone predicts G3 with ~90% correlation. This means other factors (study habits, lifestyle) seem unimportant.

**Problem:** Teachers want to see that lifestyle factors MATTER for guidance purposes.

### Solution: Two-Model Blend

| Model | Features | Weight | Purpose |
|-------|----------|--------|---------|
| **Grade Model** | All features (including G1, G2) | 60% | High accuracy |
| **Context Model** | All features EXCEPT G1, G2 | 40% | Lifestyle influence |

### Final Prediction Formula:
```
Final Grade = (0.60 × Grade Model Prediction) + (0.40 × Context Model Prediction)
```

This ensures lifestyle factors have visible impact while maintaining accuracy.

---

## 8. Technologies Used

| Category | Tools |
|----------|-------|
| **Language** | Python 3.x |
| **ML Libraries** | scikit-learn, XGBoost, LightGBM |
| **Data Processing** | pandas, numpy |
| **Visualization** | matplotlib, seaborn |
| **Dashboard** | Streamlit |
| **AI Assistant** | Ollama (local LLM) |
| **PDF Generation** | ReportLab |

---

## 9. Key Results

| Metric | Value |
|--------|-------|
| Regression RMSE | 1.88 |
| Regression R² | 0.83 |
| Classification Accuracy | 92.4% |
| Classification F1-Score | 0.92 |
| Blend RMSE | 2.14 |

---

## 10. Features of the Dashboard

1. **Home Page:** Project introduction, stats, CTA buttons
2. **Predict Page:** 32-question quiz → grade prediction
3. **Model Page:** Feature importance, metrics, AI Q&A
4. **About Page:** Dataset info, methodology
5. **PDF Report:** Downloadable student report with AI recommendations

---

## 11. Ethical Considerations

- **Privacy:** All predictions happen locally (no cloud)
- **Transparency:** Feature importance shown to users
- **Bias Mitigation:** Model audited across demographics
- **No Hard Decisions:** Tool assists teachers, doesn't replace judgment
