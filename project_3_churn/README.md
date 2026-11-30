# Project 3: Customer Segmentation & Churn Analysis

## Overview
Production-grade customer segmentation and churn prediction system using RFM analysis and machine learning models with comprehensive error handling.

## Skills Demonstrated
- **Customer Analytics**: RFM segmentation, cohort analysis, customer lifetime value
- **Machine Learning**: Logistic Regression, Random Forest, XGBoost classification
- **SQL**: Complex aggregations, cohort queries, dimensional tables
- **Python**: scikit-learn, pandas, feature engineering, model evaluation
- **Error Handling**: Comprehensive validation and error tracking
- **Data Visualization**: Plotly dashboards with interactive filters

## Key Features
✅ RFM segmentation (Recency, Frequency, Monetary)
✅ Customer segment classification (Champions, At-Risk, etc.)
✅ Multi-model churn prediction (Logistic Regression, RF, XGBoost)
✅ ROC-AUC and accuracy metrics
✅ Cohort analysis by contract type and service usage
✅ Error tracking and validation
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

### 1. RFM Segmentation
Scores customers on:
- **Recency**: How recently they've been active
- **Frequency**: How often they purchase/interact
- **Monetary**: How much they've spent

Segments: Champions, Loyal, At-Risk, Need Attention, Potential

### 2. Churn Prediction
Three models compared:
- Logistic Regression: Interpretable baseline
- Random Forest: Feature importance + non-linearity
- XGBoost: Gradient boosting for best performance

Evaluation: Accuracy, ROC-AUC, Precision-Recall

### 3. Cohort Analysis
Analyze churn by:
- Contract type (Month-to-month, 1 year, 2 year)
- Internet service (Fiber, DSL, None)
- Service usage (phone, security, streaming)

## Data Schema (SQL)

```sql
CREATE TABLE customers (
    customer_id INT PRIMARY KEY,
    tenure_months DECIMAL(10,2),
    monthly_charges DECIMAL(10,2),
    total_charges DECIMAL(10,2),
    satisfaction_score INT,
    contract_type VARCHAR(50),
    churned BOOLEAN,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE rfm_segments (
    customer_id INT PRIMARY KEY,
    recency_score INT,
    frequency_score INT,
    monetary_score INT,
    rfm_segment INT,
    customer_segment VARCHAR(50),
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
);

CREATE TABLE churn_predictions (
    prediction_id SERIAL PRIMARY KEY,
    customer_id INT,
    churn_probability DECIMAL(5,4),
    predicted_churn BOOLEAN,
    model_name VARCHAR(50),
    created_at TIMESTAMP,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
);

CREATE INDEX idx_customer_segment ON rfm_segments(customer_segment);
CREATE INDEX idx_churn_prob ON churn_predictions(churn_probability DESC);
```

## Error Handling
- RFM calculation errors (missing data, division by zero)
- Model training errors (insufficient data, convergence issues)
- Cohort analysis errors (invalid grouping columns)
- File I/O errors with recovery

## Expected Outputs

### Segment Summary
```
Champions: 15% of customers, 2% churn rate
At-Risk: 20% of customers, 45% churn rate
Loyal Customers: 35% of customers, 5% churn rate
Potential: 20% of customers, 20% churn rate
Need Attention: 10% of customers, 60% churn rate
```

### Model Performance
```
XGBoost: ROC-AUC 0.85, Accuracy 82%
Random Forest: ROC-AUC 0.83, Accuracy 80%
Logistic Regression: ROC-AUC 0.78, Accuracy 76%
```

## Production Deployment
- [ ] Connect to production customer database
- [ ] Real-time churn probability scoring
- [ ] Automated retention campaign triggering
- [ ] A/B test retention offers by segment
- [ ] Monthly cohort performance dashboard
- [ ] Implement survival analysis for time-to-churn
- [ ] Add CLV prediction and segmentation

## Business Metrics
- **Customer Lifetime Value (CLV)**: Total revenue per customer
- **Customer Acquisition Cost (CAC)**: Cost to acquire vs. CLV
- **Retention Rate**: % of customers retained month-over-month
- **Churn Risk Score**: Probability customer will churn in next 30 days
