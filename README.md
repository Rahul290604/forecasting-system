# End-to-End Time Series Forecasting System with REST API

## Project Overview

This project is a production-style end-to-end time series forecasting system developed for sales forecasting using historical data.

The system:
- preprocesses and cleans historical sales data
- performs feature engineering
- trains multiple forecasting models
- compares model performance
- automatically selects the best model
- exposes predictions through a REST API using FastAPI

---

# Objective

Forecast the next 8 weeks of sales for each state using historical sales data while handling:
- missing dates
- missing values
- seasonality
- trend patterns

---

# Dataset

The dataset contains:

| Column | Description |
|---|---|
| State | State name |
| Date | Sales date |
| Total | Total sales |
| Category | Product category |

Example:

| State | Date | Total | Category |
|---|---|---|---|
| California | 2019-01-12 | 444766890.6 | Beverages |

---

# Technologies Used

## Programming Language
- Python

## Libraries & Frameworks
- pandas
- numpy
- matplotlib
- scikit-learn
- xgboost
- prophet
- statsmodels
- tensorflow / keras
- fastapi
- uvicorn
- joblib

---

# Project Structure

```bash
forecasting-system/
│
├── data/
│   └── sales.xlsx
│
├── notebooks/
│   └── exploration.ipynb
│
├── models/
│   └── xgboost_model.pkl
│
├── api/
│   └── main.py
│
├── src/
│
├── README.md
└── requirements.txt
```

---

# Data Preprocessing

The following preprocessing steps were performed:

- Converted date column to datetime format
- Sorted data chronologically
- Resampled irregular dates into weekly frequency
- Handled missing values using forward fill
- Removed inconsistent timeline gaps

---

# Feature Engineering

The following features were created:

## Lag Features
- lag_1
- lag_7
- lag_30

## Rolling Features
- rolling_mean_7
- rolling_std_7

## Calendar Features
- month
- week_of_year

---

# Models Implemented

## 1. XGBoost
Machine learning regression model trained using lag and rolling features.

## 2. Facebook Prophet
Trend and seasonality forecasting model.

## 3. ARIMA / SARIMA
Classical statistical forecasting model for time series analysis.

## 4. LSTM
Deep learning recurrent neural network for sequential forecasting.

---

# Train-Test Split

Time-series logic was used:
- training data = historical records
- testing data = latest 8 weeks

No random shuffling was used to prevent data leakage.

---

# Evaluation Metrics

The following metrics were used:

- RMSE (Root Mean Squared Error)
- MAE (Mean Absolute Error)

---

# Model Performance

| Model | RMSE | MAE |
|---|---|---|
| XGBoost | 4.544212e+07 | 2.779481e+07 |
| Prophet | 3.645919e+08 | 3.332434e+08 |
| ARIMA | 2.826281e+08 | 2.037541e+08 |
| LSTM | 3.028839e+08 | 1.646265e+08 |

---

# Best Model

The system automatically selected:

## XGBoost

as the best-performing model based on the lowest RMSE score.

---

# REST API

FastAPI was used to expose forecasting predictions.

## Run API

```bash
uvicorn main:app --reload
```

---

# API Endpoint

## Home Endpoint

```bash
GET /
```

Response:

```json
{
    "message": "Forecasting API Running"
}
```

---

## Forecast Endpoint

```bash
GET /forecast
```

Response:

```json
{
    "forecast": 454836864
}
```

---

# Visualization

The system generates:
- Actual vs Predicted graphs
- Model comparison metrics
- Forecast visualizations

---

# Key Learnings

- Time series preprocessing and resampling
- Feature engineering for forecasting
- Statistical vs ML vs Deep Learning forecasting
- REST API deployment using FastAPI
- Model evaluation and comparison

---

# Future Improvements

- Real-time forecasting pipeline
- Automated retraining
- Docker deployment
- Cloud deployment
- Hyperparameter tuning
- Multi-state forecasting API

---

# Conclusion

This project successfully implemented a complete forecasting pipeline using statistical, machine learning, and deep learning models.

The system was able to:
- forecast future sales
- compare multiple algorithms
- automatically select the best model
- expose predictions through an API

XGBoost achieved the best performance for this dataset.