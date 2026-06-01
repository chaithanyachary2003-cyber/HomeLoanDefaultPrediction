# 🏠 Home Loan Default Prediction using Machine Learning

## 📌 Project Overview

Loan default prediction is one of the most critical challenges faced by financial institutions. Incorrect lending decisions can result in significant financial losses and increased credit risk.

This project develops a Machine Learning-based predictive system capable of identifying customers who are likely to default on a home loan using historical customer, financial, and credit-related information.

The solution leverages data analysis, feature engineering, machine learning, and hyperparameter tuning to build an accurate credit risk assessment model.

---

## 🎯 Business Problem

Financial institutions need an efficient way to evaluate the risk associated with loan applicants before approving loans.

The objective of this project is to:

- Predict whether a customer is likely to default on a loan.
- Identify important factors influencing loan default.
- Support data-driven loan approval decisions.
- Reduce financial losses caused by high-risk borrowers.

Target Variable:

- **0** → Non-Defaulter
- **1** → Defaulter

---

## 📊 Dataset Information

The project uses multiple datasets from the Home Credit Loan Default Prediction domain.

### Main Dataset

- application_train.csv

### Additional Datasets

- bureau.csv
- bureau_balance.csv
- previous_application.csv
- POS_CASH_balance.csv
- credit_card_balance.csv
- installments_payments.csv

Domain: **Banking & Financial Services**

---

## 🛠️ Technologies Used

### Programming Language

- Python

### Data Analysis & Visualization

- Pandas
- NumPy
- Matplotlib
- Seaborn

### Machine Learning

- Scikit-Learn
- XGBoost

### Model Evaluation

- Accuracy Score
- ROC-AUC Score
- Classification Report
- Confusion Matrix

### Deployment

- Streamlit

---

## 📂 Project Workflow

### 1. Business Understanding

- Understanding loan default risk
- Defining project objectives
- Understanding business impact

### 2. Data Understanding

- Dataset exploration
- Data structure analysis
- Statistical summary

### 3. Exploratory Data Analysis (EDA)

- Income Analysis
- Loan Amount Analysis
- Employment Analysis
- Gender Analysis
- Education Analysis
- Family Status Analysis
- Correlation Analysis

### 4. Data Preprocessing

- Missing Value Treatment
- Outlier Handling
- Data Cleaning
- Feature Engineering
- Encoding Categorical Variables

### 5. Model Building

The following machine learning models were developed:

- Logistic Regression
- Decision Tree Classifier
- Random Forest Classifier
- XGBoost Classifier

### 6. Hyperparameter Tuning

Advanced tuning techniques were applied using:

- RandomizedSearchCV

Models Tuned:

- Random Forest
- XGBoost

### 7. Model Evaluation

Models were compared using:

- Accuracy
- ROC-AUC Score
- Classification Metrics
- Generalization Performance

### 8. Model Selection

The best-performing model was selected for production deployment based on evaluation metrics and business requirements.

---

## 📈 Key Insights

- Customer income significantly impacts repayment capability.
- Employment stability is a strong indicator of credit risk.
- Credit-related financial variables strongly influence default probability.
- Ensemble learning models outperform traditional classification algorithms.
- Hyperparameter tuning significantly improves model performance.

---

## 🏆 Model Performance

| Model | Purpose |
|---------|----------|
| Logistic Regression | Baseline Classification |
| Decision Tree | Rule-Based Learning |
| Random Forest | Ensemble Learning |
| XGBoost | Advanced Gradient Boosting |
| Tuned Random Forest | Optimized Ensemble Model |
| Tuned XGBoost | Final Production Model |

### Recommended Production Model

✅ **Tuned XGBoost Classifier**

Reason:

- Highest ROC-AUC Score
- Better Generalization
- Strong Predictive Capability
- Robust Handling of Complex Patterns

---

## 💡 Business Recommendations

- Implement automated credit risk scoring systems.
- Perform additional verification for high-risk customers.
- Prioritize employment stability during loan approval.
- Introduce risk-based loan approval strategies.
- Continuously monitor customer repayment behavior.

---

## 🚀 Future Enhancements

- Real-Time Risk Prediction System
- Explainable AI (SHAP Analysis)
- Streamlit Dashboard Deployment
- Power BI Risk Monitoring Dashboard
- Cloud Deployment (AWS/Azure)
- Automated Model Retraining Pipeline

---

## 📁 Project Structure

```text
HomeLoanDefaultPrediction/
│
├── application_train.csv
├── bureau.csv
├── bureau_balance.csv
├── previous_application.csv
├── POS_CASH_balance.csv
├── credit_card_balance.csv
├── installments_payments.csv
│
├── HomeLoanPrediction.ipynb
├── app.py
├── requirements.txt
├── home_loan_model.pkl
├── model_columns.pkl
│
├── README.md
```

---

## ▶️ How to Run

### Clone Repository

```bash
git clone <repository_url>
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Streamlit Application

```bash
streamlit run app.py
```

---

## 👨‍💻 Author

**V.A Venkata Sai Chaitanya**

Data Science | Machine Learning | Business Analytics

---

## 📜 License

This project is developed for educational and portfolio purposes.