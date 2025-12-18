# SmartEd: AI-Based Student Performance Predictor

**COMSATS University Islamabad, Wah Campus**  
**Course:** Artificial Intelligence  
**Instructor:** Ma'am Seema Islam  
**Group:** BSE-6A

## Team Members
- Muhammad Sami (SP23-BSE-039)
- Ahmer Abbas (SP23-BSE-023)
- Mustafa Riaz (SP23-BSE-035)
- Naveed Umer (SP23-BSE-026)

---

## 📋 Problem Statement

Many students struggle to achieve their potential due to lack of personalized guidance. Teachers often cannot analyze multiple factors simultaneously to predict student performance. SmartEd addresses this problem by providing data-driven insights into academic outcomes.

## 🎯 Project Overview

SmartEd is an AI-powered system designed to predict a student's academic performance based on historical and real-time data. The system uses machine learning algorithms to analyze factors such as:

- Attendance
- Quiz scores and assignment grades
- Study habits
- Family support
- Previous academic performance
- Lifestyle factors

The system can forecast final grades (regression) or classify students as high, medium, or low performers (classification).

## 🚀 Features

1. **Regression Model**: Predicts exact final grade (0-20 scale)
2. **Classification Model**: Categorizes students into performance levels
3. **Feature Importance Analysis**: Identifies key factors affecting performance
4. **SHAP Values**: Explains individual predictions
5. **Interactive Dashboard**: Streamlit-based UI for predictions and visualizations
6. **Comprehensive Visualizations**: Charts, plots, and correlation matrices

## 📊 Dataset

- **Source**: UCI Student Performance Dataset
- **Features**: 30+ attributes including demographics, academic history, and lifestyle factors
- **Target**: Final exam score (G3) for regression, performance category for classification
- **Size**: 395 students from Portuguese secondary schools

## 🛠️ Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Setup Instructions

1. **Clone or navigate to the project directory:**
```bash
cd smarted_project
```

2. **Create a virtual environment (recommended):**
```bash
python -m venv venv
source venv/bin/activate  # On Linux/Mac
# or
venv\Scripts\activate  # On Windows
```

3. **Install required packages:**
```bash
pip install -r requirements.txt
```

## 📖 Usage

### 1. Train Models and Generate Visualizations

Run the main training script:
```bash
python main.py
```

This will:
- Load and preprocess the dataset
- Train multiple ML models (Linear/Logistic Regression, Random Forest, XGBoost)
- Evaluate models with appropriate metrics
- Generate feature importance analysis
- Create SHAP visualizations
- Save trained models to `models/` directory
- Save all visualizations to `visualizations/` directory

### 2. Launch Interactive Dashboard

After training models, launch the Streamlit dashboard:
```bash
streamlit run dashboard.py
```

The dashboard provides:
- **Dashboard Tab**: Overview statistics and grade distribution
- **Predictions Tab**: Interactive form to predict student performance
- **Visualizations Tab**: All generated plots and charts
- **Dataset Tab**: Explore the raw dataset

## 📁 Project Structure

```
smarted_project/
├── data/
│   ├── student-mat.csv          # Mathematics course dataset
│   └── student-por.csv          # Portuguese course dataset
├── models/
│   ├── *.pkl                    # Trained model files
│   └── results_*.pkl            # Evaluation results
├── visualizations/
│   ├── target_distribution.png
│   ├── correlation_matrix.png
│   ├── model_comparison_*.png
│   ├── feature_importance.png
│   ├── shap_summary.png
│   └── permutation_importance.png
├── src/
│   ├── data_preprocessing.py    # Data cleaning and preparation
│   ├── model_training.py        # Model training and evaluation
│   ├── feature_analysis.py      # Feature importance analysis
│   └── visualizations.py        # Plotting functions
├── main.py                      # Main training script
├── dashboard.py                 # Streamlit dashboard
├── requirements.txt             # Python dependencies
└── README.md                    # This file
```

## 🧪 Methodology

### 1. Data Preprocessing
- Clean missing values
- Encode categorical variables (Label Encoding)
- Normalize numerical features (StandardScaler)
- Create performance categories (Low: 0-9, Medium: 10-14, High: 15-20)
- Split data (80% train, 20% test)

### 2. Model Training

**Regression Models:**
- Linear Regression
- Random Forest Regressor
- XGBoost Regressor

**Classification Models:**
- Logistic Regression
- Random Forest Classifier
- XGBoost Classifier

### 3. Evaluation Metrics

**Regression:**
- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)
- R² Score

**Classification:**
- Accuracy
- F1-Score (weighted)
- Confusion Matrix
- Classification Report

### 4. Feature Analysis
- Tree-based feature importance
- Permutation importance
- SHAP (SHapley Additive exPlanations) values

## 📈 Expected Outcomes

1. ✅ Accurate prediction of student performance
2. ✅ Insights into key factors affecting academic success
3. ✅ Practical tools for teachers to monitor students
4. ✅ Simple visual interface for predictions
5. ✅ Scalable framework for different institutions

## 🔧 Technologies Used

- **Language**: Python 3.8+
- **ML Libraries**: scikit-learn, XGBoost
- **Data Processing**: pandas, numpy
- **Visualization**: matplotlib, seaborn, plotly
- **Explainability**: SHAP
- **Dashboard**: Streamlit
- **Model Persistence**: joblib

## 📊 Key Findings

After running the analysis, you'll discover:
- Which features most impact student performance
- Correlation between study time, absences, and grades
- Effect of family support and education on outcomes
- Performance patterns across different student groups

## 🎓 Academic Context

This project fulfills the requirements for the Artificial Intelligence course at COMSATS University Islamabad, Wah Campus. It demonstrates practical application of:
- Machine Learning algorithms
- Data preprocessing techniques
- Model evaluation and comparison
- Feature engineering and analysis
- Real-world problem solving with AI

## 🤝 Contributing

Team members can contribute by:
1. Improving model accuracy
2. Adding new features to the dataset
3. Enhancing the dashboard UI
4. Implementing additional ML algorithms
5. Creating more visualizations

## 📝 License

This project is created for educational purposes as part of the AI course curriculum.

## 📧 Contact

For questions or feedback, contact the team members through COMSATS University email.

---

**Note**: Make sure to run `main.py` before launching the dashboard to ensure all models and visualizations are generated.
