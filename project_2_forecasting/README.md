# Project 2: Sales Forecasting & Inventory Optimization

## Overview
Production-grade time-series forecasting and inventory optimization system using ARIMA models with comprehensive error handling.

## Skills Demonstrated
- **Time-Series Analysis**: ARIMA modeling, trend detection, seasonality extraction
- **Forecasting**: Point forecasts with confidence intervals, model selection (AIC/BIC)
- **Inventory Science**: Safety stock, reorder points, economic order quantity (EOQ)
- **SQL & Data Engineering**: Dimensional modeling ready
- **Python**: statsmodels, scikit-learn, pandas for data manipulation
- **Error Handling**: Comprehensive error tracking and reporting

## Key Features
✅ ARIMA time-series forecasting with configurable orders (p,d,q)
✅ 95% confidence intervals for predictions
✅ AIC/BIC model comparison
✅ Inventory optimization (safety stock, reorder points, EOQ)
✅ Multi-product support with separate models
✅ Forecast accuracy evaluation (RMSE, MAE, MAPE)
✅ Error tracking and analysis
✅ Interactive Streamlit dashboard

## Running the Project

### Setup
```bash
pip install -r requirements.txt
```

### Launch Dashboard
```bash
streamlit run app.py
```

## Analyses

### 1. ARIMA Forecasting
- Automatic time-series decomposition
- Configurable (p,d,q) parameters
- 95% confidence intervals
- AIC/BIC comparison for model selection

### 2. Inventory Optimization
- **Safety Stock**: Accounts for demand variability
- **Reorder Point**: Triggers new purchase order
- **Economic Order Quantity**: Minimizes ordering + holding costs

### 3. Forecast Evaluation
- RMSE: Root Mean Squared Error
- MAE: Mean Absolute Error
- MAPE: Mean Absolute Percentage Error

## Data Schema (SQL)

```sql
CREATE TABLE sales_transactions (
    transaction_id SERIAL PRIMARY KEY,
    date DATE,
    product_id INT,
    quantity_sold INT,
    revenue DECIMAL(10,2),
    inventory INT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE inventory_levels (
    product_id INT PRIMARY KEY,
    reorder_point DECIMAL(10,2),
    economic_order_quantity DECIMAL(10,2),
    safety_stock DECIMAL(10,2),
    last_updated TIMESTAMP
);

CREATE INDEX idx_product_date ON sales_transactions(product_id, date);
```

## Error Handling
- Data generation errors (insufficient data, invalid parameters)
- Forecasting errors (model convergence, insufficient observations)
- Inventory calculation errors (zero/negative inputs)
- File I/O errors with recovery options

## Expected Output
```
Product 1 - 30-Day Forecast
├── Forecast: 150 ± 20 units (95% CI)
├── Reorder Point: 1,050 units
├── Economic Order Quantity: 450 units
└── Safety Stock: 230 units
```

## Production Deployment
- [ ] Connect to PostgreSQL/Redshift
- [ ] Implement nightly forecast refresh
- [ ] Add real-time sales data ingestion (Kafka)
- [ ] Set up alerting for stockouts
- [ ] Add multi-step ahead forecasting
- [ ] Implement ensemble forecasting (ARIMA + ML models)
