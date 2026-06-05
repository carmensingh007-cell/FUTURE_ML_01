# Sales & Demand Forecasting for Businesses

## 📌 Project Overview

This project provides a **complete, production‑ready sales forecasting pipeline** for businesses that need to predict future sales or demand using historical data. It combines time‑series analysis, feature engineering, multiple forecasting models, evaluation metrics, and business‑friendly visualisations.

The solution is built entirely in **VS Code** using Python and Jupyter notebooks, and it outputs:

- A **CSV file** with the next 90 days of predicted sales (plus confidence intervals)
- A **high‑quality forecast plot** (historical + forecast)
- An **optional interactive dashboard** (Streamlit)

The pipeline is designed to be **reusable**, **explainable**, and **easy to adapt** to any sales dataset with a date and a sales column.

---

## 🛠️ Tools & Technologies

| Category          | Tools / Libraries                                                                 |
|-------------------|-----------------------------------------------------------------------------------|
| **Development**   | VS Code, Jupyter Notebooks, Python 3.8+                                           |
| **Data Handling** | `pandas`, `numpy`, `openpyxl`                                                     |
| **Visualisation** | `matplotlib`, `seaborn`                                                           |
| **Modelling**     | `prophet` (Facebook), `scikit-learn` (Random Forest), `statsmodels` (SARIMA)      |
| **Evaluation**    | MAE, RMSE, residual analysis, Ljung‑Box test                                      |
| **Dashboard**     | `streamlit` (optional interactive UI)                                             |
| **Environment**   | `venv` / `.venv`, `pip`, `requirements.txt`                                       |

---

## 📂 Project Structure
SALES_FORECASTING_AND/
│
├── .venv/ # Virtual environment (or venv/)
├── data/
│ ├── sales_data.csv # Raw input (must have columns: date, sales)
│ └── cleaned_sales_data.csv # Generated after notebook 01
│
├── notebooks/
│ ├── 01_load_and_explore.ipynb
│ ├── 02_feature_engineering.ipynb
│ ├── 03_modeling.ipynb
│ ├── 04_forecast_and_visuals.ipynb
│ └── test_checks.ipynb # Optional – sanity tests
│
├── outputs/
│ ├── future_sales_forecast.csv # 90‑day forecast (yhat, yhat_lower, yhat_upper)
│ └── forecast_plot.png # Visual forecast chart
│
├── scripts/
│ └── forecast_model.py # Optional – stand‑alone Python script
│
├── dashboard.py # Streamlit interactive dashboard
├── requirements.txt # All Python dependencies
├── run_all_tests.py # End‑to‑end test runner
└── README.md # This file



---



### 1. Data Loading & Cleaning
- Reads your CSV file (`sales_data.csv`) with a `date` and a `sales` column.
- Parses dates, sorts chronologically, removes negative sales and outliers.
- Saves `cleaned_sales_data.csv` for reuse.

### 2. Feature Engineering
- Creates time‑based features: day of week, month, quarter, year, weekend flag.
- Adds lag features (1, 7, 14, 28 days) to capture recent patterns.
- Computes rolling window statistics (7, 14, 28‑day moving averages).
- Outputs `featured_sales_data.csv`.

### 3. Modelling & Forecasting
- Splits data into **80% train / 20% test** (maintaining chronological order).
- Trains **Facebook Prophet** (default) – handles seasonality, holidays, missing dates.
- Optionally can run **Random Forest** or **SARIMA** (code included in notebooks).
- Forecasts **next 90 days** beyond the last historical date.
- Calculates **MAE** and **RMSE** on the test set.

### 4. Evaluation & Diagnostics
- Plots residuals to check for patterns.
- Runs Ljung‑Box test to ensure residuals are white noise.
- Compares model errors against a simple baseline (e.g., moving average).

### 5. Visual Outputs
- Historical vs forecast chart with 80% confidence intervals.
- Saves the plot as a high‑resolution PNG (`forecast_plot.png`).

### 6. (Optional) Interactive Dashboard
- Run `streamlit run dashboard.py` to upload any CSV and get an instant forecast.

---

## 🚀 How to Run the Project (Step‑by‑Step)

### Prerequisites
- Python 3.8+ installed
- VS Code with extensions: **Python**, **Jupyter**, **Pylance**
- Git (optional, for cloning)
  
### 1. View Project live demo with UI on Codepen Editor
  Codepen Editor Link (https://codepen.io/Carmen-Singh/pen/pvNZBGJ)

### 2. Clone or Download the Repository
```bash
git clone https://github.com/yourusername/sales-forecasting.git
cd sales-forecasting.
