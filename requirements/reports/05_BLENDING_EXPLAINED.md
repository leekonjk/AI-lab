# Model Blending in SmartEd
## Why and How We Blend Two Models

---

## The Problem

### G2 Dominates Everything

When we train a model with all features:
```
Feature Importance:
G2 (Period 2 grade):  79.3%
absences:             11.0%
age:                   1.5%
G1:                    0.7%
studytime:             0.2%   ← Almost nothing!
goout:                 0.1%   ← Almost nothing!
```

**Why?**
- G2 and G3 are highly correlated (~0.90)
- If you score 15 in period 2, you'll likely score ~15 in final
- This is statistically correct but not useful for guidance

### The Teacher's Perspective
> "If G2 predicts everything, why ask about study habits? How do I guide students to improve?"

Teachers want to see that:
- Study time matters
- Going out less helps
- Family support makes a difference

---

## The Solution: Blended Ensemble

### Two Separate Models

| Model | Features Used | Purpose |
|-------|---------------|---------|
| **Grade Model** | ALL features (including G1, G2) | Maximum accuracy |
| **Context Model** | ALL features EXCEPT G1, G2 | Lifestyle influence |

### Why Remove G1, G2 from Context Model?

Without the dominant grade features, other factors become important:
```
Context Model Feature Importance:
absences:      25%
studytime:     12%
failures:      11%
goout:          8%
Medu:           7%
health:         6%
...
```

Now lifestyle factors have visible impact!

---

## How Blending Works

### Final Prediction Formula:
```
Final Grade = (w₁ × Grade Model) + (w₂ × Context Model)

Where:
w₁ = 0.60 (60% weight for grade model)
w₂ = 0.40 (40% weight for context model)
w₁ + w₂ = 1.0
```

### Example:
```
Student inputs:
- G2 = 15
- studytime = 1 (low)
- goout = 5 (high)

Grade Model predicts:  15.5 (based heavily on G2)
Context Model predicts: 12.0 (penalizes poor habits)

Blended = (0.60 × 15.5) + (0.40 × 12.0)
        = 9.3 + 4.8
        = 14.1

Without blending: 15.5
With blending: 14.1 (reflects poor study habits)
```

---

## Auto-Tuning Blend Weights

### The Process:
```python
best_rmse = infinity
best_weight = 0

# Try different weight combinations
for w in [0.0, 0.01, 0.02, ..., 0.60]:  # Max 0.60 to ensure min 40% context
    blended = (w × grade_pred) + ((1-w) × context_pred)
    rmse = calculate_rmse(blended, actual)
    
    if rmse < best_rmse:
        best_rmse = rmse
        best_weight = w

# Result: w = 0.60 (60% grade, 40% context)
```

### Why Constrain to 40% Minimum Context?

Without constraint, auto-tuning might choose 95% grade weight (best RMSE), but then context model barely influences predictions.

We enforce:
- **context_weight ≥ 40%** (MIN_CONTEXT_WEIGHT = 0.40)
- Ensures lifestyle factors are visible
- Small accuracy trade-off for better interpretability

---

## Impact of Blending

### Factor Influence Comparison:

| Factor | Without Blending | With 40% Context |
|--------|------------------|------------------|
| G2 change (5→18) | +8.5 points | +7.3 points |
| Failures (0→4) | -0.5 points | -1.7 points |
| Going out (1→5) | -0.1 points | -0.5 points |
| Study time (1→4) | +0.1 points | +0.2 points |

Now teachers can say:
> "Your grade dropped because you're going out too much and not studying enough."

---

## Code Implementation

### Training (main.py):
```python
# Train Grade Model (with G1, G2)
X = data.drop(['G3'], axis=1)
grade_model.fit(X_train, y_train)

# Train Context Model (without G1, G2)
X_ctx = data.drop(['G3', 'G1', 'G2'], axis=1)
context_model.fit(X_train_ctx, y_train)

# Auto-tune blend weights
MIN_CONTEXT_WEIGHT = 0.40
for w in np.linspace(0, 1 - MIN_CONTEXT_WEIGHT, 61):
    blended = (w * grade_pred) + ((1-w) * context_pred)
    rmse = calculate_rmse(blended, actual)
    if rmse < best_rmse:
        best_weight = w
```

### Prediction (prediction.py):
```python
# Get predictions from both models
grade_pred = grade_model.predict(X)
context_pred = context_model.predict(X_ctx)

# Blend
final_pred = (0.60 * grade_pred) + (0.40 * context_pred)

# Clip to valid range
final_pred = np.clip(final_pred, 0, 20)
```

---

## Trade-offs

| Metric | Grade Model Only | Blended (60/40) |
|--------|------------------|-----------------|
| RMSE | 1.88 | 2.14 |
| Lifestyle Impact | Almost none | Visible |
| Teacher Usefulness | Low | High |
| Interpretability | "Just look at G2" | "Multiple factors matter" |

**We accept slightly higher RMSE for better interpretability and guidance value.**

---

## COMMON VIVA QUESTIONS

**Q: Why not just use one model?**
> A single model with all features is dominated by G2. Blending lets us balance accuracy with interpretability.

**Q: Why 60/40 split specifically?**
> Auto-tuned to minimize RMSE while ensuring context weight ≥ 40%. This balance gives good accuracy while making lifestyle factors visible.

**Q: Isn't blending reducing accuracy?**
> Yes, slightly. RMSE increases from 1.88 to 2.14. But for a guidance tool, showing that study habits matter is more valuable than perfect accuracy.

**Q: What is ensemble learning?**
> Combining multiple models to get better predictions. Blending is one type. Others include:
> - Bagging (Random Forest)
> - Boosting (XGBoost)
> - Stacking (using model outputs as features)

**Q: Could you use other ensemble methods?**
> Yes! We could:
> - Stack models (use predictions as features for meta-model)
> - Use weighted voting for classification
> - Train models on different feature subsets
