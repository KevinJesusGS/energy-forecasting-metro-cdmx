# Time Series Analysis and Energy Forecasting for the Mexico City Metro

Analysis and forecasting project focused on the energy consumption behavior of the Mexico City Metro system using time series techniques, signal extraction filters, spectral analysis, and ARIMA models.

---

# Project Overview

This project applies statistical and computational time series analysis techniques to study the monthly energy consumption of the Sistema de Transporte Colectivo Metro (STC Metro) in Mexico City.

The analysis includes:

- Exploratory time series analysis
- Seasonal decomposition
- Stationarity testing
- ARIMA forecasting
- Spectral analysis
- Signal extraction filters
- Frequency-domain analysis

The objective is to identify trends, seasonality, cycles, and noise components to better understand the structural behavior of energy consumption over time.

---

# Dataset

The dataset contains historical monthly records related to energy consumption in the Mexico City Metro system.

Data preprocessing includes:

- Date transformation
- Monthly indexing
- Time series construction
- Cleaning and sorting temporal data

---

# Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Statsmodels
- SciPy
- PyKalman
- OpenPyXL

---

# Project Structure

```bash
series-tiempo-metro-cdmx/
│
├── data/
├── images/
├── notebooks/
├── results/
├── src/
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

# Methodology

## Exploratory Analysis
Visualization and temporal behavior inspection.

## Seasonal Decomposition
Trend, seasonal and residual extraction.

## Stationarity Analysis
ADF statistical validation.

## ARIMA Modeling
Forecasting with ARIMA(1,1,1).

## Spectral Analysis
Periodogram and Fourier transform.

## Signal Extraction Filters

- EWMA
- Hodrick-Prescott
- Butterworth
- Kalman
- Wiener

---

# Results

The analysis reveals:

- Strong low-frequency behavior
- Annual seasonality patterns
- Long-term structural trends
- Significant events affecting demand behavior

---

# Example Visualizations

## Time Series
![Time Series](images/time_series.png)

## Seasonal Decomposition
![Decomposition](images/decomposition.png)

## ARIMA Forecast
![Forecast](images/arima_forecast.png)

## Spectral Analysis
![Periodogram](images/periodogram.png)

---

# How to Run

## Install dependencies

```bash
pip install -r requirements.txt
```

## Execute

```bash
python main.py
```

---

# Academic Context

Developed as part of a Time Series Analysis course.

---

# Authors

- Kevin Jesús González Sosa
- Luis Antonio González Miranda
- José Manuel Torres Gutiérrez

---

# Future Improvements

- SARIMA implementation
- Hyperparameter optimization
- Machine Learning forecasting
- LSTM models
- Interactive dashboards

---

# License

Academic and educational purposes.
