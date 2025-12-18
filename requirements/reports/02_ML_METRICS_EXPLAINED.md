# Machine Learning Metrics Explained
## For SmartEd Project Viva

---

## REGRESSION METRICS
*Used when predicting continuous values (like grades 0-20)*

---

### 1. RMSE (Root Mean Squared Error)

**What it is:** Average prediction error in the same units as the target.

**Formula:**
```
RMSE = √(Σ(actual - predicted)² / n)
```

**Example:**
- Actual grades: [15, 12, 18]
- Predicted grades: [14, 13, 17]
- Errors: [1, -1, 1]
- Squared errors: [1, 1, 1]
- Mean: 1
- RMSE = √1 = **1.0**

**Interpretation:**
- RMSE = 1.88 means predictions are off by ~1.88 points on average
- **Lower is better**
- On a 0-20 scale, 1.88 is quite good (~9% error)

**Why we use it:**
- Penalizes large errors more than small ones
- Same units as the grade (easy to understand)

---

### 2. MAE (Mean Absolute Error)

**What it is:** Average absolute difference between actual and predicted.

**Formula:**
```
MAE = Σ|actual - predicted| / n
```

**Example:**
- Errors: [1, -1, 1]
- Absolute errors: [1, 1, 1]
- MAE = 3/3 = **1.0**

**Interpretation:**
- MAE = 1.13 means predictions are off by ~1.13 points on average
- **Lower is better**
- Doesn't penalize large errors as heavily as RMSE

**MAE vs RMSE:**
- If MAE ≈ RMSE → errors are consistent
- If RMSE >> MAE → some predictions have large errors

---

### 3. R² (R-Squared / Coefficient of Determination)

**What it is:** How much variance in the target is explained by the model.

**Formula:**
```
R² = 1 - (SS_res / SS_tot)

Where:
SS_res = Σ(actual - predicted)²  (residual sum of squares)
SS_tot = Σ(actual - mean)²       (total sum of squares)
```

**Interpretation:**
- R² = 0.83 means the model explains **83%** of the variance in grades
- R² = 1.0 → Perfect prediction
- R² = 0.0 → Model is no better than predicting the mean
- R² < 0 → Model is worse than just using the mean

**Our Result:** R² = 0.83 (very good!)

---

## CLASSIFICATION METRICS
*Used when predicting categories (Low/Medium/High)*

---

### 4. Accuracy

**What it is:** Percentage of correct predictions.

**Formula:**
```
Accuracy = (Correct Predictions) / (Total Predictions)
```

**Example:**
- 79 students in test set
- 73 correctly classified
- Accuracy = 73/79 = **92.4%**

**Interpretation:**
- 92.4% accuracy means we correctly classify ~92 out of 100 students
- **Higher is better**

**Limitation:** Can be misleading with imbalanced classes.

---

### 5. F1-Score

**What it is:** Harmonic mean of Precision and Recall.

**Formula:**
```
F1 = 2 × (Precision × Recall) / (Precision + Recall)

Where:
Precision = True Positives / (True Positives + False Positives)
Recall = True Positives / (True Positives + False Negatives)
```

**Interpretation:**
- F1 = 0.92 is excellent
- Balances both precision (how many selected are relevant) and recall (how many relevant are selected)
- Range: 0 to 1, **higher is better**

**Why use F1 over Accuracy?**
- Better for imbalanced datasets
- Considers both false positives and false negatives

---

### 6. Confusion Matrix

**What it is:** Table showing actual vs predicted classes.

**Our Confusion Matrix:**
```
              Predicted
              Low  Med  High
Actual  Low   23    3    0
        Med    3   35    0
        High   0    0   15
```

**Reading it:**
- Diagonal = correct predictions (23 + 35 + 15 = 73 correct)
- Off-diagonal = errors
- 3 Low students predicted as Medium
- 3 Medium students predicted as Low

---

## QUICK REFERENCE TABLE

| Metric | Type | Our Value | Good Range | Meaning |
|--------|------|-----------|------------|---------|
| **RMSE** | Regression | 1.88 | < 2.0 | Average error ~1.88 points |
| **MAE** | Regression | 1.13 | < 1.5 | Average absolute error ~1.13 |
| **R²** | Regression | 0.83 | > 0.7 | Explains 83% of variance |
| **Accuracy** | Classification | 92.4% | > 85% | 92% correct predictions |
| **F1-Score** | Classification | 0.92 | > 0.85 | Balanced precision/recall |

---

## COMMON VIVA QUESTIONS

**Q: Why use RMSE instead of MAE?**
> RMSE penalizes large errors more heavily, which is important because a prediction error of 5 points is worse than five 1-point errors.

**Q: What does R² = 0.83 mean?**
> Our model explains 83% of the variation in student grades. The remaining 17% is due to factors not captured in our features (randomness, unmeasured variables).

**Q: Why is F1-Score better than Accuracy?**
> F1-Score handles class imbalance better. If 90% of students are "Medium" performers, a model that always predicts "Medium" would have 90% accuracy but be useless. F1-Score would catch this.

**Q: What's the difference between Precision and Recall?**
> - **Precision:** Of all students we predicted as "Low", how many actually were Low?
> - **Recall:** Of all actual "Low" students, how many did we correctly identify?
