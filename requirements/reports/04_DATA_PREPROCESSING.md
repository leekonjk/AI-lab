# Data Preprocessing in SmartEd
## Step-by-Step Explanation

---

## Why Preprocessing is Important

Raw data is messy. ML models need clean, numerical data:
- Text → Numbers
- Different scales → Normalized
- Missing values → Handled

---

## Step 1: Loading Data

```python
import pandas as pd

data = pd.read_csv('data/student-mat.csv', delimiter=';')
```

**Dataset Info:**
- 395 rows (students)
- 33 columns (features)
- Delimiter: semicolon (;)

---

## Step 2: Understanding Features

### Numerical Features (17):
| Feature | Description | Range |
|---------|-------------|-------|
| age | Student age | 15-22 |
| Medu | Mother's education | 0-4 |
| Fedu | Father's education | 0-4 |
| traveltime | Home to school time | 1-4 |
| studytime | Weekly study hours | 1-4 |
| failures | Past class failures | 0-4 |
| famrel | Family relationship | 1-5 |
| freetime | Free time after school | 1-5 |
| goout | Going out with friends | 1-5 |
| Dalc | Workday alcohol | 1-5 |
| Walc | Weekend alcohol | 1-5 |
| health | Health status | 1-5 |
| absences | School absences | 0-93 |
| G1 | Period 1 grade | 0-20 |
| G2 | Period 2 grade | 0-20 |
| G3 | Final grade (TARGET) | 0-20 |

### Categorical Features (16):
| Feature | Values |
|---------|--------|
| school | GP, MS |
| sex | F, M |
| address | U (urban), R (rural) |
| famsize | LE3 (≤3), GT3 (>3) |
| Pstatus | T (together), A (apart) |
| Mjob | teacher, health, services, at_home, other |
| Fjob | teacher, health, services, at_home, other |
| reason | home, reputation, course, other |
| guardian | mother, father, other |
| schoolsup | yes, no |
| famsup | yes, no |
| paid | yes, no |
| activities | yes, no |
| nursery | yes, no |
| higher | yes, no |
| internet | yes, no |
| romantic | yes, no |

---

## Step 3: Label Encoding

**Problem:** ML models need numbers, not text.

**Solution:** Convert categories to numbers using LabelEncoder.

```python
from sklearn.preprocessing import LabelEncoder

label_encoders = {}
for column in categorical_columns:
    le = LabelEncoder()
    data[column] = le.fit_transform(data[column])
    label_encoders[column] = le
```

**Example:**
```
sex: F → 0, M → 1
school: GP → 0, MS → 1
famsup: no → 0, yes → 1
Mjob: at_home → 0, health → 1, other → 2, services → 3, teacher → 4
```

**Why save encoders?**
- Need same mapping during prediction
- User selects "yes" → must convert to same number used in training

---

## Step 4: Creating Target Variable

### For Classification:
```python
def categorize_grade(grade):
    if grade < 10:
        return 'Low'      # Failing
    elif grade < 14:
        return 'Medium'   # Average
    else:
        return 'High'     # Good

data['performance_category'] = data['G3'].apply(categorize_grade)
```

**Distribution:**
- Low (0-9): ~35%
- Medium (10-13): ~40%
- High (14-20): ~25%

---

## Step 5: Train-Test Split

```python
from sklearn.model_selection import train_test_split

X = data.drop(['G3', 'performance_category'], axis=1)
y = data['G3']  # For regression

X_train, X_test, y_train, y_test = train_test_split(
    X, y, 
    test_size=0.2,      # 20% for testing
    random_state=42     # Reproducibility
)
```

**Result:**
- Training: 316 students (80%)
- Testing: 79 students (20%)

**Why split?**
- Train on 80%, test on unseen 20%
- Prevents overfitting evaluation
- Simulates real-world performance

---

## Step 6: Feature Scaling

**Problem:** Features have different scales.
- age: 15-22
- absences: 0-93
- G2: 0-20

**Solution:** StandardScaler normalizes all features.

```python
from sklearn.preprocessing import StandardScaler

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)
```

**Formula:**
```
z = (x - μ) / σ

Where:
- x = original value
- μ = mean of feature
- σ = standard deviation
```

**Example:**
```
absences = 10
mean = 5.7, std = 8.0
scaled = (10 - 5.7) / 8.0 = 0.54
```

**After scaling:**
- All features have mean ≈ 0
- All features have std ≈ 1
- No feature dominates due to scale

**Important:**
- `fit_transform` on training data (learns μ, σ)
- `transform` only on test data (uses same μ, σ)
- Never fit on test data! (data leakage)

---

## Step 7: Saving Preprocessors

```python
import joblib

model_bundle = {
    'scaler': scaler,
    'label_encoders': label_encoders,
    'feature_names': list(X.columns),
    ...
}
joblib.dump(model_bundle, 'models/model_bundle.pkl')
```

**Why save?**
- Same preprocessing during prediction
- Ensures consistency between training and inference
- User inputs → same encoding → same scaling → prediction

---

## COMPLETE PREPROCESSING PIPELINE

```
Raw Data
    ↓
Load CSV (pandas)
    ↓
Label Encode Categoricals
    ↓
Create Target Variable (performance_category)
    ↓
Split Features (X) and Target (y)
    ↓
Train-Test Split (80/20)
    ↓
Scale Features (StandardScaler)
    ↓
Ready for Model Training!
```

---

## COMMON VIVA QUESTIONS

**Q: Why do we need Label Encoding?**
> ML algorithms work with numbers. "yes/no" or "male/female" must be converted to 0/1.

**Q: What's the difference between fit_transform and transform?**
> - `fit_transform`: Learns parameters (mean, std) AND transforms data. Use on training set.
> - `transform`: Uses already-learned parameters. Use on test set and new predictions.

**Q: Why 80/20 split?**
> 80% gives enough data to learn patterns. 20% is enough to reliably evaluate. Standard practice in ML.

**Q: What is data leakage?**
> When information from test set "leaks" into training. Example: fitting scaler on entire dataset before splitting. This gives unrealistic performance metrics.

**Q: Why scale features?**
> Many algorithms (especially gradient-based) work better when features are on similar scales. Prevents features with large values from dominating.
