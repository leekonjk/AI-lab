# SmartEd Quick Cheatsheet 🎯
## One-Page Summary for Viva

---

## PROJECT IN ONE LINE
> AI system that predicts student grades using ML, helping teachers identify at-risk students.

---

## KEY NUMBERS TO REMEMBER

| What | Value |
|------|-------|
| Dataset | UCI Student Performance |
| Students | **395** |
| Features | **33** |
| Train/Test Split | **80/20** |
| Regression RMSE | **1.88** |
| R² Score | **0.83** (83% variance explained) |
| Classification Accuracy | **92.4%** |
| F1-Score | **0.92** |
| Blend Weights | **60% grade / 40% context** |

---

## ALGORITHMS USED

| Algorithm | Task | Result |
|-----------|------|--------|
| Linear Regression | Regression | Baseline |
| Logistic Regression | Classification | 84.8% acc |
| **Random Forest** | **Regression** | **Best: RMSE 1.88** |
| **XGBoost** | **Classification** | **Best: 92.4% acc** |
| LightGBM | Both | Competitive |

---

## METRICS QUICK DEFINITIONS

| Metric | Formula Idea | Our Value |
|--------|--------------|-----------|
| **RMSE** | √(avg squared error) | 1.88 pts |
| **MAE** | avg absolute error | 1.13 pts |
| **R²** | variance explained | 0.83 (83%) |
| **Accuracy** | correct / total | 92.4% |
| **F1** | balance precision+recall | 0.92 |

---

## PREPROCESSING STEPS
1. Load CSV data
2. **Label Encode** categoricals (text → numbers)
3. **Train/Test Split** (80/20)
4. **StandardScaler** (normalize to mean=0, std=1)
5. Save encoders + scaler for prediction

---

## WHY BLENDING?

**Problem:** G2 alone predicts 79% → other factors invisible

**Solution:** 
- Grade Model (with G1/G2) → 60%
- Context Model (no G1/G2) → 40%

**Result:** Lifestyle factors now visible for guidance

---

## TECHNOLOGIES
- **Python** + scikit-learn + XGBoost + LightGBM
- **pandas** + numpy for data
- **Streamlit** for dashboard
- **Ollama** for AI recommendations

---

## TOP 5 VIVA ANSWERS

**Q: What is RMSE?**
> Average prediction error. RMSE=1.88 means ~2 points off on 0-20 scale.

**Q: Why Random Forest?**
> Ensemble of trees, reduces overfitting, best RMSE for our data.

**Q: What's the difference between bagging and boosting?**
> Bagging = parallel trees averaged. Boosting = sequential trees fixing errors.

**Q: Why blend models?**
> G2 dominates single model. Blending ensures lifestyle factors matter.

**Q: How do you prevent overfitting?**
> Train/test split, regularization, max_depth limits, cross-validation.

---

## QUICK DIAGRAM

```
User Input (32 questions)
         ↓
   Label Encode + Scale
         ↓
    ┌────┴────┐
    ↓         ↓
Grade Model  Context Model
(all features) (no G1/G2)
    ↓         ↓
   60%   +   40%
         ↓
   Final Prediction (0-20)
         ↓
   AI Recommendations
```

---

## REMEMBER THESE TERMS

- **Feature:** Input variable (age, studytime, G2)
- **Target:** What we predict (G3, performance_category)
- **Training:** Teaching model from data
- **Inference:** Making predictions on new data
- **Ensemble:** Combining multiple models
- **Hyperparameter:** Settings we choose (n_estimators, max_depth)

---

**Good luck with your viva! 🍀**
