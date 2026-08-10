# 🎓 Student Performance Prediction

A Machine Learning project that predicts a student's final score based on demographic, educational, and preparation-related factors.

The project includes data analysis, exploratory data analysis (EDA), feature importance analysis, machine learning model comparison, and a Streamlit web application for real-time predictions.

---

## 📌 Project Overview

Student academic performance can be influenced by several factors such as parental education, lunch type, gender, race/ethnicity, and test preparation.

This project analyzes these factors and builds machine learning models to predict a student's final score.

The best-performing model was deployed using Streamlit to provide an interactive prediction interface.

---

## 🎯 Objectives

- Analyze student performance data
- Perform data quality checks
- Identify important factors affecting student performance
- Perform Exploratory Data Analysis (EDA)
- Train multiple Machine Learning models
- Compare model performance
- Select the best-performing model
- Save the trained model using Joblib
- Build an interactive Streamlit application
- Generate real-time student performance predictions

---

## 📊 Dataset

The dataset contains **1,000 student records** and includes the following features:

- Gender
- Race/Ethnicity
- Parental Level of Education
- Lunch Type
- Test Preparation Course
- Math Score
- Reading Score
- Writing Score

Additional features were created during the analysis:

- Total Score
- Final Score
- Performance Category

---

## 🔍 Data Analysis

The project includes:

- Dataset structure inspection
- Data type analysis
- Missing value detection
- Duplicate record detection
- Exploratory Data Analysis
- Categorical feature analysis
- Feature importance analysis

### Data Quality

- Total records: **1,000**
- Missing values: **0**
- Duplicate records: **0**

---

## 🤖 Machine Learning Models

Three regression models were trained and evaluated:

1. Linear Regression
2. Decision Tree Regressor
3. Random Forest Regressor

### Model Comparison

| Model | MAE | MSE | R² Score |
|---|---:|---:|---:|
| Linear Regression | 10.49 | 179.60 | 0.1622 |
| Decision Tree | 10.89 | 198.33 | 0.0748 |
| Random Forest | 10.75 | 192.73 | 0.1009 |

### 🏆 Best Model

**Linear Regression** achieved the best overall performance among the tested models.

- MAE: **10.49**
- MSE: **179.60**
- R² Score: **0.1622**

The Linear Regression model was selected and saved using Joblib.

---

## 📈 Feature Importance

The analysis identified several important categorical features.

The most influential features included:

- Lunch Type
- Test Preparation Course
- Gender
- Parental Level of Education
- Race/Ethnicity

The results suggest that student preparation and background factors can have an influence on predicted academic performance.

---

## 🌐 Streamlit Application

The trained model was integrated into an interactive Streamlit web application.

Users can select:

- Gender
- Race/Ethnicity
- Parental Level of Education
- Lunch Type
- Test Preparation Course

The application then predicts the student's final score and displays a performance message.

### Example Prediction

**Predicted Final Score: 68.27**

**Performance: Good performance!**

---

## 🛠️ Technologies Used

### Programming Language
- Python

### Data Analysis
- Pandas
- NumPy

### Data Visualization
- Matplotlib

### Machine Learning
- Scikit-learn
- Linear Regression
- Decision Tree
- Random Forest

### Model Deployment
- Streamlit
- Joblib

### Development Tools
- Jupyter Notebook
- Visual Studio Code
- Git
- GitHub

---

## 📁 Project Structure

```text
student-performance-prediction/
│
├── data/
│   └── student_performance.csv
│
├── models/
│   └── linear_regression_model.pkl
│
├── notebooks/
│   └── analysis.ipynb
│
├── screenshots/
│   └── student_graph.png
│
├── src/
│
├── app.py
├── README.md
├── requirements.txt
├── .gitignore
└── venv/