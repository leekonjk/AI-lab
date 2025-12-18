# Machine Learning Algorithms Used in SmartEd
## Detailed Explanation for Viva

---

## 1. LINEAR REGRESSION

### What it is:
Finds the best straight line that fits the data.

### Formula:
```
y = β₀ + β₁x₁ + β₂x₂ + ... + βₙxₙ

Where:
- y = predicted grade
- β₀ = intercept (baseline grade)
- βᵢ = coefficient (weight) for each feature
- xᵢ = feature value
```

### How it works:
1. Tries to minimize the sum of squared errors
2. Finds optimal weights using Ordinary Least Squares (OLS)
3. Each feature gets a weight showing its impact

### Example:
```
Predicted Grade = 5.2 + (0.8 × G2) + (0.3 × studytime) - (0.5 × failures)
```

### Pros:
- Simple and interpretable
- Fast to train
- Good baseline model

### Cons:
- Assumes linear relationships
- Sensitive to outliers
- Can't capture complex patterns

### Our Result:
- RMSE: ~2.5 (not the best)
- Used as baseline comparison

---

## 2. LOGISTIC REGRESSION

### What it is:
Classification algorithm that predicts probabilities.

### Formula:
```
P(class) = 1 / (1 + e^(-z))

Where z = β₀ + β₁x₁ + β₂x₂ + ...
```

### How it works:
1. Calculates a score (z) using weighted features
2. Passes through sigmoid function to get probability (0-1)
3. Assigns class based on highest probability

### For SmartEd:
- Predicts probability of Low, Medium, High
- Uses multinomial (multi-class) version
- `max_iter=1000` for convergence

### Pros:
- Outputs probabilities (confidence)
- Works well for linearly separable classes
- Fast training

### Cons:
- Assumes linear decision boundary
- Can underperform on complex data

### Our Result:
- Accuracy: 84.8%
- Good but not the best

---

## 3. RANDOM FOREST

### What it is:
Ensemble of many decision trees that vote together.

### How Decision Trees Work:
```
        [Is G2 > 10?]
         /        \
       Yes        No
        |          |
   [studytime>2?]  [failures>2?]
      /    \        /     \
   High   Medium  Low    Medium
```

### How Random Forest Works:
1. Create many trees (n_estimators=100)
2. Each tree uses random subset of data (bagging)
3. Each split considers random subset of features
4. Final prediction = average (regression) or vote (classification)

### Key Parameters:
```python
RandomForestRegressor(
    n_estimators=100,    # Number of trees
    max_depth=10,        # Maximum tree depth
    random_state=42      # For reproducibility
)
```

### Why "Random"?
- Random sampling of data (bootstrap)
- Random selection of features at each split
- Reduces overfitting, improves generalization

### Pros:
- Handles non-linear relationships
- Resistant to overfitting
- Provides feature importance
- Works with mixed data types

### Cons:
- Less interpretable than single tree
- Can be slow with many trees
- May overfit on noisy data

### Our Result:
- **Best Regression Model!**
- RMSE: 1.88
- R²: 0.83

---

## 4. XGBOOST (Extreme Gradient Boosting)

### What it is:
Advanced boosting algorithm that builds trees sequentially, each correcting previous errors.

### Key Concept - Boosting:
```
Tree 1 → makes predictions → calculates errors
Tree 2 → focuses on fixing Tree 1's errors
Tree 3 → focuses on fixing remaining errors
...
Final = weighted sum of all trees
```

### How it's Different from Random Forest:

| Random Forest | XGBoost |
|---------------|---------|
| Trees built independently | Trees built sequentially |
| Each tree sees random data | Each tree sees error residuals |
| Average of predictions | Weighted sum of predictions |
| Parallel training | Sequential training |

### Key Parameters:
```python
XGBRegressor(
    n_estimators=100,     # Number of boosting rounds
    max_depth=5,          # Tree depth (shallower than RF)
    learning_rate=0.1,    # Step size (shrinkage)
    random_state=42
)
```

### Learning Rate:
- Controls how much each tree contributes
- Lower = more trees needed, but better generalization
- 0.1 is a common starting point

### Pros:
- State-of-the-art performance
- Handles missing values
- Built-in regularization (L1, L2)
- Feature importance

### Cons:
- Many hyperparameters to tune
- Can overfit if not careful
- Slower than Random Forest

### Our Result:
- **Best Classification Model!**
- Accuracy: 92.4%
- F1-Score: 0.92
- Also best Context Model for regression

---

## 5. LIGHTGBM (Light Gradient Boosting Machine)

### What it is:
Faster version of gradient boosting, developed by Microsoft.

### Key Differences from XGBoost:

| XGBoost | LightGBM |
|---------|----------|
| Level-wise tree growth | Leaf-wise tree growth |
| Slower on large data | Much faster |
| More memory usage | Less memory |

### Leaf-wise vs Level-wise:
```
Level-wise (XGBoost):        Leaf-wise (LightGBM):
    [root]                       [root]
   /      \                     /      \
 [A]      [B]                 [A]      [B]
 / \      / \                  |
[C][D]  [E][F]               [C] (only best leaf expanded)
```

### Key Parameters:
```python
LGBMRegressor(
    n_estimators=100,
    max_depth=5,
    learning_rate=0.1,
    verbose=-1          # Suppress output
)
```

### Pros:
- Very fast training
- Lower memory usage
- Good accuracy
- Handles large datasets well

### Cons:
- Can overfit on small datasets
- Sensitive to hyperparameters

### Our Result:
- Competitive with XGBoost
- Added for proposal compliance

---

## MODEL COMPARISON TABLE

| Algorithm | Type | Regression RMSE | Classification Accuracy |
|-----------|------|-----------------|------------------------|
| Linear/Logistic Regression | Linear | ~2.5 | 84.8% |
| Random Forest | Ensemble (Bagging) | **1.88** | 89.9% |
| XGBoost | Ensemble (Boosting) | 1.90 | **92.4%** |
| LightGBM | Ensemble (Boosting) | 1.92 | 91.5% |

---

## WHY WE CHOSE THESE MODELS

1. **Linear/Logistic Regression:** Simple baseline, meets proposal requirement
2. **Random Forest:** Robust, interpretable, excellent regression
3. **XGBoost:** State-of-the-art, excellent classification
4. **LightGBM:** Fast alternative, proposal compliance

---

## COMMON VIVA QUESTIONS

**Q: What's the difference between bagging and boosting?**
> - **Bagging (Random Forest):** Build trees independently on random subsets, average results
> - **Boosting (XGBoost):** Build trees sequentially, each fixing previous errors

**Q: Why is Random Forest better for regression but XGBoost for classification?**
> Random Forest's averaging works well for continuous predictions. XGBoost's sequential error correction better captures class boundaries.

**Q: What is overfitting?**
> When a model learns the training data too well (including noise) and performs poorly on new data. We prevent it using:
> - Train/test split
> - Cross-validation
> - Regularization
> - max_depth limits

**Q: What is feature importance?**
> How much each feature contributes to predictions. Calculated by measuring how much each feature reduces error when used in tree splits.
